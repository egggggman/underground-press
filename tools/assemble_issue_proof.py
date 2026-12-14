#!/usr/bin/env python3
"""Assemble the Issue 001 Prototype v0.1 10-page PROOF PDF (11x17 in pages, raster, proof-grade only).

Page sources (each is reported in the output manifest; nothing is redrawn or restyled here):
  1      approved Page One benchmark PNG (protected; proof-grade 1009x1559, ~92 ppi) given with --page1
  2, 3   issues/issue_001/production/pages-2-3/*.png   (HTML builder output)
  4      issues/issue_001/production/page-4/*.png  (PR #34 official Page 4 prototype)
  5-7,10 issues/issue_001/production/pages-5-10/_generated/*.png   (run templates/newspaper-pages/build_pages_5_10.py)
  8, 9   issues/issue_001/production/puzzle-dojo/issue_001_pages_8_9.svg rendered and split (locked Puzzle Dojo spread)

    python tools/assemble_issue_proof.py --page1 path/to/issue_001_page_one_polished_press_v3.png [--out DIR]

Output (git-ignored): proof/_generated/issue_001_prototype_v0.1_proof.pdf, per-page JPEGs, proof_manifest.json.
This is a review proof. It is not print approved and no page is marked print-ready.
"""
from __future__ import annotations

import argparse
import hashlib
import json
import sys
from pathlib import Path

import img2pdf
from PIL import Image
from playwright.sync_api import sync_playwright

ROOT = Path(__file__).resolve().parents[1]
PROD = ROOT / "issues/issue_001/production"
CONTRACT = json.loads((ROOT / "design-system/issue-production-v1/page_contract.json").read_text())
# HQ Decision 13 (2026-12-14): the contract names both assets for their roles. This legacy assembler checks the
# Page One EXECUTION BENCHMARK raster it was written for; the Golden Image (golden_image_sha256) is the visual canon
# and is checked by tools/validate_page1_candidate.py.
BENCHMARK_SHA = CONTRACT["page_one_execution_benchmark_sha256"]
GOLDEN_IMAGE_SHA = CONTRACT["golden_image_sha256"]
W_IN, H_IN, DPI = 11, 17, 150
SIZE = (W_IN * DPI, H_IN * DPI)

HTML_PAGES = {
    2: PROD / "pages-2-3/issue_001_page_2_city_beat.png",
    3: PROD / "pages-2-3/issue_001_page_3_neighborhood_watch.png",
    4: PROD / "page-4/issue_001_page_4_editorial_opinion.png",
    5: PROD / "pages-5-10/_generated/issue_001_page_5_arts_music_entertainment.png",
    6: PROD / "pages-5-10/_generated/issue_001_page_6_business_neighborhood_life.png",
    7: PROD / "pages-5-10/_generated/issue_001_page_7_community_classifieds.png",
    10: PROD / "pages-5-10/_generated/issue_001_page_10_back_page.png",
}
SPREAD = PROD / "puzzle-dojo/issue_001_pages_8_9.svg"


def sha(p: Path) -> str:
    return hashlib.sha256(p.read_bytes()).hexdigest()


def render_spread(out: Path) -> tuple[Path, Path]:
    with sync_playwright() as p:
        b = p.chromium.launch()
        pg = b.new_page(viewport={"width": 1056, "height": 3264}, device_scale_factor=2)
        pg.goto(f"file://{SPREAD}")
        pg.wait_for_timeout(1500)
        full = out / "_spread_8_9.png"
        pg.screenshot(path=str(full), clip={"x": 0, "y": 0, "width": 1056, "height": 3264})
        b.close()
    im = Image.open(full).convert("RGB")
    h = im.height // 2
    a, c = out / "_page8.png", out / "_page9.png"
    im.crop((0, 0, im.width, h)).save(a)
    im.crop((0, h, im.width, im.height)).save(c)
    return a, c


def main() -> int:
    ap = argparse.ArgumentParser()
    ap.add_argument("--page1", required=True, type=Path)
    ap.add_argument("--out", type=Path, default=PROD / "proof/_generated")
    a = ap.parse_args()
    a.out.mkdir(parents=True, exist_ok=True)
    if sha(a.page1) != BENCHMARK_SHA:
        print(f"Page One file is not the Page One execution benchmark (sha {sha(a.page1)[:12]}...)", file=sys.stderr)
        return 1
    sources = {1: a.page1}
    sources.update(HTML_PAGES)
    missing = [k for k, v in sources.items() if not v.is_file()]
    if missing:
        print(f"missing page images for pages {missing}; build them first", file=sys.stderr)
        return 1
    p8, p9 = render_spread(a.out)
    sources[8], sources[9] = p8, p9
    jpgs, manifest = [], []
    for n in range(1, 11):
        src = sources[n]
        im = Image.open(src).convert("RGB")
        ratio_err = abs(im.width / im.height - 792 / 1224)
        out = a.out / f"page_{n:02d}.jpg"
        im.resize(SIZE, Image.LANCZOS).save(out, quality=90, dpi=(DPI, DPI))
        jpgs.append(out)
        manifest.append({"page": n, "source": str(src.relative_to(ROOT)) if str(src).startswith(str(ROOT)) else str(src),
                         "source_px": [im.width, im.height], "native_ppi_at_11x17": round(im.width / W_IN),
                         "aspect_error": round(ratio_err, 5), "sha256": sha(src)})
    pdf = a.out / "issue_001_prototype_v0.1_proof.pdf"
    layout = img2pdf.get_layout_fun((img2pdf.in_to_pt(W_IN), img2pdf.in_to_pt(H_IN)))
    pdf.write_bytes(img2pdf.convert([str(j) for j in jpgs], layout_fun=layout))
    (a.out / "proof_manifest.json").write_text(json.dumps({"proof": "Issue 001 Prototype v0.1", "grade": "proof-grade review only; not print approved",
                                                           "pages": manifest}, indent=1) + "\n")
    print(f"wrote {pdf} ({pdf.stat().st_size/1e6:.1f} MB, {len(jpgs)} pages)")
    return 0


if __name__ == "__main__":
    sys.exit(main())
