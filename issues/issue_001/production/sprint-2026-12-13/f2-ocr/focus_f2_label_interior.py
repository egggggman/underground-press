r"""Focused, read-only F2 check of the proposed label-interior OCR preprocessing (HQ F2 Diagnostic Disposition, 2026-12-16).

Run from the existing dedfb71 clone (C:\up-pr48b) with that clone's Python:

    .venv\Scripts\python.exe -I C:\up-f2-focus\focus_f2_label_interior.py --out C:\up-f2-focus\result

It never renders, rebuilds or writes inside the clone.  It reads the Page 8 raster and facts that step 07 already
wrote, and for all five header tags and all six F2 crops it OCRs two inputs with the clone's tesseract:
  current  - exactly what F2 at dedfb71 feeds tesseract (reproduces the 37/38 failure);
  proposed - the same crop after f2_label_interior() from the bundled validator of the proposed checkpoint.
Scoring is F2's own: normalisation with the unchanged I/1 L/1 G/6 O/0 S/5 folds and SequenceMatcher ratio >= 0.9.
It also records `git status --porcelain` before and after into --out, so no snapshot is written to C:\.
"""
import argparse, difflib, hashlib, importlib.util, json, re, subprocess, sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
PROPOSED = HERE / "validate_puzzle_styled_proposed.py"
PROPOSED_SHA256 = "8a9c1d5edfae73bbcd07e1771bb02040fb074bc57626c47afcf9141cf77066f1"
EXPECT_HEAD = "dedfb71e6954be06c86d35e74d0c954078761c52"
EVIDENCE_PNG_SHA256 = "cf7a942f7d9859a555fa252d13f1522c77089ee3c0db962811a503cf517b79bf"   # raster in the F2 diagnostic evidence


