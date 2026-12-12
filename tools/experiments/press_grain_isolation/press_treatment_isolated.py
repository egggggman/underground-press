# RPR-002 EXPERIMENT (isolated, NOT wired into any build, NOT a production treatment).
# Identical to templates/newspaper-pages/press_treatment.py except the paper-flatten sample draws from its own RNG stream
# (seed + 7919) instead of the shared one, so grain no longer re-rolls everywhere when an edit changes the paper-mask size.
# B2 (restrained_b2) and all comparison samples are untouched; promoting this needs visual approval.
#!/usr/bin/env python3
"""Underground Press reusable press treatment (UP-007).

A deterministic RASTER post-process applied to a clean page render. It never touches the HTML/SVG
source, so editable artwork and live type stay intact; it is re-run whenever a page is rebuilt.

Layers (kept separate on purpose; the Golden Image shows them as different phenomena):
  PAPER   tone grade toward the Page One kraft stock, flatten the CSS vignette, re-add low-frequency
          mottle, fibre grain + tan flecks.
  INK     deeper black point, soft ink edge, tiny edge roughness, paper-coloured pinholes that appear
          only INSIDE heavy solids (display type, colour bars), density mottle on colour bars,
          optional chroma-plane misregistration (colour only, black type stays registered).
  ART     photos/plates get paper grain only (no pinholes); approved ads are RESTORED to the original
          pixels so approved artwork is never altered.
  EDGE    optional faint handled-edge soil.

Page One is never an input. Same input + same profile + same seed -> byte-identical output.

    press_treatment.py IN.png OUT.png --profile restrained|stronger|restrained_b2 [--html page.html] [--seed N]
"""
import argparse
import json
import sys
from pathlib import Path

import numpy as np
from PIL import Image
from scipy import ndimage as ndi

# Golden Image targets, measured by analyze_golden.py on the locked benchmark (1009 px wide).
GOLDEN = {"paper_rgb": (207.7, 184.0, 149.6), "grain_hp_std": 5.13, "mottle_std": 2.21,
          "black_lum": 1.5}

PROFILES = {
    "restrained": dict(tone=0.65, flatten=True, mottle=1.6, grain=0.033, flecks=0.35, black=6,
                       dropout=0.012, density=0.05, blur=0.35, warp=0.22, reg=0, edge=0.02),
    "stronger":   dict(tone=1.00, flatten=True, mottle=2.2, grain=0.053, flecks=0.80, black=10,
                       dropout=0.028, density=0.09, blur=0.45, warp=0.35, reg=2, edge=0.04),
    # UP-013: Revised B = restrained + paper tone trim toward Golden (R,G down, B up: measured B overshoots R,G and lacks blue) + display-black pinholes cut to 25%.
    # Candidate for editorial review only; not selected, not propagated.
    "restrained_b2": dict(tone=0.65, flatten=True, mottle=1.6, grain=0.033, flecks=0.35, black=6,
                          dropout=0.012, density=0.05, blur=0.35, warp=0.22, reg=0, edge=0.02,
                          lift=(0.985, 0.980, 1.011), dropout_black=0.25),
}


def _lum(a):
    return 0.299 * a[..., 0] + 0.587 * a[..., 1] + 0.114 * a[..., 2]


def _unit(x):
    return (x - x.mean()) / (x.std() + 1e-9)


def art_rects(html: Path, scale: float = 2.0):
    """Bounding boxes (px) of <img> elements: ('protect' for approved ads, else 'plate')."""
    from playwright.sync_api import sync_playwright
    with sync_playwright() as p:
        b = p.chromium.launch()
        pg = b.new_page(viewport={"width": 1056, "height": 1632}, device_scale_factor=2)
        pg.goto(Path(html).resolve().as_uri())
        pg.wait_for_timeout(700)
        raw = pg.evaluate("""() => [...document.querySelectorAll('img')].map(e => {
            const r = e.getBoundingClientRect();
            return {src: e.getAttribute('src') || '', x: r.x, y: r.y, w: r.width, h: r.height}})""")
        b.close()
    out = []
    for r in raw:
        kind = "protect" if ("/ads/" in r["src"] or "approved" in r["src"]) else "plate"
        out.append({"kind": kind, "src": r["src"], "box": [int(r["x"] * scale), int(r["y"] * scale),
                    int((r["x"] + r["w"]) * scale), int((r["y"] + r["h"]) * scale)]})
    return out


