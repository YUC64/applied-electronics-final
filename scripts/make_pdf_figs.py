# -*- coding: utf-8 -*-
"""由 source/第三次作業.pdf、第四次作業.pdf 擷取原題電路圖 → figs/pdf/hwN-K.png

流程：抓 PDF 內嵌圖 → 去背（平場校正，藍底影印頁轉灰階）→ 放大 3 倍 → 輸出 PNG。
用法：python scripts/make_pdf_figs.py
"""
import os
import re
import tempfile

import numpy as np
import pymupdf
from PIL import Image, ImageFilter, ImageOps

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
SRC = os.path.join(ROOT, "source")
OUT = os.path.join(ROOT, "figs", "pdf")
CN = "一二三四五六七八九十"
WIDTH_WHITE = {"h4-2": 185.0, "h4-3": 185.0, "h4-5": 150.0}   # 手動微調白點
CROP_BOTTOM = {"h4-3": 0.07}                                    # 裁掉頁面殘字（FIG. 7.86）


def heading_no(txt):
    m = re.match(r"^([一二三四五六七八九十]+)\s*[、.．]", txt.strip())
    if not m:
        return None
    s = m.group(1)
    if s == "十":
        return 10
    if s.startswith("十"):
        return 10 + CN.index(s[1]) + 1
    return CN.index(s) + 1 if len(s) == 1 else None


def tint_frac(im):
    a = np.asarray(im.convert("RGB")).astype(np.int16)
    bright = a.mean(2) > 150
    return float(((a[:, :, 2] - a[:, :, 0]) > 25)[bright].mean()) if bright.any() else 0.0


def flatten(im):
    """彩色頁：除模糊背景 → 各色版白點校正 → 輕微對比。"""
    a = np.asarray(im.convert("RGB")).astype(np.float32)
    bg = np.asarray(im.convert("L").filter(ImageFilter.GaussianBlur(radius=max(8, im.width // 7)))).astype(np.float32)
    bg = np.clip(bg, 30, 255)
    out = np.clip(a * (float(np.percentile(bg, 97)) / bg[:, :, None]), 0, 255)
    img = Image.fromarray(out.astype(np.uint8))
    b = np.asarray(img).astype(np.float32)
    for c in range(3):
        p = np.percentile(b[:, :, c], 97)
        b[:, :, c] = np.clip(b[:, :, c] * (255.0 / max(p, 1.0)), 0, 255)
    return ImageOps.autocontrast(Image.fromarray(b.astype(np.uint8)), cutoff=(0.2, 8))


def clean_gray(im, white_point):
    """藍底影印頁：轉灰階 → 平場 → 白點拉到 white_point。"""
    g = im.convert("L")
    bg = np.asarray(g.filter(ImageFilter.GaussianBlur(radius=max(10, im.width // 6)))).astype(np.float32)
    bg = np.clip(bg, 25, 255)
    a = np.asarray(g).astype(np.float32)
    out = np.clip(a * (float(np.percentile(bg, 95)) / bg), 0, 255)
    out = ImageOps.autocontrast(Image.fromarray(out.astype(np.uint8), "L"), cutoff=(0.3, 12))
    arr = np.asarray(out).astype(np.float32)
    arr = np.clip(arr * (255.0 / white_point), 0, 255)
    return Image.fromarray(arr.astype(np.uint8), "L").convert("RGB")


def main():
    os.makedirs(OUT, exist_ok=True)
    tmp = tempfile.mkdtemp(prefix="hwfigs_")
    for tag, fn in (("h3", "第三次作業.pdf"), ("h4", "第四次作業.pdf")):
        doc = pymupdf.open(os.path.join(SRC, fn))
        heads = []
        for pi, page in enumerate(doc):
            for b in page.get_text("blocks"):
                no = heading_no(b[4])
                if no:
                    heads.append((pi, b[1], no))
        for pi, page in enumerate(doc):
            same = [h for h in heads if h[0] == pi]
            for info in page.get_image_info(xrefs=True):
                if not same:
                    continue
                top = info["bbox"][1]
                h = min(same, key=lambda x: abs(x[1] - top))
                pid = f"{tag}-{h[2]}"
                im_bytes = doc.extract_image(info["xref"])["image"]
                raw_path = os.path.join(tmp, pid + ".img")
                with open(raw_path, "wb") as f:
                    f.write(im_bytes)
                raw = Image.open(raw_path).convert("RGB")
                if tint_frac(raw) > 0.2:
                    im = clean_gray(raw, WIDTH_WHITE.get(pid, 150.0))
                else:
                    im = flatten(raw)
                if pid in CROP_BOTTOM:
                    im = im.crop((0, 0, im.width, int(im.height * (1 - CROP_BOTTOM[pid]))))
                w, h2 = im.size
                up = im.resize((w * 3, h2 * 3), Image.LANCZOS).filter(
                    ImageFilter.UnsharpMask(radius=1.3, percent=70, threshold=3))
                out_png = os.path.join(OUT, pid + ".png")
                up.save(out_png, optimize=True)
                print(pid, raw.size, "->", up.size, os.path.getsize(out_png) // 1024, "KB")
    print("done ->", OUT)


if __name__ == "__main__":
    main()
