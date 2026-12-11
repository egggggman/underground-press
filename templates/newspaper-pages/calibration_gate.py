"""UP-012A calibration gate: Golden Image vs three Page 2 treatments at identical scale.
Writes comparison images + measurements to issues/issue_001/production/calibration/up-012/.
Treatments: A current (untreated render), B restrained, B2 revised B (UP-013 candidate), C stronger. Nothing here is applied to any other page."""
import json, sys
from pathlib import Path
import numpy as np
from PIL import Image, ImageDraw, ImageFont
HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[1]
sys.path.insert(0, str(HERE))
import press_treatment as PT
import analyze_golden as AG

OUT = ROOT / "issues/issue_001/production/calibration/up-012"
GEN = OUT / "_generated"
GOLD = ROOT / "design-system/references/the-underground-press-golden-image.png"
P2 = ROOT / "issues/issue_001/production/pages-2-3/issue_001_page_2_city_beat.png"
P2H = ROOT / "issues/issue_001/production/pages-2-3/issue_001_page_2_city_beat.html"
ZONES = [(10, 270, 50, 3000), (2062, 270, 2102, 3000)]
W = 1009   # identical analysis/display width for every page


def build():
    GEN.mkdir(parents=True, exist_ok=True)
    src = Image.open(P2).convert("RGB")
    rects = PT.art_rects(P2H)
    paths = {"A_current": P2}
    for name, prof in (("B_restrained", "restrained"), ("B2_revised", "restrained_b2"), ("C_stronger", "stronger")):
        t = PT.treat(src, prof, 1991, rects, paper_zones=ZONES)
        p = GEN / f"page2_{name}.png"; t.save(p); paths[name] = p
    return paths


def strip_stats(im, x0, x1, y0=270, y1=1450):
    """Margin-strip paper measurement (ink-free by layout): mean RGB, grain (HP sigma 3 std), low-freq mottle, vignette-free."""
    from scipy import ndimage as ndi
    a = np.asarray(im).astype(float); L = 0.299 * a[..., 0] + 0.587 * a[..., 1] + 0.114 * a[..., 2]
    hp = (L - ndi.gaussian_filter(L, 3))[y0:y1, x0:x1]
    lf = ndi.gaussian_filter(L, 12)[y0:y1, x0:x1]
    return {"rgb": a[y0:y1, x0:x1].reshape(-1, 3).mean(0).round(1).tolist(), "grain_hp_std": round(float(hp.std()), 2), "mottle_lf_std": round(float(lf.std()), 2)}


def clean_patch(im, w=150, h=70):
    """Largest-uniformity ink-free window (min lum > 150 everywhere) with the lowest grain, searched on a 10px grid."""
    from scipy import ndimage as ndi
    a = np.asarray(im).astype(float); L = 0.299 * a[..., 0] + 0.587 * a[..., 1] + 0.114 * a[..., 2]
    mn = ndi.minimum_filter(L, size=(h, w)); best = None
    ys, xs = np.where(mn[h // 2::10, w // 2::10] > 150)
    for yy, xx in zip(ys, xs):
        y, x = yy * 10, xx * 10
        if best is None or yy * 10 + 0 < best[1]:  # first (topmost) clean window
            best = (int(x), int(y))
    return best


def at_width(p):
    im = Image.open(p).convert("RGB"); return im.resize((W, round(im.height * W / im.width)), Image.LANCZOS)


def main():
    paths = build()
    pages = {"GOLDEN (Page One)": GOLD, **{k: v for k, v in paths.items()}}
    ims = {k: at_width(v) for k, v in pages.items()}
    meas = {}
    for k, v in pages.items():
        o, _, _ = AG.stats(str(v), k); meas[k] = o
    margins = {"GOLDEN (Page One)": (1, 11)}
    strips = {k: strip_stats(ims[k], *margins.get(k, (3, 17))) for k in ims}
    for k in meas: meas[k]["margin_strip"] = strips[k]
    (OUT / "measurements.json").write_text(json.dumps(meas, indent=1))
    # full-page identical scale: 4 panels, same width, top aligned
    H = max(i.height for i in ims.values())
    sheet = Image.new("RGB", (len(ims) * W + (len(ims) + 1) * 24, H + 90), (30, 30, 30)); d = ImageDraw.Draw(sheet)
    for n, (k, im) in enumerate(ims.items()):
        x = 24 + n * (W + 24); sheet.paste(im, (x, 60)); d.text((x, 20), f"{k}  ({W}px wide, identical scale)", fill=(240, 240, 240))
    sheet.save(OUT / "full_page_comparison.jpg", quality=90)
    # detail crops, 3x nearest-preserving upscale of the 1009-wide renders
    def crop_row(name, boxes, scale=3):
        cw = max(b[2] - b[0] for b in boxes.values()); ch = max(b[3] - b[1] for b in boxes.values())
        row = Image.new("RGB", (len(ims) * (cw * scale) + (len(ims) + 1) * 16, ch * scale + 60), (30, 30, 30)); dd = ImageDraw.Draw(row)
        for n, (k, im) in enumerate(ims.items()):
            b = boxes[k]; dx = max(0, b[2] - im.width); b = (b[0] - dx, b[1], b[2] - dx, b[3]); c = im.crop(b).resize(((b[2] - b[0]) * scale, (b[3] - b[1]) * scale), Image.LANCZOS)
            x = 16 + n * (cw * scale + 16); row.paste(c, (x, 50)); dd.text((x, 18), f"{name}: {k}", fill=(240, 240, 240))
        row.save(OUT / f"detail_{name}.jpg", quality=92)
    g = "GOLDEN (Page One)"; kk = list(ims)[1:]
    pw, ph = 150, 70
    pp = {k: clean_patch(im, pw, ph) for k, im in ims.items()}
    meas["clean_patch_xy"] = pp
    crop_row("paper", {k: (pp[k][0], pp[k][1], pp[k][0] + pw, pp[k][1] + ph) for k in ims}, scale=4)
    crop_row("typography_body", {g: (20, 690, 170, 790), **{k: (20, 835, 170, 935) for k in kk}})
    crop_row("typography_headline", {g: (20, 430, 320, 560), **{k: (20, 170, 320, 300) for k in kk}})
    crop_row("illustration", {g: (200, 650, 500, 850), **{k: (30, 380, 330, 580) for k in kk}})
    (OUT / "measurements.json").write_text(json.dumps(meas, indent=1))
    print(json.dumps({k: {m: v[m] for m in ("paper_rgb_mean", "grain_hp_std", "tonal_mottle_std", "edge_vs_center_lum", "darkest2pct_rgb", "strong_edge_grad_p99", "ink_dropout_frac_in_dark", "paper_saturation", "margin_strip")} for k, v in meas.items() if k != "clean_patch_xy"}, indent=1))


if __name__ == "__main__":
    main()