def treat(src: Image.Image, profile: str, seed: int = 1991, rects=None, paper_zones=None) -> Image.Image:
    """paper_zones: optional [(x0,y0,x1,y1) px] bare-paper strips used ONLY to estimate paper tone (pages whose panels are
    lighter than the sheet would otherwise be graded to the panel colour)."""
    P = PROFILES[profile]
    rng = np.random.default_rng(seed)
    orig = np.asarray(src.convert("RGB")).astype(np.float32)
    a = orig.copy()
    H, W, _ = a.shape
    L = _lum(a)
    plate = np.zeros((H, W), bool)
    protect = np.zeros((H, W), bool)
    for r in rects or []:
        x0, y0, x1, y1 = r["box"]
        (protect if r["kind"] == "protect" else plate)[max(y0, 0):y1, max(x0, 0):x1] = True

    # ---- PAPER: find bare paper, flatten vignette, grade toward Golden tone -----------------
    g = np.hypot(ndi.sobel(ndi.gaussian_filter(L, 2.0), 0), ndi.sobel(ndi.gaussian_filter(L, 2.0), 1))
    m0 = (L > np.percentile(L, 45)) & (g < np.percentile(g, 40)) & ~plate & ~protect
    m0 = ndi.binary_erosion(m0, iterations=4)
    med = np.median(a[m0], axis=0)
    m = m0 & (np.linalg.norm(a - med, axis=-1) < 14)
    if P["flatten"]:
        # the page carries a CSS vignette; fit a smooth cubic surface to bare-paper luminance and divide it out
        ys, xs = np.nonzero(m)
        sel = np.random.default_rng(seed + 7919).choice(len(ys), size=min(len(ys), 150000), replace=False)   # RPR-002 EXPERIMENT: private stream so later grain does not depend on the paper-mask size
        ys, xs = ys[sel], xs[sel]
        u, v = xs / W * 2 - 1, ys / H * 2 - 1
        terms = lambda u, v: np.stack([u ** i * v ** j for i in range(4) for j in range(4 - i)], -1)
        coef, *_ = np.linalg.lstsq(terms(u, v), L[ys, xs], rcond=None)
        gu, gv = np.meshgrid(np.linspace(-1, 1, W // 8), np.linspace(-1, 1, H // 8))
        surf = (terms(gu.ravel(), gv.ravel()) @ coef).reshape(gu.shape).astype(np.float32)
        surf = ndi.zoom(surf, (H / surf.shape[0], W / surf.shape[1]), order=1)[:H, :W]
        a = a * np.clip(np.median(L[m]) / surf, 0.85, 1.25)[..., None]
    target = np.array(GOLDEN["paper_rgb"], np.float32)
    if paper_zones:
        zm = np.zeros((H, W), bool)
        for x0, y0, x1, y1 in paper_zones:
            zm[y0:y1, x0:x1] = True
        cur = np.median(a[zm], axis=0)
    else:
        cur = np.median(a[m], axis=0)
    tone = (1 - P["tone"]) + P["tone"] * (target / cur)
    a = a * tone
    if P.get("lift"):
        a = np.clip(a * np.array(P["lift"], np.float32), 0, 255)
    mott = ndi.gaussian_filter(rng.standard_normal((H, W)).astype(np.float32), 55)
    a = a * (1 + P["mottle"] / 190.0 * _unit(mott))[..., None]

    # ---- INK ---------------------------------------------------------------------------------
    bp = P["black"]
    a = np.clip((a - bp) / (255.0 - bp) * 255.0, 0, 255)
    L1 = _lum(a)
    mx, mn = a.max(-1), a.min(-1)
    sat = (mx - mn) / np.maximum(mx, 1)
    ink = ((L1 < 110) | ((sat > 0.45) & (L1 < 150))) & ~plate & ~protect
    inkf = ink.astype(np.float32)
    dt = ndi.distance_transform_edt(ink)
    paper_ref = (target * 0.97)[None, None, :]
    # density mottle on every ink pixel (strongest on colour bars)
    dn = _unit(ndi.gaussian_filter(rng.standard_normal((H, W)).astype(np.float32), 2.2))
    a = a + (paper_ref - a) * (np.clip(P["density"] * np.clip(sat * 1.6, 0, 1) * (dn + 0.6), 0, 0.45) * inkf)[..., None]
    # pinholes: only deep inside heavy solids (display type, colour bars), never in thin body strokes
    interior = dt >= 2.6
    if P["dropout"] > 0 and interior.any():
        n = _unit(ndi.gaussian_filter(rng.standard_normal((H, W)).astype(np.float32), 0.75))
        big = _unit(ndi.gaussian_filter(rng.standard_normal((H, W)).astype(np.float32), 2.4))
        wear = _unit(ndi.gaussian_filter(rng.standard_normal((H, W)).astype(np.float32), 45))
        field = 1.0 * n + 0.25 * big + 0.50 * wear
        thr = np.quantile(field[interior], 1 - P["dropout"])
        alpha = np.clip((field - thr) / 0.7, 0, 1) * 0.88 * interior
        if P.get("dropout_black") is not None:   # heavy black display type keeps its solidity (Page One reference)
            near_black = (L1 < 70) & (sat < 0.35)
            alpha = alpha * np.where(near_black, P["dropout_black"], 1.0)
        a = a + (paper_ref * (1 + 0.04 * n[..., None]) - a) * alpha[..., None]
    # soft ink edge + small edge roughness
    if P["blur"] > 0:
        a = ndi.gaussian_filter(a, (P["blur"], P["blur"], 0))
    if P["warp"] > 0:
        dx = ndi.gaussian_filter(rng.standard_normal((H, W)).astype(np.float32), 1.3)
        dy = ndi.gaussian_filter(rng.standard_normal((H, W)).astype(np.float32), 1.3)
        dx, dy = _unit(dx) * P["warp"], _unit(dy) * P["warp"]
        yy, xx = np.mgrid[0:H, 0:W].astype(np.float32)
        a = np.stack([ndi.map_coordinates(a[..., c], [yy + dy, xx + dx], order=1, mode="nearest")
                      for c in range(3)], -1)
    # colour-plane misregistration: shift chroma only so black type stays sharp
    if P["reg"]:
        y = _lum(a)[..., None]
        ch = a - y
        ch = np.roll(ch, (P["reg"], P["reg"]), axis=(0, 1))
        a = y + ch

    # ---- PAPER grain over everything (lighter over ink and plates) -----------------------------
    fine = _unit(ndi.gaussian_filter(rng.standard_normal((H, W)).astype(np.float32), 0.8))
    med_ = _unit(ndi.gaussian_filter(rng.standard_normal((H, W)).astype(np.float32), 1.9))
    f1 = _unit(ndi.gaussian_filter(rng.standard_normal((H, W)).astype(np.float32), (0.7, 4.0)))
    f2 = _unit(ndi.gaussian_filter(rng.standard_normal((H, W)).astype(np.float32), (4.0, 0.7)))
    big_ = _unit(ndi.gaussian_filter(rng.standard_normal((H, W)).astype(np.float32), 3.6))
    grain = 0.22 * fine + 0.55 * med_ + 0.55 * big_ + 0.30 * (f1 + f2)
    w = 1.0 - 0.72 * ndi.gaussian_filter(inkf, 0.8) - 0.35 * plate
    tint = np.array([1.0, 1.08, 1.30], np.float32)
    a = a * (1 + P["grain"] * grain[..., None] * w[..., None] * tint)
    # tan flecks / fibre specks (sparse, paper only)
    sp = _unit(ndi.gaussian_filter(rng.standard_normal((H, W)).astype(np.float32), 0.9))
    thr = np.quantile(sp, 1 - 0.0045)
    fleck = np.clip((sp - thr) / 0.8, 0, 1) * w
    a = a * (1 - 0.30 * P["flecks"] * fleck[..., None] * np.array([0.55, 0.85, 1.25], np.float32))

    # ---- EDGE: faint handled-edge soil -------------------------------------------------------
    if P["edge"] > 0:
        yy, xx = np.mgrid[0:H, 0:W].astype(np.float32)
        d = np.minimum.reduce([xx, yy, W - 1 - xx, H - 1 - yy])
        en = 0.6 + 0.4 * _unit(ndi.gaussian_filter(rng.standard_normal((H, W)).astype(np.float32), 6))
        soil = np.exp(-d / 22.0) * en * P["edge"]
        a = a * (1 - soil[..., None] * np.array([0.7, 1.0, 1.5], np.float32))

    # ---- ART: approved ads are restored to their original pixels -------------------------------
    a = np.where(protect[..., None], orig, a)  # (scipy: iterations=0 would flood the whole image)
    return Image.fromarray(np.clip(a + 0.5, 0, 255).astype(np.uint8), "RGB")


def main(argv=None) -> int:
    ap = argparse.ArgumentParser()
    ap.add_argument("src")
    ap.add_argument("dst")
    ap.add_argument("--profile", choices=sorted(PROFILES), required=True)
    ap.add_argument("--html", help="page HTML master, to find <img> plates and approved ads")
    ap.add_argument("--seed", type=int, default=1991)
    o = ap.parse_args(argv)
    rects = art_rects(Path(o.html)) if o.html else []
    treat(Image.open(o.src), o.profile, o.seed, rects).save(o.dst, optimize=True)
    print(f"{o.dst}: profile={o.profile} seed={o.seed} plates/protected={len(rects)}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
