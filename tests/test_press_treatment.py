"""Regression tests for templates/newspaper-pages/press_treatment.py (UP-012A).
Guards the UP-011 bug where a mis-set binary_dilation(iterations=0) turned the protect mask into the whole image,
so approved art was 'protected' but so was everything else (treat() became a silent no-op)."""
import os, sys
import numpy as np
from PIL import Image

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
# PRESS_TREATMENT_DIR lets tools/repro_dilation_failure.py run these same tests against the historical (buggy) module.
sys.path.insert(0, os.environ.get("PRESS_TREATMENT_DIR") or os.path.join(ROOT, "templates", "newspaper-pages"))
import press_treatment as PT

W, H = 520, 700
BOX = (200, 300, 360, 460)     # x0, y0, x1, y1 (protected region)


def page():
    rng = np.random.default_rng(7)
    a = np.zeros((H, W, 3), np.float32) + np.array([226, 205, 150], np.float32)       # yellow paper with a little real-world texture
    from scipy import ndimage as ndi
    low = ndi.gaussian_filter(rng.normal(size=(H, W)), 25); a += (low / low.std() * 3.0)[..., None].astype(np.float32)   # smooth tonal drift, like a real sheet
    a[40:90, 40:480] = (20, 20, 18)                                                    # a heavy ink bar
    a[BOX[1]:BOX[3], BOX[0]:BOX[2]] = rng.integers(60, 200, (BOX[3] - BOX[1], BOX[2] - BOX[0], 3))  # 'approved art'
    return Image.fromarray(a.astype(np.uint8))


def rects(kind="protect"):
    return [{"kind": kind, "src": "x", "box": list(BOX)}]


def arr(im):
    return np.asarray(im.convert("RGB")).astype(int)


def test_output_is_a_sane_page_not_nan_or_black():
    """Guards the silent failure where a degenerate paper mask produced NaN -> all-zero output (which also 'differs from the source')."""
    src = page(); out = arr(PT.treat(src, "stronger", 1, rects()))
    paper = out[120:280, 20:480]
    assert 150 < paper.mean() < 240 and paper.std() > 1


def test_protected_pixels_are_byte_identical():
    src = page(); out = PT.treat(src, "stronger", 1, rects())
    assert (arr(out)[BOX[1]:BOX[3], BOX[0]:BOX[2]] == arr(src)[BOX[1]:BOX[3], BOX[0]:BOX[2]]).all()


def test_treatment_is_not_a_noop_outside_the_protected_region():
    src = page(); out = PT.treat(src, "stronger", 1, rects())
    d = (arr(out) != arr(src)).any(-1)
    mask = np.ones_like(d); mask[BOX[1]:BOX[3], BOX[0]:BOX[2]] = False
    assert d[mask].mean() > 0.9, "treat() left the page untouched: protect mask must not flood the image"


def test_protect_mask_is_not_dilated():
    """A ring 1-6 px outside the protected box must still be treated (iterations=0 bug froze large areas)."""
    src = page(); out = PT.treat(src, "stronger", 1, rects())
    d = (arr(out) != arr(src)).any(-1)
    ring = np.zeros_like(d); ring[BOX[1] - 6:BOX[3] + 6, BOX[0] - 6:BOX[2] + 6] = True; ring[BOX[1] - 1:BOX[3] + 1, BOX[0] - 1:BOX[2] + 1] = False
    assert d[ring].mean() > 0.9


def test_plate_rects_are_treated_not_protected():
    src = page(); out = PT.treat(src, "restrained", 1, rects("plate"))
    d = (arr(out) != arr(src)).any(-1)[BOX[1]:BOX[3], BOX[0]:BOX[2]]
    assert d.mean() > 0.5, "'plate' art must receive grain; only kind=='protect' is restored"


def test_deterministic_and_seed_sensitive():
    src = page()
    a = arr(PT.treat(src, "stronger", 5, rects())); b = arr(PT.treat(src, "stronger", 5, rects())); c = arr(PT.treat(src, "stronger", 6, rects()))
    assert (a == b).all() and (a != c).any()


def test_paper_zones_ignore_panels_in_the_tone_grade():
    """Cream panels in the middle must not skew the grade when margins are named as the paper reference."""
    src = page(); a = np.asarray(src).astype(np.float32).copy()
    rng = np.random.default_rng(3)
    a[120:600, 80:440] = np.array((246, 236, 201), np.float32) + rng.normal(0, 1.0, (480, 360, 1)).astype(np.float32)  # big, lighter cream panel (slightly textured)
    src = Image.fromarray(np.clip(a, 0, 255).astype(np.uint8))
    zones = [(5, 120, 30, 600), (W - 30, 120, W - 5, 600)]
    out = arr(PT.treat(src, "stronger", 1, [], paper_zones=zones))
    margin = out[120:600, 5:30].reshape(-1, 3).mean(0)
    tgt = np.array(PT.GOLDEN["paper_rgb"])
    assert np.abs(margin - tgt).max() < 14, margin


def test_revised_b_keeps_display_black_solid_and_protects_art():
    """UP-013 'restrained_b2': same protection guarantees; fewer pinholes inside heavy black than 'restrained'."""
    src = page()
    a = np.asarray(src).astype(np.float32).copy(); a[40:130, 40:480] = (14, 14, 12)       # big black display-type bar
    src = Image.fromarray(a.astype(np.uint8))
    r = arr(PT.treat(src, "restrained", 3, rects())); b2 = arr(PT.treat(src, "restrained_b2", 3, rects()))
    assert (b2[BOX[1]:BOX[3], BOX[0]:BOX[2]] == arr(src)[BOX[1]:BOX[3], BOX[0]:BOX[2]]).all()
    holes = lambda x: ((x[50:120, 50:470].mean(-1)) > 120).mean()
    assert holes(b2) <= holes(r)
    assert (b2 == arr(PT.treat(src, "restrained_b2", 3, rects()))).all()
