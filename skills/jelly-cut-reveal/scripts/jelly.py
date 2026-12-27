"""Render one local image as a 4K jelly reveal, or export preview stills."""

import argparse
import json
import math
import os
import shutil
import subprocess
import sys
import tempfile
import time
from pathlib import Path

FPS = 60
COUNT = FPS * 30
ROOT = Path(__file__).resolve().parents[1]
AUDIO = ROOT / "assets" / "chops.m4a"


def exposure(t, bounds, state):
    from motion import motion

    if not state["playing"]:
        return (0.0, 0.0), 1
    dt = 0.13 / FPS
    a, b = (motion(t + step, bounds) for step in (-dt, dt))
    if a["stage"] != b["stage"] or not a["playing"] or not b["playing"]:
        return (0.0, 0.0), 1
    dx, dy = (v - u for u, v in zip(a["origin"], b["origin"]))
    length = math.hypot(dx, dy)
    if length < 0.8:
        return (0.0, 0.0), 1
    factor = min(1.0, 58.0 / length)
    return (factor * dx, factor * dy), min(26, math.ceil(length / 2.4) + 1)


def encoder(ff, which):
    cpu = ["-c:v", "libx264", "-preset", "fast", "-crf", "14"]
    gpu = [
        "-c:v",
        "h264_nvenc",
        "-preset",
        "p6",
        "-tune",
        "hq",
        "-rc",
        "vbr",
        "-b:v",
        "0",
        "-cq",
        "14",
        "-rc-lookahead",
        "24",
        "-spatial-aq",
        "1",
        "-aq-strength",
        "6",
        "-bf",
        "3",
        "-b_ref_mode",
        "middle",
        "-multipass",
        "fullres",
    ]
    # Listing an encoder does not imply the local driver can run it at UHD.
    for options in {"cpu": [cpu], "nvenc": [gpu], "auto": [gpu, cpu]}[which]:
        probe = subprocess.run(
            [
                ff,
                "-nostdin",
                "-v",
                "error",
                "-f",
                "lavfi",
                "-i",
                "color=s=3840x2160:r=60",
                "-frames:v",
                "2",
                *options,
                "-f",
                "null",
                "-",
            ],
            capture_output=True,
            check=False,
        )
        if probe.returncode == 0:
            return options
        print(probe.stderr.decode("utf8", "replace").strip(), file=sys.stderr)
    raise RuntimeError("没有可用的 4K H.264 编码器。请检查 FFmpeg 或驱动。")


def encode(source, movie, which, silent):
    import imageio_ffmpeg
    from motion import motion
    from render import Renderer

    scene = Renderer(source)
    ff = imageio_ffmpeg.get_ffmpeg_exe()
    codec = encoder(ff, which)
    audio = (
        ["-map", "0:v:0", "-an"]
        if silent
        else ["-i", str(AUDIO), "-map", "0:v:0", "-map", "1:a:0", "-c:a", "copy"]
    )
    convert = (
        "scale=in_range=full:out_range=tv:out_color_matrix=bt709:"
        "flags=accurate_rnd+full_chroma_int,format=yuv420p"
    )
    metadata = (
        "h264_metadata=video_full_range_flag=0:colour_primaries=1:"
        "transfer_characteristics=1:matrix_coefficients=1"
    )
    cmd = [
        ff,
        "-hide_banner",
        "-v",
        "error",
        "-n",
        "-f",
        "rawvideo",
        "-pix_fmt",
        "rgba",
        "-s:v",
        "3840x2160",
        "-r",
        str(FPS),
        "-i",
        "pipe:0",
        *audio,
        "-vf",
        convert,
        *codec,
        "-g",
        "120",
        "-profile:v",
        "high",
        "-force_key_frames",
        "1,3,5,27",
        "-color_range",
        "tv",
        "-colorspace",
        "bt709",
        "-color_primaries",
        "bt709",
        "-color_trc",
        "bt709",
        "-bsf:v",
        metadata,
        "-map_metadata",
        "-1",
        "-movflags",
        "+faststart",
        str(movie),
    ]
    print(f"{codec[1]} | 3840 × 2160 | {FPS} fps | {scene.grids[-1]}", flush=True)
    prev = None
    start = time.monotonic()
    with subprocess.Popen(cmd, stdin=subprocess.PIPE, bufsize=4 * 1024 * 1024) as p:
        try:
            for frame in range(COUNT):
                t = frame / FPS
                state = motion(t, scene.bounds)
                if state != prev:
                    travel, taps = exposure(t, scene.bounds, state)
                    scene.bind(dict(**state, shutterTravel=travel, shutterTaps=taps))
                    scene.vao.render(vertices=3)
                    rgba = scene.fbo.read(components=4, alignment=4)
                    prev = state
                p.stdin.write(rgba)
                if (frame + 1) % 180 == 0:
                    print(f"{frame + 1}/{COUNT}  {time.monotonic() - start:.1f}s", flush=True)
        finally:
            p.stdin.close()
        if p.wait():
            raise RuntimeError("FFmpeg 编码失败。请检查空间和编码器，必要时指定 --encoder cpu。")
    scene.ctx.release()


