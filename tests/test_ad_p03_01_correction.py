"""AD-P03-01 v003 correction package: the mask is reproducible, stays off protected elements, a source-scale
edit inside the source mask lands inside R1 after the Lanczos resize, and the diff passes only when nothing
outside R1 changes. Synthetic candidates go to a temp dir; no repository art is touched or generated."""
import json, sys
from pathlib import Path

import numpy as np
from PIL import Image

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "tools"))
import ad_p03_01_correction as C

SPEC = C.load_spec()
R1 = C.masks(SPEC)["R1"]


def test_original_and_source_checksums():
    assert C.sha(C.ROOT / SPEC["original"]["path"]) == SPEC["original"]["sha256"]
    assert C.sha(C.ROOT / SPEC["original"]["source"]["path"]) == SPEC["original"]["source"]["sha256"]


def test_committed_masks_match_spec():
    man = json.loads((C.PKG / "manifest.json").read_text())
    f = C.ROOT / man["regions"]["R1"]["mask"]
    assert C.sha(f) == man["regions"]["R1"]["mask_sha256"]
    assert ((np.array(Image.open(f)) > 0) == R1).all()
    fs = C.ROOT / man["source_scale"]["mask"]
    assert C.sha(fs) == man["source_scale"]["mask_sha256"]
    assert ((np.array(Image.open(fs)) > 0) == C.source_mask(SPEC)).all()


def test_mask_stays_in_central_panel_and_off_protected_elements():
    x0, y0, x1, y1 = C.bbox(R1)
    assert x0 >= 700 and x1 <= 1333 and y0 >= 210 and y1 <= 975      # central panel, above the caption line
    a = np.array(C.load_original(SPEC).convert("RGB")).astype(int)
    red = (a[..., 0] > 180) & (a[..., 1] < 80) & (a[..., 2] < 80) & (a[..., 0] - a[..., 1] > 130)
    assert not (red & R1).any()                                        # red line and rings
    for x, y in [(1050, 150), (750, 190), (1072, 572), (1095, 700), (1250, 420), (900, 830), (300, 500), (1650, 500)]:
        assert not R1[y, x], (x, y)                                    # lamp, pipe, rail cap, post, rail, stairs, side panels
    for x, y in [(795, 380), (890, 330), (990, 280), (1070, 340), (1195, 330)]:
        assert R1[y, x], (x, y)                                        # the five heads are inside


def test_source_scale_edit_stays_inside_r1(tmp_path):
    src = np.array(Image.open(C.ROOT / SPEC["original"]["source"]["path"]))
    sm = C.source_mask(SPEC); s = src.copy(); s[sm] = 255 - s[sm]
    art = Image.fromarray(s).resize(tuple(SPEC["original"]["size_px"]), Image.LANCZOS)
    p = tmp_path / "cand.png"; art.save(p)
    rep = C.verify(p)
    assert rep["verdict"] == "PASS" and rep["regions"]["R1"]["corrected"]


def test_inside_edit_passes_outside_edit_fails(tmp_path):
    o = np.array(C.load_original(SPEC))
    c = o.copy(); c[R1] = 0
    p = tmp_path / "in.png"; Image.fromarray(c).save(p)
    assert C.verify(p)["verdict"] == "PASS"
    c[100, 100] = c[100, 100] ^ 1
    q = tmp_path / "out.png"; Image.fromarray(c).save(q)
    rep = C.verify(q)
    assert rep["verdict"] == "FAIL" and rep["outside_changed_pixels"] == 1


def test_wrong_size_fails(tmp_path):
    p = tmp_path / "small.png"; Image.new("RGB", (100, 100)).save(p)
    assert C.verify(p)["verdict"] == "FAIL"
