"""用 ffprobe 只读检查微信红包封面主片，滑窗结果仅用于排查编码峰值。"""

import json
import os
import subprocess
from fractions import Fraction
from pathlib import Path


def _peak(packets, window):
    """按解码时间统计半开窗口 [t, t + window)，返回 kbit/s 和相对首包的秒数。"""
    left = total = peak = 0
    start = packets[0][0]
    for time, size in packets:
        total += size
        while time - packets[left][0] >= window:
            total -= packets[left][1]
            left += 1
        if total > peak:
            peak, start = total, packets[left][0]
    return peak * 8 / (1000 * window), float(start - packets[0][0])


def check_video(path: Path) -> tuple[float, list[str], list[str], list[str]]:
    """返回视频流时长（秒）、错误、警告与实测摘要。"""
    errors, warnings, notes = [], [], []
    fields = (
        "format=format_name,duration:format_tags=major_brand:"
        "stream=codec_name,pix_fmt,width,height,sample_aspect_ratio,avg_frame_rate,"
        "nb_read_frames,duration,time_base:packet=dts,size"
    )
    try:
        size = path.stat().st_size
        if size > 20_000_000:
            return 0.0, [f"主片 {size} 字节，超出 20 MB 预检上限"], [], []
        probe = subprocess.run(
            [os.environ.get("FFPROBE", "ffprobe"), "-v", "error", "-protocol_whitelist",
             "file", "-select_streams", "v:0", "-count_frames", "-show_entries", fields,
             "-of", "json", str(path.resolve())],
            capture_output=True, timeout=60, encoding="utf-8", errors="replace",
        )
        if probe.returncode or probe.stderr.strip():
            return 0.0, [f"ffprobe 读取或解码失败：{probe.stderr.strip()[:300]}"], [], []
        data = json.loads(probe.stdout)
        fmt, stream = data["format"], data["streams"][0]
        brand = fmt.get("tags", {}).get("major_brand", "").strip()
        codec, pixel = stream["codec_name"], stream["pix_fmt"]
        width, height = stream["width"], stream["height"]
        sar = stream.get("sample_aspect_ratio", "未知")
        duration, container = float(stream["duration"]), float(fmt["duration"])
        frames, fps = int(stream["nb_read_frames"]), float(Fraction(stream["avg_frame_rate"]))
        tick = Fraction(stream["time_base"])
        packets = [(int(p["dts"]) * tick, int(p["size"])) for p in data["packets"]]
        if min(duration, container, frames, fps, tick) <= 0 or not packets:
            raise ValueError("缺少有效的时长、帧数、帧率或视频数据包")
    except (OSError, subprocess.TimeoutExpired) as exc:
        return 0.0, [f"无法检查 {path}，请核实文件及 ffprobe 路径（FFPROBE）：{exc}"], [], []
    except (ValueError, KeyError, IndexError, TypeError, ZeroDivisionError) as exc:
        return 0.0, [f"无法解析主片视频流或数据包：{exc}"], [], []

    notes.append(f"主片 {size} 字节，{brand} / {codec} / {pixel}，{width}×{height}，"
                 f"像素比 {sar}，{duration:g} s，{fps:g} fps，{frames} 帧")
    if "mp4" not in fmt["format_name"].split(",") or not brand.lower().startswith(
        ("iso", "mp4", "avc1", "m4v", "dash", "msnv")
    ):
        errors.append(f"未确认 MP4 容器，主品牌为 {brand!r}")
    if codec != "h264" or not pixel.startswith(("yuv420p", "yuvj420p")):
        errors.append("请将主片编码为 H.264/AVC、YUV 4:2:0")
    elif pixel != "yuv420p":
        warnings.append("建议导出 8 位 yuv420p 以提高兼容性")
    if sar in ("未知", "N/A", "0:1"):
        warnings.append("未明确标注方形像素，建议重新导出并设置 SAR 1:1")
    elif sar != "1:1":
        errors.append("主片像素宽高比须为 1:1")
    if width >= 2160 or height >= 3840:
        errors.append("主片分辨率须低于 2160×3840")
    if width * 4 != height * 3:
        warnings.append("主片画幅建议为 3:4，请核对裁切和挂件对齐")
    if not (1 <= duration <= 3 and 1 <= container <= 3):
        errors.append(f"视频流和容器应为 1–3 秒，实测 {duration:g} 和 {container:g} 秒")
    if fps > 30:
        errors.append("主片帧率超过 30 fps")
    elif fps != 24:
        warnings.append("主片非 24 fps，请按时间戳检查与挂件的同步")

    file_rate = size * 8 / (container * 1000)
    video_rate = sum(n for _, n in packets) * 8 / (duration * 1000)
    notes.append(f"容器平均 {file_rate:.2f} kbit/s，视频流平均 {video_rate:.2f} kbit/s，"
                 f"首包 {packets[0][1]} 字节")
    if max(file_rate, video_rate) > 3000:
        errors.append("平均码率超过 3000 kbit/s，请降低目标码率并留出余量")
    for window in (0.25, 1):
        peak, start = _peak(packets, window)
        notes.append(f"视频流 {window} s 滑窗峰值 {peak:.2f} kbit/s，距首包 {start:.3f} s 起")
        if peak > 3000:
            warnings.append(f"{window} s 滑窗峰值偏高，建议限制峰值并留余量，此项仅作本地诊断")
    return duration, errors, warnings, notes
