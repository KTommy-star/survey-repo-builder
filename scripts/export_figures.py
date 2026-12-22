#!/usr/bin/env python3
"""export_figures.py — vector figure PDFs -> cropped PNG (click-to-open) + WebP (README / site inline).

Pipeline for swapping in vector figure PDFs:

    pdftoppm -r 300 -png -singlefile 01-可编辑.pdf -> page raster (A4 landscape + margins)
    crop to the non-white bbox (threshold 8/255) + 26 px pad
    -> PNG  (assets/figures/<name>.png,  keep for "open full size")
    -> WebP (assets/figures/<name>.webp, 2000 px wide, q88 — README inline)
    -> WebP (site/assets/figures/<name>.webp, 1800 px wide, q84 — inlined as data URI)

Usage:
    python3 export_figures.py <pdf_dir> <out_dir> \
        --map "01=fig01-overview,02=fig02-pipeline,..." \
        [--dpi 300] [--pad 26] [--webp 2000] [--webp-q 88] \
        [--site-out site/assets/figures] [--site-webp 1800] [--site-q 84]

Notes
  * file names must stay unchanged so README / site / JS references keep working.
  * run paper_brief.py / extract_matrix.py diffs first: if captions and numbers are
    unchanged you can swap files only; otherwise update copy in the same commit.
  * needs `pdftoppm` (poppler) on PATH and Pillow.
"""
from __future__ import annotations

import argparse
import glob
import os
import shutil
import subprocess
import sys
import tempfile

from PIL import Image, ImageChops


def find_pdf(pdf_dir: str, key: str) -> str:
    cands = sorted(glob.glob(os.path.join(pdf_dir, key + "*.pdf")))
    if not cands:
        sys.exit("no PDF starting with %r in %s" % (key, pdf_dir))
    return cands[0]


def rasterise(pdf: str, dpi: int, tmpdir: str, key: str) -> Image.Image:
    base = os.path.join(tmpdir, "page_" + key)
    r = subprocess.run(["pdftoppm", "-r", str(dpi), "-png", "-singlefile", pdf, base],
                       capture_output=True, text=True)
    if r.returncode != 0:
        sys.exit("pdftoppm failed for %s: %s" % (pdf, r.stderr.strip()))
    return Image.open(base + ".png").convert("RGB")


def crop_to_content(im: Image.Image, pad: int, thr: int = 8) -> tuple[Image.Image, tuple[int, int, int, int]]:
    white = Image.new("RGB", im.size, (255, 255, 255))
    bbox = ImageChops.difference(im, white).convert("L").point(lambda v: 255 if v > thr else 0).getbbox()
    if not bbox:
        sys.exit("page looks empty — wrong PDF?")
    x0, y0, x1, y1 = bbox
    box = (max(0, x0 - pad), max(0, y0 - pad), min(im.width, x1 + pad), min(im.height, y1 + pad))
    return im.crop(box), box


def main() -> int:
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("pdf_dir")
    ap.add_argument("out_dir")
    ap.add_argument("--map", required=True, help='e.g. "01=fig01-decision-commitments,02=fig02-..."')
    ap.add_argument("--dpi", type=int, default=300)
    ap.add_argument("--pad", type=int, default=26)
    ap.add_argument("--webp", type=int, default=2000, help="README webp width (0 = skip)")
    ap.add_argument("--webp-q", type=int, default=88)
    ap.add_argument("--site-out", default="", help="dir for the inlined site webp copies")
    ap.add_argument("--site-webp", type=int, default=1800)
    ap.add_argument("--site-q", type=int, default=84)
    a = ap.parse_args()

    pairs = []
    for item in a.map.split(","):
        if "=" not in item:
            sys.exit("bad --map item: %r" % item)
        k, n = item.split("=", 1)
        pairs.append((k.strip(), n.strip()))

    os.makedirs(a.out_dir, exist_ok=True)
    if a.site_out:
        os.makedirs(a.site_out, exist_ok=True)
    tmpdir = tempfile.mkdtemp(prefix="figs_")
    try:
        print("%-28s %-10s %-9s %-9s %-9s" % ("name", "crop px", "png KB", "webp KB", "site KB"))
        for key, name in pairs:
            pdf = find_pdf(a.pdf_dir, key)
            page = rasterise(pdf, a.dpi, tmpdir, key)
            crop, _ = crop_to_content(page, a.pad)
            png = os.path.join(a.out_dir, name + ".png")
            crop.save(png, optimize=True)
            row = ["%s" % name, "%dx%d" % crop.size, "%d" % (os.path.getsize(png) // 1024)]
            if a.webp:
                w = min(a.webp, crop.width)
                h = round(crop.height * w / crop.width)
                wp = os.path.join(a.out_dir, name + ".webp")
                crop.resize((w, h), Image.LANCZOS).save(wp, "WEBP", quality=a.webp_q, method=6)
                row.append("%d" % (os.path.getsize(wp) // 1024))
            else:
                row.append("-")
            if a.site_out:
                w = min(a.site_webp, crop.width)
                h = round(crop.height * w / crop.width)
                sp = os.path.join(a.site_out, name + ".webp")
                crop.resize((w, h), Image.LANCZOS).save(sp, "WEBP", quality=a.site_q, method=6)
                row.append("%d" % (os.path.getsize(sp) // 1024))
            else:
                row.append("-")
            print("%-28s %-10s %-9s %-9s %-9s" % tuple(row))
        print("\nnext: rebuild the single-file site (inline_site_assets.py) and update docs/asset-provenance.md")
    finally:
        shutil.rmtree(tmpdir, ignore_errors=True)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
