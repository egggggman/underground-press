r"""Read-only diagnosis of validate_puzzle_styled.py check F2 (panel-header tags read back by OCR).

Run from the repository clone that failed step 11, with that clone's Python, AFTER the failed run:

    .venv\Scripts\python.exe <path>\diagnose_f2_ocr.py --out C:\up-f2-diagnosis

It reads the Page 8 raster and facts that step 07 already wrote (styled-v1\_generated\), never rebuilds or renders,
and writes nothing inside the clone: every output goes to --out (which must be outside the clone).

For every header tag and every one of F2's six crops it records exactly what F2 does (same crop boxes, upscale,
autocontrast, 25 px border, tesseract --psm 7, same normalisation and the same SequenceMatcher >= 0.9 rule), plus:
  - the crop image as PNG (what tesseract saw);
  - tesseract's raw stdout bytes (hex), their strict UTF-8 decoding, and the decoding Python's text mode uses here;
  - the normalised expected and read strings, the similarity ratio and the character edits between them;
  - the expected tag text's code points (to rule source encoding in or out);
and 1:1 and 4x crops of each tag for a visual legibility check, the tesseract version and the Python encodings.
"""
import argparse, difflib, hashlib, json, locale, os, re, subprocess, sys, tempfile
from pathlib import Path

ROOT = Path.cwd()
sys.path.insert(0, str(ROOT / "tools"))
import validate_puzzle_styled as V          # only its paths and scale constant are used; main() is never called
from PIL import Image, ImageOps

CROPS = ((2, 0, 2), (1, 0, 2), (2, 0, 3), (3, -1, 3), (1.5, 0, 2.5), (2.5, 0, 2))   # copied from F2
CONF = str.maketrans("ILGOSZ", "11605 2".replace(" ", ""))                         # copied from F2
norm_t = lambda t: re.sub(r"[^A-Z0-9]", "", t.upper()).translate(CONF)               # copied from F2


def f2_source_matches():
    """Fail loudly if F2 in this clone is not the code this probe copies."""
    src = (ROOT / "tools/validate_puzzle_styled.py").read_text(encoding="utf-8")
    need = ['for ex, ey, sc in ((2, 0, 2), (1, 0, 2), (2, 0, 3), (3, -1, 3), (1.5, 0, 2.5), (2.5, 0, 2)):',
            'conf = str.maketrans("ILGOSZ", "11605 2".replace(" ", ""))',
            'norm_t = lambda t: re.sub(r"[^A-Z0-9]", "", t.upper()).translate(conf)',
            'c = ImageOps.autocontrast(c.resize((int(c.width * sc), int(c.height * sc)), Image.LANCZOS), cutoff=2)',
            'ocr(ImageOps.expand(c, border=25, fill=255), None, 7)), norm_t(e["text"])).ratio() >= 0.9']
    return [n for n in need if n not in src]


