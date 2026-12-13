"""AD-P09-01 patch kit: templates match the original, assembly composites only through the official masks,
bad patches are rejected, and the acceptance numbers hold. Synthetic patches only; nothing is painted."""
import json, shutil, sys
from pathlib import Path

import numpy as np
import pytest
from PIL import Image

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "tools"))
import ad_p09_01_correction as C
import ad_p09_01_patch_kit as K

KM = json.loads((K.KIT / "kit_manifest.json").read_text())
IDS = ["R1", "R2", "R3", "R4"]


def template(rid):
    return C.ROOT / KM["regions"][rid]["template"]


def self_patches(d):
    d.mkdir(parents=True, exist_ok=True)
    for rid in IDS:
        shutil.copy(template(rid), d / f"{rid}_patch.png")
    return d


def test_acceptance_numbers_and_committed_templates():
    assert KM["authorized_pixels"] == 98372 and KM["protected_pixels"] == 1474492
    assert KM["authorized_pixels"] + KM["protected_pixels"] == 1536 * 1024
    _, man, orig, regions, _ = K.load_inputs()
    for g in regions:
        e = KM["regions"][g["id"]]
        assert KM["official_masks"][g["id"]] == man["regions"][g["id"]]["mask_sha256"]
        for k in ("template", "mask_crop", "guide", "enlarged"):
            assert K.sha(C.ROOT / e[k]) == e[f"{k}_sha256"], (g["id"], k)
        x0, y0, x1, y1 = g["bbox"]
        assert (np.array(Image.open(C.ROOT / e["template"])) == orig[y0:y1, x0:x1]).all()
        assert ((np.array(Image.open(C.ROOT / e["mask_crop"])) > 0) == g["crop_mask"]).all()


def test_self_test_templates_as_patches_change_nothing(tmp_path):
    rep = K.assemble(self_patches(tmp_path / "p"), tmp_path / "out")
    assert rep["acceptance"] == "PASS" and rep["validator_verdict"] == "PASS"
    assert rep["changed_protected_pixels"] == 0 and not rep["all_four_regions_changed"]
    cand = np.array(Image.open(tmp_path / "out" / "source_raster.png"))
    orig = np.array(Image.open(C.ROOT / C.load_spec()["original"]["path"]))
    assert cand.shape == (1024, 1536, 3) and (cand == orig).all()
    assert (tmp_path / "out" / "SHA256SUMS.txt").exists() and len(list((tmp_path / "out" / "evidence").glob("*.png"))) == 4


def test_full_crop_fill_touches_only_masked_pixels_and_is_deterministic(tmp_path):
    p = tmp_path / "p"; p.mkdir()
    for rid in IDS:
        w, h = KM["regions"][rid]["size_px"]
        Image.new("RGB", (w, h), (31, 77, 54)).save(p / f"{rid}_patch.png")
    rep = K.assemble(p, tmp_path / "a")
    assert rep["acceptance"] == "PASS" and rep["changed_protected_pixels"] == 0 and rep["all_four_regions_changed"]
    for rid in IDS:
        r = rep["regions"][rid]
        assert r["changed_protected_pixels_in_crop"] == 0 and 0 < r["changed_pixels"] <= r["mask_pixels"]
    rep2 = K.assemble(p, tmp_path / "b")
    assert rep2["candidate_sha256"] == rep["candidate_sha256"]


def test_missing_patch_rejected(tmp_path):
    p = self_patches(tmp_path / "p"); (p / "R3_patch.png").unlink()
    with pytest.raises(K.PatchRejected, match="R3: missing"):
        K.assemble(p, tmp_path / "out")
    assert not (tmp_path / "out" / "source_raster.png").exists()


def test_wrong_size_rejected(tmp_path):
    p = self_patches(tmp_path / "p"); Image.new("RGB", (100, 100)).save(p / "R1_patch.png")
    with pytest.raises(K.PatchRejected, match="R1: .* must be 214x68"):
        K.assemble(p, tmp_path / "out")


def test_invalid_formats_rejected(tmp_path):
    p = self_patches(tmp_path / "p")
    Image.open(template("R2")).save(p / "R2_patch.png", format="JPEG")
    with pytest.raises(K.PatchRejected, match="not PNG"):
        K.assemble(p, tmp_path / "o1")
    self_patches(p); Image.open(template("R2")).convert("L").save(p / "R2_patch.png")
    with pytest.raises(K.PatchRejected, match="mode L"):
        K.assemble(p, tmp_path / "o2")
    self_patches(p); (p / "R4_patch.png").write_bytes(b"not an image")
    with pytest.raises(K.PatchRejected, match="not a readable image"):
        K.assemble(p, tmp_path / "o3")
    self_patches(p)
    im = Image.open(template("R1")).convert("RGBA"); im.putalpha(0); im.save(p / "R1_patch.png")
    with pytest.raises(K.PatchRejected, match="transparent"):
        K.assemble(p, tmp_path / "o4")


def test_cli_exit_codes(tmp_path):
    p = self_patches(tmp_path / "p")
    assert K.main(["assemble", "--patches", str(p), "--out", str(tmp_path / "ok")]) == 0
    (p / "R2_patch.png").unlink()
    assert K.main(["assemble", "--patches", str(p), "--out", str(tmp_path / "bad")]) == 2
