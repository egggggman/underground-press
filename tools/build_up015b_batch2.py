#!/usr/bin/env python3
"""UP-015B: Figma Batch 2 release asset (Pages 8-9). 10 files, each <= 1 MB, zipped.
Inputs: UP-015A stage (run tools/build_figma_editable_package.py first). Output (git-ignored):
issues/issue_001/figma-handoff/_generated/UP-015B/UP-015B_FIGMA_BATCH2.zip
Embedded rasters inside component SVGs are replaced by labelled placeholder rectangles (size limit) and listed, with
sha256 and source file, in the restoration manifest. No production master is modified."""
import base64, hashlib, json, re, subprocess, zipfile
from pathlib import Path
from PIL import Image

ROOT = Path(__file__).resolve().parents[1]
FH = ROOT / "issues/issue_001/figma-handoff"; GEN = FH / "_generated"
ST = GEN / "UP-015A_stage"; PK = GEN / "UP-015A_FIGMA_EDITABLE_SOURCES"
OUT = GEN / "UP-015B"; OUT.mkdir(exist_ok=True, parents=True)
P = ROOT / "issues/issue_001/production"; SV = P / "puzzle-dojo/styled-v1"
COMP = ROOT / "templates/puzzle-dojo/golden-skin/components"
LIMIT = 1_000_000


def sha(b): return hashlib.sha256(b).hexdigest()
def git(*a): return subprocess.run(["git", *a], cwd=ROOT, capture_output=True, text=True).stdout.strip()


comp_files = {f.name: f.read_text() for f in COMP.glob("*.svg")}
restore = []


def strip(svg, page):
    def img(m):
        tag = m.group(0); uri = re.search(r'href="(data:image/[^;]+;base64,([^"]+))"', tag)
        if not uri: return tag
        raw = base64.b64decode(uri.group(2)); key = uri.group(2)[:80]
        cands = [n for n, t in comp_files.items() if key in t]; src = cands[0] if cands else None
        a = {k: re.search(rf'\b{k}="([^"]+)"', tag) for k in ("x", "y", "width", "height")}
        a = {k: (v.group(1) if v else "0") for k, v in a.items()}
        rid = f"restore_{len(restore) + 1:02d}"
        restore.append(dict(id=rid, page=page, component_svg_candidates=["templates/puzzle-dojo/golden-skin/components/" + c for c in cands], mime=re.search(r"data:(image/[^;]+)", uri.group(1)).group(1), bytes=len(raw), sha256=sha(raw),
                            position_in_component_units=dict(a), how_to_restore="Open the component SVG in the repository (or UP-015A Page_09/component_svgs for Page 9), which still contains this raster embedded at the same x/y/width/height; place it in the rectangle named in the review SVG."))
        return f'<rect id="{rid}" x="{a["x"]}" y="{a["y"]}" width="{a["width"]}" height="{a["height"]}" fill="#d9c9a0" fill-opacity="0.55" stroke="#8c2118" stroke-width="2" stroke-dasharray="8 5" data-restore-artwork="{"|".join(cands)}" data-restore-sha256="{sha(raw)[:16]}"/>'
    return re.sub(r"<image\b[^>]*>", img, svg)


files = {}
for n in (8, 9):
    s = (ST / f"page_0{n}" / f"page_0{n}_editable.svg").read_text()
    s = strip(s, n)
    s = s.replace("<desc>", f"<desc>UP-015B REVIEW COPY: embedded rasters removed (dashed red rectangles = artwork to restore from the restoration manifest). ", 1)
    assert len(s.encode()) < LIMIT, (n, len(s))
    files[f"UP015B_page_0{n}_review.svg"] = s.encode()
    im = Image.open(SV / f"issue_001_page_{n}_puzzle_dojo_styled.preview.jpg").convert("RGB"); im.thumbnail((1000, 1550))
    for q in (85, 78, 70, 60):
        import io; b = io.BytesIO(); im.save(b, "JPEG", quality=q)
        if b.tell() < LIMIT: break
    files[f"UP015B_page_0{n}_baseline_preview.jpg"] = b.getvalue()

gates = (ROOT / "docs/PUZZLE_ACCEPTANCE_GATES.md").read_text()
may = (PK / "Puzzle_Dojo_Protection/FIGMA_MAY_REFINE_vs_MUST_NOT_CHANGE.md").read_text()
files["UP015B_PUZZLE_PROTECTION_RULES_AND_ACCEPTANCE_GATES.md"] = ("# Puzzle Dojo protection rules and acceptance gates (UP-015B)\n\n" + may + "\n\n---\n\n# Permanent puzzle acceptance gates (docs/PUZZLE_ACCEPTANCE_GATES.md)\n\n" + gates).encode()

reg = json.loads((PK / "Puzzle_Dojo_Protection/protected_regions/protected_regions_all.json").read_text())
reg["page"] = 8; reg["layer_names_in_review_svg"] = "group PROTECTED_SOLVING_INK_LAYER; elements carry data-pz and data-protected"
reg["page_9_protected_pixels_pt"] = [{"name": "ad-slot (approved ad art)", "x": 22, "y": 102, "w": 476, "h": 280}, {"name": "mini-slot (approved ad art)", "x": 510, "y": 676, "w": 260, "h": 248}]
reg["page_9_note"] = "Page 9 carries no solving ink; its protected items are the approved ad pixels and the puzzle-answer references."
files["UP015B_protected_regions.json"] = json.dumps(reg, indent=1).encode()

