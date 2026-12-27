"""Export full-resolution stills and an offline gallery without encoding a movie."""

import json
from pathlib import Path

from motion import BEATS, motion, strikes
from PIL import Image, ImageChops, ImageDraw, ImageFont
from render import Renderer

FRAMES = [
    (0.50, "果冻开场"),
    (1.57, "立刃对齐"),
    (1.98, "纵向落刀"),
    (2.94, "一分为二"),
    (3.97, "横向落刀"),
    (4.94, "四块回弹"),
    (5.91, "左侧细分"),
    (8.11, "上半部显色"),
    (10.36, "右侧分块"),
    (12.38, "下半部显色"),
    (13.49, "明暗分区"),
    (14.33, "局部细分"),
    (15.38, "轮廓浮现"),
    (16.87, "色块拼合"),
    (17.19, "轮廓显色"),
    (18.94, "层次加深"),
    (20.37, "细节显现"),
    (21.99, "细化纹理"),
    (23.87, "细格成形"),
    (26.74, "最后一次落刀"),
    (28.50, "细方格定格"),
]
SELECT = (0, 2, 3, 4, 5, 6, 7, 10, 13, 15, 17, 20)
TEMPLATE = Path(__file__).resolve().parents[1] / "assets" / "viewer.html"


def sheet_font():
    # Known CJK fonts only. Fall back to ASCII time codes on minimal systems.
    for name in (
        "msyh.ttc",
        "simhei.ttf",
        "PingFang.ttc",
        "STHeiti Medium.ttc",
        "NotoSansCJK-Regular.ttc",
        "NotoSansCJKsc-Regular.otf",
        "wqy-zenhei.ttc",
        "DejaVuSans.ttf",
        "Arial.ttf",
    ):
        try:
            return ImageFont.truetype(name, 24), name not in ("DejaVuSans.ttf", "Arial.ttf")
        except OSError:
            continue
    return ImageFont.load_default(), False


def contact_sheet(folder, samples):
    w, h = 640, 360
    margin, gap, header, caption = 36, 20, 94, 64
    width = 2 * margin + 3 * w + 2 * gap
    sheet = Image.new("RGB", (width, header + 4 * (h + caption) + 12), "#1c1b19")
    draw = ImageDraw.Draw(sheet)
    font, chinese = sheet_font()
    title = "果冻显像    /    关键帧预览" if chinese else "Jelly Cut Reveal"
    draw.text((margin, 30), title, fill="#fff9eb", font=font)
    label = "3840 x 2160    /    30 s"
    draw.text(
        (width - margin - draw.textlength(label, font=font), 30), label, fill="#cfc7bf", font=font
    )
    for j, index in enumerate(SELECT):
        t, title = FRAMES[index]
        x = margin + (w + gap) * (j % 3)
        y = header + (h + caption) * (j // 3)
        sheet.paste(samples[index], (x, y))
        draw.text((x, y + h + 10), f"{t:05.2f} s", fill="#edc997", font=font)
        if chinese:
            draw.text((x + 130, y + h + 10), title, fill="#fff9eb", font=font)
    sheet.save(folder / "overview.jpg", quality=95, subsampling=0)


def make(avatar: Path, folder: Path) -> None:
    template = TEMPLATE.read_text(encoding="utf-8")
    marker = "const frames = [];"
    if template.count(marker) != 1:
        raise RuntimeError("预览模板缺少唯一的帧列表入口")
    renderer = Renderer(avatar)
    for sub in ("frames", "thumbs"):
        (folder / sub).mkdir()

    items, samples = [], {}
    for i, (t, title) in enumerate(FRAMES):
        src = f"frames/{i + 1:02d}.png"
        thumb = f"thumbs/{i + 1:02d}.jpg"
        image = renderer.still(t)
        image.save(folder / src, compress_level=3)
        small = image.resize((640, 360), Image.Resampling.LANCZOS)
        small.save(folder / thumb, quality=93, subsampling=0)
        if i in SELECT:
            samples[i] = small
        items.append({"time": t, "title": title, "src": src, "thumb": thumb})
        print(f"[{i + 1:02d}/{len(FRAMES)}] {t:05.2f} s", flush=True)

    bx, by = renderer.bounds
    for t in (27.0, 29.999):
        if (
            motion(t, renderer.bounds)["playing"]
            or ImageChops.difference(image, renderer.still(t)).getbbox()
        ):
            raise RuntimeError("结尾未保持无刀定格")
    contact_sheet(folder, samples)
    manifest = {
        "canvas": image.size,
        "duration": 30,
        "hold": [27, 30],
        "final_grid": renderer.grids[-1],
        "portrait_bbox": [1920 - bx, 1080 - by, 1920 + bx, 1080 + by],
        "knife": "edge-down",
        "presses": [strikes(i) for i in range(len(BEATS))],
        "frames": items,
    }
    (folder / "manifest.json").write_text(
        json.dumps(manifest, indent=2, ensure_ascii=False), encoding="utf-8"
    )
    page = template.replace(marker, f"const frames = {json.dumps(items, ensure_ascii=False)};")
    (folder / "index.html").write_text(page, encoding="utf-8")
