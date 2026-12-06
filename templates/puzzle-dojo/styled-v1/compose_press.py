#!/usr/bin/env python3
"""Press-treat the styled Puzzle Dojo pages and write the actual-size 11x17 proof.

  python3 templates/puzzle-dojo/styled-v1/compose_press.py [--profile stronger|restrained]

BG layer  -> templates/newspaper-pages/press_treatment.treat()   (full Page One treatment; approved ads protected)
INK layer -> ink_light()  soft edge + slight density mottle only; no dropout, warp, pinholes or misregistration
final     -> BG x INK (multiply). Output PNG (2112 x 3264 = 11 x 17 in @ 192 dpi) and a raster PDF at exactly 792 x 1224 pt.
"""
import argparse, json, sys
from pathlib import Path
import numpy as np
from PIL import Image
from scipy import ndimage as ndi

HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[2]
sys.path.insert(0, str(ROOT / "templates/newspaper-pages"))
import press_treatment as PT
sys.path.insert(0, str(HERE))
import render_layers as RL

OUT = ROOT / "issues/issue_001/production/puzzle-dojo/styled-v1"
GEN = OUT / "_generated"
S = 2112 / 792  # px per pt
NAMES = {8: "issue_001_page_8_puzzle_dojo_styled", 9: "issue_001_page_9_puzzle_dojo_styled"}
PROTECT9 = [("ad-slot.svg", 22, 102, 476, 280), ("mini-slot.svg", 510, 676, 260, 248)]  # approved ad art: kept pixel-faithful


def ink_light(img: Image.Image, seed: int) -> np.ndarray:
    rng = np.random.default_rng(seed)
    a = np.asarray(img.convert("RGB")).astype(np.float32) / 255
    ink = 1 - a
    ink = np.stack([ndi.gaussian_filter(ink[..., c], 0.45) for c in range(3)], -1)
    H, W = ink.shape[:2]
    low = ndi.gaussian_filter(rng.normal(size=(H, W)), 7); low /= low.std()
    hi = ndi.gaussian_filter(rng.normal(size=(H, W)), 0.8); hi /= hi.std()
    ink = np.clip(ink * (1 + 0.045 * low + 0.035 * hi)[..., None] * 1.07, 0, 1)
    return 1 - ink


def build(page: int, profile: str):
    GEN.mkdir(exist_ok=True)
    html = OUT / f"{NAMES[page]}.html"
    pref = GEN / f"p{page}"
    facts = RL.render(html, pref)
    bg = Image.open(f"{pref}.bg.png").convert("RGB")
    rects = [{"kind": "protect", "box": [int(x * S), int(y * S), int((x + w) * S), int((y + h) * S)]} for _, x, y, w, h in PROTECT9] if page == 9 else []
    zones = [(10, 270, 50, 3000), (2062, 270, 2102, 3000)]  # bare-paper side margins
    treated = PT.treat(bg, profile, seed=1990 + page, rects=rects, paper_zones=zones)
    A = np.asarray(treated.convert("RGB")).astype(np.float32) / 255
    if page == 8:
        B = ink_light(Image.open(f"{pref}.ink.png"), 77 + page)
        final = A * B
    else:
        final = A
    fin = Image.fromarray((np.clip(final, 0, 1) * 255 + .5).astype(np.uint8))
    tag = "" if profile == "stronger" else f".{profile}"
    fin.save(GEN / f"{NAMES[page]}{tag}.png")
    treated.save(GEN / f"{NAMES[page]}.bgtreated{tag}.png")
    fin.save(GEN / f"{NAMES[page]}{tag}.pdf", "PDF", resolution=192.0)
    fin.resize((1056, 1632), Image.LANCZOS).convert("RGB").save(OUT / f"{NAMES[page]}{tag}.preview.jpg", quality=88)
    return facts


if __name__ == "__main__":
    ap = argparse.ArgumentParser()
    ap.add_argument("--profile", default="stronger")
    ap.add_argument("--pages", default="8,9")
    a = ap.parse_args()
    for pg in map(int, a.pages.split(",")):
        build(pg, a.profile)
        print("page", pg, a.profile, "done")