geo = {"units": "pt, top-left origin, 792x1224 page", "geometry_page_8": {}, "functional_data": {}}
for g in ("crossword", "sudoku", "neighborhood_search", "pizza_cipher"):
    geo["geometry_page_8"][g] = json.loads((PK / f"Puzzle_Dojo_Protection/geometry/{g}_geometry.json").read_text())["regions"]
    geo["functional_data"][g] = json.loads((PK / f"Puzzle_Dojo_Protection/functional_data/{g}.json").read_text())
geo["word_search_extraction"] = json.loads((PK / "Puzzle_Dojo_Protection/mechanics/word_search_extraction.json").read_text())
geo["status"] = "Validated puzzle data (original-v1). DO NOT CHANGE. Human playtest pending."
files["UP015B_puzzle_geometry_and_data.json"] = json.dumps(geo, indent=1).encode()

logs = {}
for k in ("styled", "original", "functional", "dojo"):
    t = (PK / f"Puzzle_Dojo_Protection/validation_results/{k}.log").read_text().strip().splitlines()
    logs[k] = [l for l in t if re.search(r"\d+/\d+|passed|exit", l)][-3:]
proofs = []
mf = {r["path"]: r for r in json.loads((FH.parent.parent.parent / "issues/issue_001/figma-handoff/_generated/UP-015_FIGMA_HANDOFF/MANIFEST.json").read_text())} if (GEN / "UP-015_FIGMA_HANDOFF/MANIFEST.json").exists() else {}
for k, r in mf.items():
    if re.match(r"02_Existing_Issue_001/pages_png/p0[89]_", k) or k.startswith("07_Puzzle_Dojo/styled_pages/pages_8_9") or k.startswith("07_Puzzle_Dojo/styled_pages/p8_styled") or "UP-012A_complete" in k:
        proofs.append(f"- `{k}` sha256 `{r['sha256']}` ({r['bytes']} bytes) in UP-015_FIGMA_HANDOFF.zip")
files["UP015B_validation_and_proof_references.md"] = ("# Validation and proof references (UP-015B)\n\nSource commit: `" + git("rev-parse", "HEAD") + "` on puzzle-dojo/up-011-styled-spread (PR #38 draft, unmerged).\n\n## Validator results (run for UP-015A)\n" + "\n".join(f"- `validate_puzzle_{k}.py`: " + "; ".join(v) for k, v in logs.items()) +
    "\n\n## Page 8-9 editable export validation (UP-015A)\nText intact on both pages; 792x1224 pt; Page 8: 500 `data-pz` regions in the SVG match the 500 measured by render_layers.py per kind. Residual pixel difference vs the HTML render is anti-aliasing only (blurred mean abs diff 5.6 / 5.6 of 255).\n\n## Full-size proofs (not in this asset; 1 MB limit)\n" + "\n".join(proofs) +
    "\n\nThe two baseline previews in this asset are downsized JPEGs of `issues/issue_001/production/puzzle-dojo/styled-v1/issue_001_page_{8,9}_puzzle_dojo_styled.preview.jpg`.\n\nNothing here is a print approval or publication approval.\n").encode()

files["UP015B_restoration_manifest.json"] = json.dumps({"note": "Embedded rasters (advertisement and artwork) removed from the review SVGs for the 1 MB limit. Nothing in the repository was changed; the originals remain in the listed component SVGs and approved ad masters.", "restore": restore,
    "approved_ad_masters": "design-system/ad-library/approved/ (and approved_v2/); Page 9 slot placement in templates/puzzle-dojo/golden-skin/ad_assignments.issue_001.json; see UP-015_FIGMA_HANDOFF.zip 06_Advertisements", "artwork_note": "Seagullotine panel art on Page 9 awaits the D-013 correction; the current raster is preserved unchanged."}, indent=1).encode()

order = sorted(files)
sums = "\n".join(f"{sha(files[k])}  {k}" for k in order)
files["UP015B_README_CHECKSUMS.md"] = ("# UP-015B Figma Batch 2: Pages 8-9 (10 files, each under 1 MB)\n\nSupplements UP-015A. Source commit `" + git("rev-parse", "HEAD") + "`. Page One remains locked; B2 provisional; no puzzle changes, merges or publication approval.\n\nImport: drag `UP015B_page_08_review.svg` / `UP015B_page_09_review.svg` into Figma frames 792x1224. Dashed red rectangles are artwork placeholders (see `UP015B_restoration_manifest.json`). Do NOT edit anything listed in `UP015B_protected_regions.json`; see the rules file.\n\n## SHA-256 of the other nine files\n```\n" + sums + "\n```\n").encode()
assert len(files) == 10 and all(len(v) < LIMIT for v in files.values()), {k: len(v) for k, v in files.items()}
z = OUT / "UP-015B_FIGMA_BATCH2.zip"
with zipfile.ZipFile(z, "w", zipfile.ZIP_DEFLATED, compresslevel=9) as zf:
    for k in sorted(files): zf.writestr(k, files[k])
print({k: len(v) for k, v in sorted(files.items())}, z.stat().st_size, sha(z.read_bytes()))
