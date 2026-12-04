#!/usr/bin/env python3
"""Build Issue 001 Pages 5, 6, 7 and 10 (plus the preserved ALT composition of Page 4) (HTML master, PNG at 2x, 11x17 PDF, fit report, content-id sidecar).

    python build_pages_5_10.py [page ...]       # default: all
"""
import json
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import press_pages_5_10 as Q

OUT = Q.PROD / "pages-5-10"
GEN = OUT / "_generated"  # full-size PNG/PDF: reproducible output, git-ignored (D-001, D-003)
NAMES = {"4alt": "issue_001_page_4_ALT_editorial_opinion", "5": "issue_001_page_5_arts_music_entertainment",
         "6": "issue_001_page_6_business_neighborhood_life", "7": "issue_001_page_7_community_classifieds",
         "10": "issue_001_page_10_back_page"}


def render(html_path, png, pdf):
    from playwright.sync_api import sync_playwright
    with sync_playwright() as p:
        b = p.chromium.launch()
        pg = b.new_page(viewport={"width": 1056, "height": 1632}, device_scale_factor=2)
        pg.goto(html_path.as_uri())
        pg.wait_for_selector("body[data-ready='1']", timeout=15000)
        pg.wait_for_timeout(400)
        rep = pg.evaluate("window.__report"); cov = pg.evaluate("window.__cov")
        pg.screenshot(path=str(png), clip={"x": 0, "y": 0, "width": 1056, "height": 1632})
        pg.pdf(path=str(pdf), width="11in", height="17in", print_background=True, page_ranges="1")
        b.close()
    return rep, cov


def main(argv):
    OUT.mkdir(parents=True, exist_ok=True)
    GEN.mkdir(parents=True, exist_ok=True)
    pages = argv or list(Q.PAGES)
    bad = 0
    for k in pages:
        html, ids = Q.PAGES[k]()
        name = NAMES[k]
        h = OUT / f"{name}.html"
        h.write_text(html, encoding="utf-8")
        rep, cov = render(h, GEN / f"{name}.png", GEN / f"{name}.pdf")
        from PIL import Image
        Image.open(GEN / f"{name}.png").convert("RGB").resize((1056, 1632), Image.LANCZOS).save(OUT / f"{name}.preview.jpg", quality=88)
        (OUT / f"{name}.fit.json").write_text(json.dumps({"page": k, "content_ids": ids, "metrics": cov, "fit": rep}, indent=1) + "\n")
        over = [r for r in rep if r["over"]]
        print(f"page {k}: {len(rep)} fitted zones, overflowing: {len(over)}, metrics {cov}")
        for r in rep:
            flag = "OVER" if r["over"] else ("thin" if r["fill"] < 0.72 else "")
            print(f"   {r['t'][:34]:34} {r['size']:5.1f}pt fill={r['fill']} {flag}")
        bad += len(over)
    return 1 if bad else 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
