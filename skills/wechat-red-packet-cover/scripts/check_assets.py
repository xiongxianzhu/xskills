"""只读检查微信红包封面上传件。每组依次传入封面图、封面挂件和气泡挂件。"""

import argparse
from io import BytesIO
from pathlib import Path
from zipfile import BadZipFile, ZipFile

from PIL import Image, ImageChops

from video_check import check_video


SIZES = {"封面图": (957, 1278), "封面挂件": (1053, 1746), "气泡挂件": (480, 384)}
FORMATS = {".jpg": "JPEG", ".jpeg": "JPEG", ".png": "PNG"}


def load_cover_mask(path):
    """只检查纯白内区，轮廓抗锯齿过渡带交给合成复核。"""
    with Image.open(path) as mask:
        if mask.size != SIZES["封面挂件"] or mask.mode not in ("1", "L"):
            raise ValueError("封面轮廓蒙版应为 1053×1746 黑白或灰度图")
        gray = mask.convert("L")
        if gray.getextrema() != (0, 255):
            raise ValueError("轮廓蒙版应同时包含纯白封面内区和纯黑外区")
        return gray.point(lambda v: 255 if v == 255 else 0)


def check_image(data, role, expected_format, cover_mask=None):
    """返回解码后的像素，兼容带 tRNS 的索引色 PNG。"""
    with Image.open(data) as image:
        if image.format != expected_format or getattr(image, "n_frames", 1) != 1:
            raise ValueError(f"应为单帧 {expected_format}，实际为 {image.format}")
        if image.size != SIZES[role]:
            raise ValueError(f"实际尺寸 {image.size}，应为 {SIZES[role]}")
        rgba = image.convert("RGBA")
    alpha = rgba.getchannel("A")
    lo, hi = alpha.getextrema()
    if role != "封面图" and lo != 0:
        raise ValueError("挂件缺少全透明背景")
    if role == "封面挂件" and cover_mask is not None:
        overlap = ImageChops.multiply(alpha, cover_mask).getbbox()
        if overlap:
            raise ValueError(f"挂件侵入封面内区 {overlap}，请将框内图案保留在主图")
    if role == "气泡挂件" and alpha.crop((0, 96, 480, 312)).getbbox():
        raise ValueError("气泡挂件第 96–311 行存在非透明像素（从 0 计）")
    if not hi and role == "封面图":
        raise ValueError("封面图全透明")
    return rgba


def check_size(path, limit):
    size = path.stat().st_size
    if size > limit:
        raise ValueError(f"实际 {size} B，超过保守预算 {limit} B")
    return size


def near_waist(image):
    # 2026 PSD 腰封附近的保守检查框。官方示意有弧线，此处只提醒复核。
    return image.getchannel("A").crop((144, 1326, 909, 1626)).getbbox() is not None


def check_still(path, role, warnings, cover_mask):
    fmt = FORMATS.get(path.suffix.lower())
    if not fmt or (role != "封面图" and fmt != "PNG"):
        raise ValueError("封面图需 PNG/JPG/JPEG，挂件需 PNG")
    size = check_size(path, 500_000 if role == "封面图" else 300_000)
    image = check_image(path, role, fmt, cover_mask)
    if not image.getchannel("A").getbbox():
        raise ValueError("全透明空图")
    if role == "封面挂件" and near_waist(image):
        warnings.append("封面挂件靠近腰封遮挡区，需套版检查")
    print(f"{role} {fmt} {image.width}×{image.height}，{size} B")


def check_sequence(path, role, warnings, cover_mask):
    if path.suffix.lower() != ".zip":
        raise ValueError("动态序列需 ZIP")
    size = check_size(path, 50_000_000 if role == "封面图" else 20_000_000)
    with ZipFile(path) as archive:
        names = sorted(archive.namelist())
        count = len(names)
        if not 24 <= count <= 72:
            raise ValueError(f"共 {count} 项，应有 24–72 帧")
        if names != [f"{n:05d}.png" for n in range(1, count + 1)]:
            raise ValueError("ZIP 根目录只放从 00001.png 起连续编号的 PNG")
        first = None
        changed = visible = False
        risk = []
        for name in names:
            if archive.getinfo(name).file_size > 32_000_000:
                raise ValueError(f"{name} 超出单帧本地解压安全预算")
            try:
                frame = check_image(BytesIO(archive.read(name)), role, "PNG", cover_mask)
            except (ValueError, OSError, BadZipFile) as exc:
                raise ValueError(f"{name} {exc}") from exc
            if first is None:
                first = frame
            changed = changed or frame != first
            visible = visible or bool(frame.getchannel("A").getbbox())
            if role == "封面挂件" and near_waist(frame):
                risk.append(name)
        if not visible:
            raise ValueError("整组序列全透明")
        if not changed:
            raise ValueError("所有帧像素完全相同，未形成动画")
        if risk:
            warnings.append(f"封面挂件有 {len(risk)} 帧靠近腰封，从 {risk[0]} 起套版检查")
    w, h = SIZES[role]
    print(f"{role} {w}×{h}，{count} 帧，按 24 fps 为 {count / 24:.3f} s，{size} B")
    return count / 24


def check_set(paths, dynamic, cover_mask):
    errors, warnings, durations = [], [], []
    print("动态版" if dynamic else "静态版")
    for role, path in zip(SIZES, paths):
        try:
            if not dynamic or role == "气泡挂件":
                check_still(path, role, warnings, cover_mask)
            elif role == "封面图" and path.suffix.lower() == ".mp4":
                duration, failed, alerts, details = check_video(path)
                errors.extend(failed)
                warnings.extend(alerts)
                for line in details:
                    print(line)
                if duration:
                    durations.append(duration)
            else:
                durations.append(check_sequence(path, role, warnings, cover_mask))
        except (OSError, ValueError, BadZipFile, RuntimeError, Image.DecompressionBombError) as exc:
            errors.append(f"{role} {path.name} — {exc}")
    if len(durations) == 2 and abs(durations[0] - durations[1]) > 0.5 / 24:
        errors.append("主图与封面挂件时长相差超过半个序列帧，请重新对齐时间轴")
    for alert in warnings:
        print("提醒", alert)
    for error in errors:
        print("失败", error)
    return not errors


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    for mode in ("static", "dynamic"):
        parser.add_argument("--" + mode, type=Path, nargs=3, metavar=("COVER", "WIDGET", "BUBBLE"))
    parser.add_argument("--cover-mask", type=Path, help="封面外轮廓灰度蒙版，白内黑外")
    args = parser.parse_args()
    if not (args.static or args.dynamic):
        parser.error("至少指定 --static 或 --dynamic 一组素材")
    mask = None
    if args.cover_mask:
        try:
            mask = load_cover_mask(args.cover_mask)
        except (OSError, ValueError, Image.DecompressionBombError) as exc:
            parser.error(str(exc))
    else:
        print("提醒 未提供轮廓蒙版，未自动检查封面挂件是否侵入框内")
    results = [check_set(paths, dynamic, mask)
               for paths, dynamic in ((args.static, False), (args.dynamic, True)) if paths]
    if all(results):
        print("本地文件检查通过。仍需复核提醒、合成画面与微信实际效果。")
        return 0
    return 1


if __name__ == "__main__":
    raise SystemExit(main())
