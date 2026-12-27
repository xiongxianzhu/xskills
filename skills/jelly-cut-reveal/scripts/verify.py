"""核验成片和本次原图。可选输出抽帧总览与 4K 末帧。"""

import argparse
import json
import re
import subprocess
from fractions import Fraction
from pathlib import Path

import imageio_ffmpeg
import numpy as np
from motion import BEATS, grid, strikes
from PIL import Image
from render import fit_bounds, read_photo


def require(ok, message):
    if not ok:
        raise RuntimeError(message)


def command(path, *args, start=0):
    return [
        imageio_ffmpeg.get_ffmpeg_exe(),
        "-nostdin",
        "-v",
        "error",
        "-xerror",
        "-ss",
        str(start),
        "-i",
        str(path),
        *args,
        "pipe:1",
    ]


def streams(path, silent):
    report = subprocess.check_output(
        command(
            path, "-map", "0:v", "-map", "0:a?", "-c", "copy", "-f", "framehash", "-hash", "adler32"
        ),
        text=True,
    )
    types = re.findall(r"^#codec_id \d+: (\S+)", report, re.MULTILINE)
    require(types == (["h264"] if silent else ["h264", "aac"]), f"音视频轨道不符 {types}")
    require("#dimensions 0: 3840x2160" in report, "分辨率不是 3840×2160")
    tb = Fraction(re.search(r"#tb 0: (\d+/\d+)", report)[1])
    rows = [x.split(",") for x in report.splitlines() if x.startswith("0,")]
    pts = sorted(int(r[2]) * tb for r in rows)
    require(
        pts == [Fraction(i, 60) for i in range(1800)]
        and all(int(r[3]) * tb == Fraction(1, 60) for r in rows),
        "应为 30 秒、恒定 60 fps、1800 帧，核对时间戳及每帧时长",
    )


def sound(path):
    raw = subprocess.check_output(
        command(path, "-map", "0:a:0", "-ar", "48000", "-ac", "2", "-f", "f32le")
    )
    x = np.frombuffer(raw, "<f4").reshape(-1, 2)
    sr = 48000
    # AAC 解码器有时会保留不足一帧的补齐样本。
    require(30 * sr <= len(x) < 30 * sr + 1024, "音轨长度与 30 秒画面不符")
    require(np.max(np.abs(x)) < 1, "音频削波或含无效样本")
    require(np.max(np.abs(x[27 * sr :])) < 1e-4, "最后 3 秒未静音")
    energy = np.convolve(np.mean(x * x, axis=1), np.ones(240) / 240, mode="same")
    errors = []
    for i in range(len(BEATS)):
        for instant in strikes(i):
            center = round(sr * instant)
            region = energy[center - 5760 : center + 5760]
            require(np.max(region) > 1e-5, f"{instant:.3f} 秒附近缺少落刀声")
            errors.append(abs(int(np.argmax(region)) - 5760) / 48)
    require(len(errors) == 46 and max(errors) < 33.34, "切菜声与落刀时间不符")
    return {"strikes": len(errors), "max_error_ms": round(max(errors), 2)}