def publish(src, dest):
    # Atomically publish on filesystems with hard links. Exclusive copying
    # also protects existing files on portable disks without link support.
    try:
        os.link(src, dest)
    except FileExistsError:
        raise
    except OSError:
        with src.open("rb") as reader, dest.open("xb") as writer:
            shutil.copyfileobj(reader, writer, 1024 * 1024)


def main():
    p = argparse.ArgumentParser(description="果冻切分显像，默认输出 30 秒 4K MP4。")
    p.add_argument("image", type=Path, help="一张本地图片")
    p.add_argument("--out", type=Path, help="新 MP4 路径，预览模式下为新目录")
    p.add_argument("--preview", action="store_true", help="只生成关键帧和离线预览页")
    p.add_argument("--encoder", choices=("auto", "nvenc", "cpu"), default="auto")
    p.add_argument("--silent", action="store_true", help="不要切菜声")
    p.add_argument("--review", type=Path, help="另存验片总览和末帧的新目录")
    args = p.parse_args()
    if not args.image.is_file():
        p.error("找不到输入图片。请传入本次图片的实际路径。")
    if args.preview and (args.review or args.silent or args.encoder != "auto"):
        p.error("预览只需图片、--preview 和可选的 --out。")
    suffix = "-关键帧" if args.preview else "-果冻显像-4K.mp4"
    target = (args.out or Path(args.image.stem + suffix)).absolute()
    if not args.preview and target.suffix.lower() != ".mp4":
        p.error("成片路径必须以 .mp4 结尾。")
    if args.preview and target.suffix.lower() == ".mp4":
        p.error("请给 --preview 指定目录名。")
    for path in [target] + ([args.review] if args.review else []):
        if path.exists() or path.is_symlink():
            p.error(f"{path} 已存在，请另存新路径。")
        if ROOT in path.resolve().parents:
            p.error("请将结果保存到项目工作区，避免写入 Skill 安装目录。")
    if args.review and (
        target == args.review.absolute() or target in args.review.absolute().parents
    ):
        p.error("验片目录不能占用成片路径。")
    if args.preview:
        from preview import make

        target.mkdir(parents=True)
        make(args.image, target)
        print(target / "index.html")
        return
    if not args.silent and not AUDIO.is_file():
        raise FileNotFoundError("缺少 assets/chops.m4a，请恢复完整的 Skill 资源。")
    from verify import verify

    target.parent.mkdir(exist_ok=True, parents=True)
    with tempfile.TemporaryDirectory(dir=target.parent, prefix=".jelly-") as temp:
        movie = Path(temp) / "render.mp4"
        encode(args.image, movie, args.encoder, args.silent)
        report = verify(movie, args.image, silent=args.silent, review=args.review)
        publish(movie, target)
    print(json.dumps(report, ensure_ascii=False))
    print(target)


if __name__ == "__main__":
    try:
        main()
    except ImportError as exc:
        sys.exit(f"{exc}。请使用当前 Python 安装 scripts/requirements.txt 中的依赖。")
    except (ValueError, RuntimeError, OSError) as exc:
        sys.exit(f"生成失败。{exc}")