def tesseract_bytes(img):
    with tempfile.NamedTemporaryFile(suffix=".png", delete=False) as t:
        img.save(t.name)
    try:
        r = subprocess.run(["tesseract", t.name, "stdout", "--psm", "7"], capture_output=True)
    finally:
        os.unlink(t.name)
    return r.stdout, r.returncode, r.stderr


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--out", required=True)
    a = ap.parse_args()
    out = Path(a.out).resolve()
    if out == ROOT or ROOT in out.parents:
        sys.exit("--out must be outside the repository clone (this probe writes nothing inside it)")
    final_png, facts_f = V.GEN / "issue_001_page_8_puzzle_dojo_styled.png", V.GEN / "p8.facts.json"
    if not (final_png.exists() and facts_f.exists()):
        sys.exit(f"missing {final_png} or {facts_f}: run this in the clone where step 07 ran; it never rebuilds")
    out.mkdir(parents=True, exist_ok=True)
    (out / "crops").mkdir(exist_ok=True)
    missing = f2_source_matches()
    tv = subprocess.run(["tesseract", "--version"], capture_output=True)
    env = {"python": sys.version, "PYTHONUTF8": os.environ.get("PYTHONUTF8"), "utf8_mode": sys.flags.utf8_mode,
           "locale_preferred_encoding": locale.getpreferredencoding(False), "stdout_encoding": sys.stdout.encoding,
           "tesseract_version": (tv.stdout or tv.stderr).decode("utf-8", "replace").strip(),
           "final_png": str(final_png), "final_png_sha256": hashlib.sha256(final_png.read_bytes()).hexdigest(),
           "facts_sha256": hashlib.sha256(facts_f.read_bytes()).hexdigest(), "f2_code_differs_from_probe": missing}
    final = Image.open(final_png).convert("RGB")
    facts = json.loads(facts_f.read_text(encoding="utf-8"))
    tags = [e for e in facts["pz"] if e["k"] == "hdr-tag"]
    S = V.S
    report = {"environment": env, "tags": []}
    for ti, e in enumerate(tags):
        x, y, w, h = e["box"]
        want = norm_t(e["text"])
        tag = {"text": e["text"], "code_points": [f"U+{ord(ch):04X}" for ch in e["text"]],
               "utf8_hex": e["text"].encode("utf-8").hex(" "), "box_pt": e["box"], "expected_normalised": want, "crops": []}
        whole = final.crop((int((x - 8) * S), int((y - 4) * S), int((x + w + 8) * S), int((y + h + 4) * S)))
        whole.save(out / "crops" / f"tag{ti}_1to1.png")
        whole.resize((whole.width * 4, whole.height * 4), Image.NEAREST).save(out / "crops" / f"tag{ti}_4x.png")
        for ci, (ex, ey, sc) in enumerate(CROPS):
            c = final.crop((int((x - ex) * S), int((y - ey) * S), int((x + w + ex) * S), int((y + h + ey) * S))).convert("L")
            c = ImageOps.autocontrast(c.resize((int(c.width * sc), int(c.height * sc)), Image.LANCZOS), cutoff=2)
            img = ImageOps.expand(c, border=25, fill=255)
            img.save(out / "crops" / f"tag{ti}_crop{ci}.png")
            raw, rc, err = tesseract_bytes(img)
            try:
                strict = raw.decode("utf-8")
            except UnicodeDecodeError as x_:
                strict = f"NOT UTF-8: {x_}"
            textmode = raw.decode(locale.getpreferredencoding(False), "replace") if not sys.flags.utf8_mode else raw.decode("utf-8", "replace")
            got = norm_t(textmode.strip())
            sm = difflib.SequenceMatcher(None, got, want)
            tag["crops"].append({"crop": ci, "ex_ey_scale": [ex, ey, sc], "tesseract_rc": rc, "raw_hex": raw.hex(" "),
                                 "utf8": strict.strip(), "text_mode": textmode.strip(), "read_normalised": got,
                                 "ratio": round(sm.ratio(), 4), "passes_0_9": sm.ratio() >= 0.9,
                                 "edits": [[op, got[i1:i2], want[j1:j2]] for op, i1, i2, j1, j2 in sm.get_opcodes() if op != "equal"],
                                 "stderr": err.decode("utf-8", "replace").strip()[-200:]})
        tag["best_ratio"] = max(c["ratio"] for c in tag["crops"])
        tag["f2_passes"] = any(c["passes_0_9"] for c in tag["crops"])
        report["tags"].append(tag)
    (out / "f2_diagnosis.json").write_text(json.dumps(report, indent=1, ensure_ascii=True) + "\n", encoding="utf-8")
    lines = [f"tesseract: {env['tesseract_version'].splitlines()[0] if env['tesseract_version'] else '?'}",
             f"python text decoding: {'utf-8 (UTF-8 mode)' if sys.flags.utf8_mode else env['locale_preferred_encoding']}"]
    if missing:
        lines.append("WARNING: F2 code in this clone differs from the probe: " + "; ".join(missing))
    for t in report["tags"]:
        lines.append(f"{'PASS' if t['f2_passes'] else 'FAIL'} {t['text'].encode('ascii', 'backslashreplace').decode()}  best {t['best_ratio']:.3f}")
        for c in t["crops"]:
            lines.append(f"   crop{c['crop']} {c['ratio']:.3f}  read {ascii(c['text_mode'])} -> {c['read_normalised']}  edits {c['edits']}")
    (out / "f2_diagnosis.txt").write_text("\n".join(lines) + "\n", encoding="utf-8")
    print("\n".join(lines))
    print(f"written to {out}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