def frames(path, sheet):
    # 整段解码，仅取回指定帧，避免把 30 秒原始像素保存在内存中。
    indices = (30, 119, 176, 238, 296, 355, 809, 1012, 1136, 1319, 1604, 1799)
    if sheet is None:
        indices = (30, 296, 1799)
    select = "+".join(f"eq(n\\,{n})" for n in indices)
    vf = "select=" + select + ",scale=in_color_matrix=bt709:in_range=tv:out_range=full,format=rgb24"
    cmd = command(path, "-an", "-vf", vf, "-fps_mode", "passthrough", "-f", "rawvideo")
    with subprocess.Popen(cmd, stdout=subprocess.PIPE) as p:
        for i, n in enumerate(indices):
            frame = Image.frombytes("RGB", (3840, 2160), p.stdout.read(3840 * 2160 * 3))
            if n == 30:
                start = np.asarray(frame.convert("L"), dtype=np.int16)
            if n == 296:
                split = np.asarray(frame.convert("L"), dtype=np.int16)
                require((start[1080, 1920] - split[1080, 1920]) > 12, "前两刀未在中线形成切口")
            if sheet is not None:
                thumb = frame.resize((512, 288), Image.Resampling.LANCZOS)
                sheet.paste(thumb, (512 * (i % 3), 288 * (i // 3)))
        require(not p.stdout.read(1) and p.wait() == 0, "视频解码失败")
    # 刀柄总是伸至画面外沿，检查外围木纹能发现定格里静止不动的刀。
    change = np.abs(np.asarray(frame.convert("L")) - start)
    change[40:-40, 40:-40] = 0
    require(np.count_nonzero(change > 65) < 100, "定格画面边缘疑似残留刀具或其他物件")
    return frame


def picture(frame, source):
    bounds = fit_bounds(source.size)
    w, h = (2 * n for n in bounds)
    x, y = (3840 - w) // 2, (2160 - h) // 2
    actual = frame.crop((x, y, x + w, y + h))
    reference = source.resize((w, h), Image.Resampling.LANCZOS)

    # 低通后比对，减弱色度抽样和接缝对细线原图的影响。纯色图同样适用。
    def reduced(image):
        return np.asarray(
            image.resize((max(1, w // 6), max(1, h // 6)), Image.Resampling.BOX), dtype=np.float32
        )

    mae = float(np.mean(np.abs(reduced(actual) - reduced(reference))))
    require(mae < 20, "末帧与本次原图的等比居中结果差异过大")
    # 在扣除原图后按格内位置叠加明暗。深色图以高光为主，浅色图以暗缝为主。
    residual = np.asarray(actual.convert("L"), dtype=np.float32) - np.asarray(
        reference.convert("L")
    )
    counts = grid(len(BEATS), bounds)
    contrast = []
    for axis, count in enumerate(counts):
        profile = residual.mean(axis=axis)
        phase = ((np.arange(len(profile)) + 0.5) * count / len(profile)) % 1.0
        bins = min(12, len(profile) // count)
        means = [part.mean() for part in np.array_split(profile[np.argsort(phase)], bins)]
        contrast.append(round(float(np.ptp(means)), 2))
    require(min(contrast) > 1.5, "末帧缺少预期的细方格纹理")
    return {
        "area": [x, y, w, h],
        "grid": list(counts),
        "grid_contrast": contrast,
        "image_mae": round(mae, 2),
    }


def hold(path):
    raw = subprocess.check_output(
        command(
            path,
            "-an",
            "-vf",
            "scale=640:360:flags=area,format=gray",
            "-fps_mode",
            "passthrough",
            "-f",
            "rawvideo",
            start=27,
        )
    )
    tail = np.frombuffer(raw, np.uint8).reshape(-1, 360, 640)
    require(len(tail) == 180, "片尾定格不足 180 帧")
    variation = np.ptp(tail, axis=0)
    require(variation.mean() < 1.5 and variation.max() < 35, "片尾 3 秒内仍有明显变化")
    return len(tail)


def verify(video: Path, source: Path, *, silent=False, review=None) -> dict:
    """检查已落盘的 MP4，失败时抛出 RuntimeError。"""
    try:
        path = Path(video).resolve(strict=True)
        image = read_photo(source)
        streams(path, silent)
        audio = None if silent else sound(path)
        sheet = None if review is None else Image.new("RGB", (1536, 1152))
        frame = frames(path, sheet)
        stats = picture(frame, image)
        stats["hold_frames"] = hold(path)
        if review is not None:
            folder = Path(review)
            folder.mkdir(parents=True, exist_ok=True)
            require(
                not any((folder / name).exists() for name in ("sheet.jpg", "final.png")),
                "验片目录中已有同名文件，请换用新目录",
            )
            sheet.save(folder / "sheet.jpg", quality=94, subsampling=0)
            frame.save(folder / "final.png", compress_level=3)
        return {
            "resolution": [3840, 2160],
            "fps": 60,
            "frames": 1800,
            "seconds": 30,
            "audio": audio,
            **stats,
        }
    except (OSError, subprocess.SubprocessError, ValueError, IndexError, TypeError) as exc:
        raise RuntimeError(f"无法完成成片检查，{exc}") from exc


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("video", type=Path)
    parser.add_argument("image", type=Path)
    parser.add_argument("--silent", action="store_true", help="要求无音轨")
    parser.add_argument("--review", type=Path, help="保存分镜总览和末帧的目录")
    args = parser.parse_args()
    try:
        print(json.dumps(verify(args.video, args.image, silent=args.silent, review=args.review)))
    except RuntimeError as error:
        parser.exit(1, f"验片失败，{error}\n")