def git(root, *a):
    r = subprocess.run(["git", "-C", str(root), *a], capture_output=True)
    return r.stdout.decode("utf-8", "replace")


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--out", required=True)
    a = ap.parse_args()
    root = Path.cwd().resolve()
    out = Path(a.out).resolve()
    if out == root or root in out.parents:
        sys.exit("--out must be outside the repository clone (this probe writes nothing inside it)")
    if hashlib.sha256(PROPOSED.read_bytes()).hexdigest() != PROPOSED_SHA256:
        sys.exit("bundled validate_puzzle_styled_proposed.py does not match the proposed checkpoint; re-extract the package")
    gen = root / "issues/issue_001/production/puzzle-dojo/styled-v1/_generated"
    final_png, facts_f = gen / "issue_001_page_8_puzzle_dojo_styled.png", gen / "p8.facts.json"
    if not (final_png.exists() and facts_f.exists()):
        sys.exit(f"missing {final_png} or {facts_f}: run this in the clone where step 07 ran; it never rebuilds")
    out.mkdir(parents=True, exist_ok=True)
    (out / "crops").mkdir(exist_ok=True)
    before = git(root, "status", "--porcelain")
    (out / "git-status-before.txt").write_text(before, encoding="utf-8")

    spec = importlib.util.spec_from_file_location("vps_proposed", PROPOSED)
    V = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(V)                     # main() is never called; only S, ocr, F2_CROPS and f2_crop are used
    src = PROPOSED.read_text(encoding="utf-8")
    conf_line = 'conf = str.maketrans("ILGOSZ", "11605 2".replace(" ", ""))'
    norm_line = 'norm_t = lambda t: re.sub(r"[^A-Z0-9]", "", t.upper()).translate(conf)'
    assert conf_line in src and norm_line in src and 'ratio() >= 0.9:' in src
    conf = str.maketrans("ILGOSZ", "11605 2".replace(" ", ""))
    norm_t = lambda t: re.sub(r"[^A-Z0-9]", "", t.upper()).translate(conf)

    from PIL import Image
    tv = subprocess.run(["tesseract", "--version"], capture_output=True)
    env = {"python": sys.version, "utf8_mode": sys.flags.utf8_mode, "head": git(root, "rev-parse", "HEAD").strip(),
           "tesseract": (tv.stdout or tv.stderr).decode("utf-8", "replace").splitlines()[0],
           "final_png_sha256": hashlib.sha256(final_png.read_bytes()).hexdigest(),
           "facts_sha256": hashlib.sha256(facts_f.read_bytes()).hexdigest(), "proposed_validator_sha256": PROPOSED_SHA256}
    env["same_raster_as_diagnostic_evidence"] = env["final_png_sha256"] == EVIDENCE_PNG_SHA256
    final = Image.open(final_png).convert("RGB")
    tags = [e for e in json.loads(facts_f.read_text(encoding="utf-8"))["pz"] if e["k"] == "hdr-tag"]
    rep = {"environment": env, "tags": []}
    for ti, e in enumerate(tags):
        want = norm_t(e["text"])
        t = {"text": e["text"], "box_pt": e["box"], "current": [], "proposed": []}
        for mode, interior in (("current", False), ("proposed", True)):
            for ci, (ex, ey, sc) in enumerate(V.F2_CROPS):
                img = V.f2_crop(final, e["box"], ex, ey, sc, interior=interior)
                img.save(out / "crops" / f"tag{ti}_crop{ci}_{mode}.png")
                read = V.ocr(img, None, 7)
                r = difflib.SequenceMatcher(None, norm_t(read), want).ratio()
                t[mode].append({"crop": ci, "read": read, "read_normalised": norm_t(read), "ratio": round(r, 4), "passes_0_9": r >= 0.9})
            t[f"{mode}_best"] = max(c["ratio"] for c in t[mode])
            t[f"{mode}_f2_passes"] = any(c["passes_0_9"] for c in t[mode])
        rep["tags"].append(t)
    after = git(root, "status", "--porcelain")
    (out / "git-status-after.txt").write_text(after, encoding="utf-8")
    rep["git_status_unchanged"] = before == after
    rep["current_pass"] = sum(t["current_f2_passes"] for t in rep["tags"])
    rep["proposed_pass"] = sum(t["proposed_f2_passes"] for t in rep["tags"])
    (out / "f2_focus.json").write_text(json.dumps(rep, indent=1, ensure_ascii=True) + "\n", encoding="utf-8")
    lines = [f"head {env['head']} (expected {EXPECT_HEAD}: {'yes' if env['head'] == EXPECT_HEAD else 'NO'})",
             f"same raster as the diagnostic evidence: {'yes' if env['same_raster_as_diagnostic_evidence'] else 'NO'}",
             f"tesseract: {env['tesseract']}", f"git status unchanged by the probe: {'yes' if rep['git_status_unchanged'] else 'NO'}"]
    for t in rep["tags"]:
        lines.append(f"{ascii(t['text'])}: current {'PASS' if t['current_f2_passes'] else 'FAIL'} {t['current_best']:.3f}"
                     f" | proposed {'PASS' if t['proposed_f2_passes'] else 'FAIL'} {t['proposed_best']:.3f}")
        for c, p in zip(t["current"], t["proposed"]):
            lines.append(f"   crop{c['crop']}  current {c['ratio']:.3f} {ascii(c['read'])}  |  proposed {p['ratio']:.3f} {ascii(p['read'])}")
    ok = rep["proposed_pass"] == 5 and rep["git_status_unchanged"] and env["head"] == EXPECT_HEAD
    lines.append(f"RESULT: current F2 {rep['current_pass']}/5, proposed F2 {rep['proposed_pass']}/5 -> {'GREEN' if ok else 'NOT GREEN'}")
    (out / "f2_focus.txt").write_text("\n".join(lines) + "\n", encoding="utf-8")
    print("\n".join(lines))
    print(f"written to {out}")
    return 0 if ok else 1


if __name__ == "__main__":
    sys.exit(main())
