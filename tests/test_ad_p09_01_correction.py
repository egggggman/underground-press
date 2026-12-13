"""AD-P09-01 correction package: masks are reproducible, the four regions are disjoint and avoid protected
elements, and the region-bound diff passes only when nothing outside the authorized regions changes.
Synthetic candidates are written to a temp dir; no repository art is touched or generated."""
import json, sys
from pathlib import Path

import numpy as np
from PIL import Image

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "tools"))
import ad_p09_01_correction as C

SPEC = C.load_spec()


def union():
    u = None
    for m in C.masks(SPEC).values():
        u = m.copy() if u is None else (u | m)
    return u


def test_original_checksum_and_copies():
    assert C.sha(C.ROOT / SPEC["original"]["path"]) == SPEC["original"]["sha256"]
    for p in SPEC["original"]["identical_copies"]:
        if (C.ROOT / p).exists() or (C.ROOT / ".git").exists():  # standalone package omits the duplicate copies
            assert C.sha(C.ROOT / p) == SPEC["original"]["sha256"]


def test_committed_masks_match_regions():
    man = json.loads((C.PKG / "manifest.json").read_text())
    ms = C.masks(SPEC)
    assert [r["id"] for r in SPEC["regions"]] == ["R1", "R2", "R3", "R4"]
    for rid, m in ms.items():
        f = C.ROOT / man["regions"][rid]["mask"]
        assert C.sha(f) == man["regions"][rid]["mask_sha256"]
        assert ((np.array(Image.open(f)) > 0) == m).all()


def test_regions_disjoint_and_protected_points_outside():
    ms = list(C.masks(SPEC).values())
    for i in range(len(ms)):
        for j in range(i + 1, len(ms)):
            assert not (ms[i] & ms[j]).any()
    u = union()
    protected = {
        "KEEP THE GRID lettering": (130, 135), "SEWER WORK clipping": (350, 165), "plaque rivet band": (600, 135),
        "hat brim": (260, 320), "feather": (262, 262), "coffee pot": (80, 400), "Mystery Chamber headline": (660, 590),
        "title block": (1100, 250), "quote": (1100, 600), "desk plate": (560, 860), "mug": (160, 800),
    }
    for name, (x, y) in protected.items():
        assert not u[y, x], name


def _write(tmp_path, arr, name="cand.png"):
    p = tmp_path / name; Image.fromarray(arr.astype("uint8"), "RGB").save(p); return p


def test_original_passes_with_no_region_changed(tmp_path):
    rep = C.verify(C.ROOT / SPEC["original"]["path"], tmp_path / "out")
    assert rep["verdict"] == "PASS" and rep["outside_changed_pixels"] == 0
    assert not rep["all_four_regions_changed"]
    assert (tmp_path / "out" / "diff_report.json").exists() and (tmp_path / "out" / "diff_map.png").exists()


def test_inside_only_edit_passes_and_outside_edit_fails(tmp_path):
    o = np.array(Image.open(C.ROOT / SPEC["original"]["path"])).astype("int16")
    a = o.copy(); a[union()] = (31, 77, 54)
    rep = C.verify(_write(tmp_path, a))
    assert rep["verdict"] == "PASS" and rep["all_four_regions_changed"]
    b = a.copy(); b[600, 700] = (b[600, 700] + 1) % 256
    rep = C.verify(_write(tmp_path, b, "bad.png"))
    assert rep["verdict"] == "FAIL" and rep["outside_changed_pixels"] == 1 and rep["outside_changed_bbox"] == [700, 600, 701, 601]


def test_wrong_size_fails(tmp_path):
    p = tmp_path / "small.png"; Image.new("RGB", (1535, 1024)).save(p)
    assert C.verify(p)["verdict"] == "FAIL"
