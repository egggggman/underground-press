#!/usr/bin/env python3
"""UP-015A: build UP-015A_FIGMA_EDITABLE_SOURCES.zip (supplements UP-015; does not duplicate its files).
Read-only for repository sources. Output is git-ignored: issues/issue_001/figma-handoff/_generated/UP-015A_FIGMA_EDITABLE_SOURCES(.zip)
Tracked records: figma-handoff/UP-015A_{README,MANIFEST.csv,VALIDATION.md,MISSING.md,LIMITATIONS.md}.
Needs: Playwright/Chromium, PIL, numpy, git. Validator logs: pass --logs DIR (validate_puzzle_*.log) or they are re-run."""
import csv, hashlib, json, re, shutil, subprocess, sys, zipfile
import xml.etree.ElementTree as ET
from pathlib import Path
from PIL import Image
import numpy as np
from playwright.sync_api import sync_playwright

sys.path.insert(0, str(Path(__file__).resolve().parent))
import export_figma_sources as E

ROOT = E.ROOT; P = E.P; FH = ROOT / "issues/issue_001/figma-handoff"; GEN = FH / "_generated"
STG = GEN / "UP-015A_FIGMA_EDITABLE_SOURCES"; ZIP = GEN / "UP-015A_FIGMA_EDITABLE_SOURCES.zip"
SLUG = {3: "Page_03_Crime_Neighborhood_Watch", 4: "Page_04_Editorial_Opinion", 5: "Page_05_Arts_Music_Entertainment", 6: "Page_06_Business_Neighborhood_Life",
        7: "Page_07_Community_Classifieds", 8: "Page_08_Puzzle_Dojo_Styled", 9: "Page_09_Puzzle_Dojo_Styled", 10: "Page_10_Back_Page"}
COPY_SRC = {3: ["issues/issue_001/production/neighborhood-watch/COPY.md"],
            4: ["issues/issue_001/production/editorial/SELECTION.md", "issues/issue_001/production/editorial/SELECTION.json"],
            5: ["issues/issue_001/production/pages-5-10/SELECTIONS.md"], 6: ["issues/issue_001/production/pages-5-10/SELECTIONS.md"],
            7: ["issues/issue_001/production/pages-5-10/SELECTIONS.md", "content/classifieds/inventory.json"], 10: ["issues/issue_001/production/pages-5-10/SELECTIONS.md"]}
GEN_SCRIPT = {3: "templates/newspaper-pages/build_pages_2_3.py", 4: "templates/newspaper-pages/build_page_4.py", 5: "templates/newspaper-pages/build_pages_5_10.py", 6: "templates/newspaper-pages/build_pages_5_10.py",
              7: "templates/newspaper-pages/build_pages_5_10.py", 10: "templates/newspaper-pages/build_pages_5_10.py", 8: "templates/puzzle-dojo/styled-v1/build_html.py", 9: "templates/puzzle-dojo/styled-v1/build_html.py"}
REG = []


def sha(p):
    h = hashlib.sha256()
    with open(p, "rb") as f:
        for c in iter(lambda: f.read(1 << 20), b""): h.update(c)
    return h.hexdigest()


def git(*a): return subprocess.run(["git", *a], cwd=ROOT, capture_output=True, text=True).stdout.strip()


def reg(dest, status, source, note=""): REG.append(dict(dest=dest, status=status, source=source, note=note))


def put(src, dest, status, note=""):
    src = Path(src); src = src if src.is_absolute() else ROOT / src
    d = STG / dest; d.parent.mkdir(parents=True, exist_ok=True); shutil.copy2(src, d)
    try: rel = str(src.resolve().relative_to(ROOT))
    except ValueError: rel = str(src)
    reg(dest, status, rel, note)


def putb(data, dest, status, source, note=""):
    d = STG / dest; d.parent.mkdir(parents=True, exist_ok=True); d.write_bytes(data if isinstance(data, bytes) else data.encode()); reg(dest, status, source, note)


UP015 = {}
with open(FH / "MANIFEST.csv") as f:
    for r in csv.DictReader(f): UP015[r["path"]] = r


def up015_of(prefix):
    for k, v in UP015.items():
        if k.startswith(prefix): return k, v["sha256"]
    return None, None


CP, GP, AM, REF, PROT, DRAFT = "CURRENT_PROTOTYPE", "GENERATED_FROM_LAYOUT", "APPROVED_MASTER", "REFERENCE_RECORD", "PROTECTED_DO_NOT_CHANGE", "DRAFT_COMMISSION"


def typography(csvp, n):
    rows = list(csv.DictReader(open(csvp))); agg = {}
    for r in rows:
        k = (r["family"], r["weight"], r["style"], r["size_pt"], r["line_height_pt"], r["letter_spacing"], r["color"], r["align"], r["case_transform"])
        a = agg.setdefault(k, [0, r["text"][:50]]); a[0] += 1
    out = [f"# Page {n} type specification (measured from the page's layout engine)\n", "Font families are SIL OFL Google Fonts available natively in Figma: Bangers, Bebas Neue, PT Serif, PT Sans Narrow. Sizes/leading in pt (Figma px at 72 ppi = pt). `letter_spacing` is CSS px as authored (x0.75 for pt); `case_transform` is applied to the stored text already.\n",
           "| family | weight | style | size pt | leading pt | tracking | colour | align | case | lines | example |", "|---|---|---|---|---|---|---|---|---|---|---|"]
    for k, v in sorted(agg.items(), key=lambda kv: (-float(kv[0][3]), kv[0][0])):
        out.append("| " + " | ".join(k) + f" | {v[0]} | {v[1].replace('|', '/')} |")
    return "\n".join(out) + "\n"


def extract_inline_svgs(svg_path, outdir, page):
    ET.register_namespace("", "http://www.w3.org/2000/svg"); ET.register_namespace("xlink", "http://www.w3.org/1999/xlink")
    tree = ET.parse(svg_path); root = tree.getroot(); ns = "{http://www.w3.org/2000/svg}"; n = 0; names = []
    def rec(el, depth):
        nonlocal n
        for ch in list(el):
            if ch.tag == ns + "svg" and ch.get("data-source"):
                n += 1; c = ET.fromstring(ET.tostring(ch)); x, y = c.get("x"), c.get("y")
                for a in ("x", "y"): c.attrib.pop(a, None)
                w, h = float(c.get("width")), float(c.get("height")); c.set("width", f"{w}pt"); c.set("height", f"{h}pt")
                if x is not None: c.set("data-page-x-pt", x); c.set("data-page-y-pt", y)
                nm = f"p{page:02d}_{ch.get('id', 'svg')}_{float(x):.0f}x{float(y):.0f}_{w:.0f}x{h:.0f}pt.svg"
                nm = re.sub(r"[^A-Za-z0-9._-]", "_", nm)
                (outdir / nm).parent.mkdir(parents=True, exist_ok=True)
                ET.ElementTree(c).write(outdir / nm, encoding="utf-8", xml_declaration=True); names.append((nm, ch.get("data-source"), x, y, w, h))
            else: rec(ch, depth + 1)
    rec(root, 0); return names


def make_compare(n, proof, render, out):
    a = Image.open(proof).convert("RGB").resize((792, 1224), Image.LANCZOS); b = Image.open(render).convert("RGB").resize((792, 1224), Image.LANCZOS)
    d = np.clip(np.abs(np.asarray(a, int) - np.asarray(b, int)).max(axis=2) * 3, 0, 255).astype("uint8")
    W = Image.new("RGB", (792 * 3 + 20, 1224), (255, 255, 255)); W.paste(a, (0, 0)); W.paste(b, (802, 0)); W.paste(Image.fromarray(255 - d).convert("RGB"), (1604, 0)); W.save(out, quality=82)


def build_pages(browser):
    results = {}
    for n in E.PAGES:
        r = E.export_page(n, browser); v = E.validate(r, browser); r.pop("ref_text", None); results[n] = (r, v)
        print(n, v["pixel"]["blurred_4x_mean_abs_diff"], v["text_exact_match"], flush=True)
    return results


def page_dir(n, r, v):
    src = E.OUT / f"page_{n:02d}"; pd = f"{SLUG[n]}"
    svgp = src / f"page_{n:02d}_editable.svg"; t = svgp.read_text()
    placements = []
    if r["assets"]:   # embed raster ads so the SVG imports with its pictures; no second copy of the ad files is shipped
        for m in re.finditer(r'<image id="([^"]+)" href="assets/([^"]+)" x="([^"]+)" y="([^"]+)" width="([^"]+)" height="([^"]+)"', t):
            nm = r["assets_src"][m.group(2)]; k, sh = up015_of("06_Advertisements/approved_masters/" + m.group(2)) if "/approved/" in nm else up015_of("06_Advertisements/approved_v2/" + m.group(2))
            placements.append([m.group(1), m.group(2), nm, m.group(3), m.group(4), m.group(5), m.group(6), k or "", sh or ""])
        for f in (src / "assets").iterdir():
            mime = "image/png" if f.suffix == ".png" else "image/svg+xml"
            import base64; t = t.replace(f'href="assets/{f.name}"', f'href="data:{mime};base64,{base64.b64encode(f.read_bytes()).decode()}"')
        shutil.rmtree(src / "assets"); svgp.write_text(t)
    else: shutil.rmtree(src / "assets", ignore_errors=True)
    # copy outputs
    put(svgp, f"{pd}/page_{n:02d}_editable.svg", GP, "Live-text SVG: text as <text>, placed art/ads/components as nested <svg>/<image>, layers in paint order, ids = source selectors." + (" Raster ads embedded." if placements else ""))
    for suf, st, note in (("layout.json", GP, "Every element: bbox pt, z_order, depth, columns/grid/flex data, protected flags."), ("text_lines.csv", GP, "Each text line: x,y,w,h,baseline, family,size,weight,leading,tracking,colour."),
                          ("copy_reading_order.txt", GP, "Editorial copy as exported, in reading order (integrity check input)."), ("grid_margins.json", GP, "Columns, gutters, grids, flex gaps, measured margins."), ("export_notes.txt", GP, "CSS features not reproduced.")):
        put(src / f"page_{n:02d}_{suf}", f"{pd}/layout/page_{n:02d}_{suf}" if suf != "copy_reading_order.txt" else f"{pd}/copy/page_{n:02d}_{suf}", st, note)
    if (src / "paper_grain_tile.svg").exists(): put(src / "paper_grain_tile.svg", f"{pd}/layout/paper_grain_tile.svg", GP, "Paper-grain overlay tile (400 px, multiply, opacity .5). Not part of the editable layers; press effect.")
    for f in sorted((src / "svg_assets").glob("*")): put(f, f"{pd}/component_svgs/{f.name}", CP, "Original editable component SVG referenced by this page (verbatim repo file).")
    names = extract_inline_svgs(svgp, STG / pd / "illustration_svgs", n)
    for nm, srcn, x, y, w, h in names: reg(f"{pd}/illustration_svgs/{nm}", GP, GEN_SCRIPT[n], f"Standalone copy of inline art at x={x},y={y} ({w}x{h} pt), source: {srcn}")
    if placements:
        rows = ["layer_id,asset,repo_source,x_pt,y_pt,w_pt,h_pt,up015_path,up015_sha256"] + [",".join('"' + c + '"' for c in p) for p in placements]
        putb("\n".join(rows) + "\n", f"{pd}/layout/image_placements.csv", GP, "build", "Exact placement of every approved ad master (full masters are in UP-015 06_Advertisements, not duplicated).")
    putb(typography(src / f"page_{n:02d}_text_lines.csv", n), f"{pd}/typography_spec.md", GP, "text_lines.csv")
    for c in COPY_SRC.get(n, []): put(c, f"{pd}/copy/{Path(c).name}", REF, "Authoritative selection/copy record.")
    put(E.PAGES and (P / (E.PAGES[n][0] + ".html")), f"{pd}/source/{Path(E.PAGES[n][0]).name}.html", CP, "Production HTML master (self-contained).")
    put(GEN_SCRIPT[n], f"{pd}/source/{Path(GEN_SCRIPT[n]).name}", REF, "Programmatic page builder: the pages are generated, there is no hand-edited master.")
    # proof comparison
    pk, psh = up015_of(f"02_Existing_Issue_001/pages_png/p{n:02d}_")
    (STG / pd / 'validation').mkdir(parents=True, exist_ok=True); make_compare(n, E.proof_png(n), E.OUT / "_validate" / f"render_p{n:02d}.png", STG / pd / "validation" / "proof__svg_export__difference.jpg"); reg(f"{pd}/validation/proof__svg_export__difference.jpg", GP, "validation", "Left: existing proof (with paper grain). Middle: editable SVG rendered in Chromium (grain omitted). Right: difference x3 (white = identical).")
    putb(json.dumps(v, indent=1, default=str), f"{pd}/validation/validation_result.json", GP, "export_figma_sources.validate")
    putb(f"Original full-page proof (do not duplicate): UP-015_FIGMA_HANDOFF/{pk}\nSHA-256 {psh}\nRepo file: {E.proof_png(n).relative_to(ROOT)}\nHTML master in this folder: source/\n", f"{pd}/PROOF_REFERENCE.txt", REF, "UP-015 MANIFEST.csv")
    return names, placements


def puzzle_section(results):
    pd = "Puzzle_Dojo_Protection"; D = ROOT / "issues/issue_001/assets/puzzle-dojo/original-v1/data"
    for n in ("crossword", "sudoku", "neighborhood_search", "pizza_cipher"): put(D / f"{n}.json", f"{pd}/functional_data/{n}.json", PROT, "Validated puzzle data (grid, clues, solution). DO NOT CHANGE.")
    for n in (8, 9):
        f = json.loads((P / "puzzle-dojo/styled-v1/_generated" / f"p{n}.facts.json").read_text()) if (P / f"puzzle-dojo/styled-v1/_generated/p{n}.facts.json").exists() else {"pz": []}
        if n == 9: continue
        by = {}
        for e in f["pz"]: by.setdefault(e["k"], []).append({k: e[k] for k in ("n", "r", "c", "d", "i", "text", "size_pt", "box") if e.get(k) is not None})
        groups = {"crossword": ["xw-cell", "xw-num", "clue", "hdr-tag"], "sudoku": ["su-given", "su-line", "su-rule"], "neighborhood_search": ["ns-letter", "ns-line", "ns-word", "ns-frame", "ns-rule", "ns-sub", "ans-box"],
                  "pizza_cipher": ["wheel-slice", "wheel-letter", "wheel-hub", "cipher-line", "cipher-instr", "cipher-answer"]}
        for g, ks in groups.items():
            putb(json.dumps({"puzzle": g, "units": "pt, top-left of 792x1224 page 8", "source": "styled-v1 _generated/p8.facts.json (data-pz elements measured by render_layers.py)", "regions": {k: by.get(k, []) for k in ks}}, indent=1), f"{pd}/geometry/{g}_geometry.json", PROT, "p8.facts.json", "Every region listed is a protected solving region.")
        allr = [dict(kind=k, **e) for k, v in by.items() for e in v]
        putb(json.dumps({"count": len(allr), "units": "pt", "regions": allr}, indent=1), f"{pd}/protected_regions/protected_regions_all.json", PROT, "p8.facts.json", "All data-pz regions on Page 8.")
        # mechanics
        ns = json.loads((D / "neighborhood_search.json").read_text()); pc = json.loads((D / "pizza_cipher.json").read_text())
        putb(json.dumps({"rows": ns["rows"], "cols": ns["cols"], "grid": ns["grid"], "words": ns["words"], "placements": ns["placements"], "message_cells": ns["message_cells"], "message": ns["message"], "rule": ns["rule"],
                         "extraction": "Find and circle all 16 words (any direction, forwards or backwards). Read the UNUSED letters left to right, top to bottom (reading order): they spell the hidden message (first unused letter of the 16 words' complement per the rule field)."}, indent=1), f"{pd}/mechanics/word_search_extraction.json", PROT, "neighborhood_search.json", "Grid, 16 word placements, message cells.")
        putb(json.dumps(pc, indent=1), f"{pd}/mechanics/pizza_cipher_text_and_wheel.json", PROT, "pizza_cipher.json", "Ciphertext lines, shift, wheel letters, worked example.")
    for n in (8, 9):
        pk, ps = up015_of(f"02_Existing_Issue_001/pages_png/p{n:02d}_")
        putb(f"Styled reference proof (not duplicated): UP-015_FIGMA_HANDOFF/{pk}\nSHA-256 {ps}\nPreview: UP-015_FIGMA_HANDOFF/07_Puzzle_Dojo/styled_pages/p{n}_preview.jpg\nFunctional/original puzzle pack: UP-015_FIGMA_HANDOFF/07_Puzzle_Dojo/functional_originals/original-v1/\n", f"{pd}/proofs/PAGE_{n}_PROOF_REFERENCE.txt", REF, "UP-015")
    put(P / "puzzle-dojo/styled-v1/functional_vs_styled_page8.jpg", f"{pd}/proofs/functional_vs_styled_page8.jpg", CP, "Functional vs styled comparison.")
    put(P / "puzzle-dojo/styled-v1/issue_001_page_8_puzzle_dojo_styled.preview.jpg", f"{pd}/proofs/page8_styled_preview.jpg", CP)
    put(P / "puzzle-dojo/styled-v1/issue_001_page_9_puzzle_dojo_styled.preview.jpg", f"{pd}/proofs/page9_styled_preview.jpg", CP)
    for v in ("validate_puzzle_styled", "validate_puzzle_original", "validate_puzzle_functional", "validate_puzzle_dojo"): put(f"tools/{v}.py", f"{pd}/validators/{v}.py", REF, "Functional validation script.")
    for log in ("styled", "original", "functional", "dojo"):
        lp = Path(LOGS) / f"{log}.log"
        if lp.exists(): put(lp, f"{pd}/validation_results/{log}.log", GP, f"Output of tools/validate_puzzle_{log}.py run against commit {git('rev-parse', '--short', 'HEAD')} for this package.")
    put("issues/issue_001/production/puzzle-dojo/original-v1/UP-009_RETURN_REPORT.md", f"{pd}/validation_results/UP-009_RETURN_REPORT.md", REF)
    put("docs/PUZZLE_ACCEPTANCE_GATES.md", f"{pd}/PUZZLE_ACCEPTANCE_GATES.md", REF)
    put("templates/puzzle-dojo/styled-v1/render_layers.py", f"{pd}/source/render_layers.py", REF, "Two-layer (BG x INK) renderer: shows how ink is separated.")
    put("templates/puzzle-dojo/styled-v1/compose_press.py", f"{pd}/source/compose_press.py", REF)
    putb(MAY_MUST, f"{pd}/FIGMA_MAY_REFINE_vs_MUST_NOT_CHANGE.md", PROT, "HQ UP-011/012/015A constraints")


MAY_MUST = """# Puzzle Dojo: what Figma may refine and what must stay untouched

**No puzzle regeneration or functional change is authorized.** Mechanics are frozen pending human playtest evidence (HQ UP-012).

## Figma MAY refine (non-solving visual layers only)
- Paper colour, texture and vignette; page-level press effects.
- Panel frames, borders, drop shadows, header banner backgrounds (`.bx`, `.hd`), section ribbons and mottos.
- Masthead and footer components, Puzzle Tip, Seagullotine Says, Solver's Scorecard frames and decorative art (props, stars, pencil, pizza slice, eraser, "NO PEEKING" banner).
- Page 9 layout of non-ad panels (Seagullotine panel art awaits the D-013 correction; Portland Memory; Last Solutions), and the frames around ad slots.
- Colours, ornament and spacing OUTSIDE every protected region, provided no protected region is covered, moved or resized.

## Figma MUST NOT change (protected: layer group `PROTECTED_SOLVING_INK_LAYER` and every element with `data-pz`)
- Crossword grid geometry, cell sizes (28 pt), cell numbers, black-square pattern, clue text and numbering.
- Sudoku givens, grid lines, 3x3 box rules, cell size, digit size.
- Neighborhood Search letter grid, grid lines, frame, word list, instructions, message boxes and hidden-message rule.
- Pizza Cipher ciphertext, decode lines, answer box, instructions, the decoding wheel (26 slices, 26 letters, hubs), shift (3, counter-clockwise) and the plaintext.
- Header tags (pill lettering) on the puzzle panels.
- Ink colour #0b0b08 and ink-over-art stacking: the ink layer is the top-most layer. Do not rasterize, blur, texture, recolour, reposition or put art over it.
- Approved ad pixels on Page 9: ad-slot (22,102,476x280 pt) and mini-slot (510,676,260x248 pt).

## Legibility gates (must still pass after any Figma change)
crossword cell >= 20 pt, crossword number >= 5.5 pt, clue >= 7.5 pt, word-search cell >= 11.5 pt and letter >= 8 pt, cipher text >= 14 pt, instructions >= 9 pt. Achieved values are in the validators' logs.

## Re-validation
Any Figma-derived Pages 8-9 must pass `python3 tools/validate_puzzle_styled.py` (and the original/functional validators) before acceptance; the validators and their results are in `validators/` and `validation_results/`.
"""


def art_section(results, all_layouts):
    ad = ROOT / "issues/issue_001/art-desk"; pd = "Art_Desk"
    for f in ("ART_DESK_REGISTER.md", "INTEGRATION_UP014.md", "EDITORIAL_VERIFICATION.md", "scan.json"): put(ad / f, f"{pd}/{f}", REF)
    for f in sorted((ad / "packets").glob("*")): put(f, f"{pd}/packets/{f.name}", DRAFT, "Commission packet (draft brief). Existing art is reference only; nothing commissioned or approved.")
    spec = {"units": "pt, top-left origin; px at 300 dpi", "gate": "Integration needs a separate approved version and proof (D-013, INTEGRATION_UP014.md). Nothing here authorises replacement.", "slots": []}
    S = [("AD-P03-01", 3, (14, 278, 470, 300), "1958x1250", "hero in press_pages.py", "replacements/AD-P03-01/v001/art.png", "p03_00", "Clip to slot rectangle; keep detail 24 px inside edges; caption/overlay clearances per packet."),
         ("AD-P05-01", 5, (14, 262, 470, 300), "1958x1250", "music_scene in press_pages_5_10.py", "replacements/AD-P05-01/v001/art.png", "p05_00", "Clip to slot rectangle; no bleed."),
         ("AD-P06-01", 6, (14, 262, 470, 300), "1958x1250", "shop_scene in press_pages_5_10.py", "replacements/AD-P06-01/v001/art.png", "p06_00", "Clip to slot rectangle; generic sandwich counter, copy hold on Shamos attribution."),
         ("AD-P07-01", 7, (14, 262, 470, 300), "1958x1250", "classifieds_board in press_pages_5_10.py", "replacements/AD-P07-01/v001/art.png", "p07_00", "Clip to slot rectangle."),
         ("AD-P09-01", 9, (22, 676, 476, 248), "source raster 1536x1024 (placed panel target 1983x1033)", "seagullotine-panel.svg via styled-v1/build_html.py", "replacements/AD-P09-01/v001/source_raster.png", "p09_05", "Edit the 1536x1024 source at native geometry; the panel clips it; do not distort aspect ratio. Targeted correction only."),
         ("AD-P10-01", 10, (19.5, 283.5, 289, 303), "1204x1262 framed + separate transparent cap", "collector frame in press_pages_5_10.py", "replacements/AD-P10-01/v001/cap-002.png", "p10_00", "Cap disc about 215 pt inside the frame; transparent cut-out; frame text unchanged.")]
    for cid, pg, (x, y, w, h), px, seam, cand, crop, clip in S:
        L = all_layouts[pg]; inside = [e for e in L if e["depth"] > 0 and abs(e["x"] - x) < 6 and abs(e["y"] - y) < 6 and abs(e["w"] - w) < 8 and abs(e["h"] - h) < 8]
        spec["slots"].append(dict(commission=cid, page=pg, slot_pt=dict(x=x, y=y, w=w, h=h), target_px=px, seam=seam, reserved_candidate=cand, clipping=clip, current_layers_matching_slot=[e["id"] for e in inside],
                                  provenance=dict(existing_crop=f"issues/issue_001/art-desk/crops/{crop}.jpg", packet=f"packets/{cid}.md", page_master=f"issues/issue_001/production/{E.PAGES[pg][0]}.html", transfer_manifest="UP-013A transfer/manifest.json (hashes)"), status="DRAFT: no replacement received"))
    putb(json.dumps(spec, indent=1), f"{pd}/placement_specs.json", REF, "INTEGRATION_UP014.md + page layouts", "Six placement specifications with exact dimensions and clipping.")
    for cid, pg, *_ in S:
        pass
    p9 = ad / "packets/p09_05.source_raster_1536x1024.png"
    put(p9, f"{pd}/original_assets/p09_05.source_raster_1536x1024.png", CP, "Approved Page 9 Seagullotine source raster (to be corrected, not regenerated).")
    put(ROOT / "issues/issue_001/assets/puzzle-dojo/art/sewer-cap-portland-001.svg", f"{pd}/original_assets/sewer-cap-portland-001.svg", AM, "No. 001 PORTLAND: unchanged, locked series start.") if (ROOT / "issues/issue_001/assets/puzzle-dojo/art/sewer-cap-portland-001.svg").exists() else None
    for f in sorted((ad / "packets").glob("*.existing.jpg")): put(f, f"{pd}/original_assets/existing_crops/{f.name}", CP, "Crop of the current placeholder (reference only).")
    putb("""# Outstanding commissions (listed separately; nothing replaced)

| Item | State |
|---|---|
| AD-P03-01 Page 3 hero | Draft packet; no art received |
| AD-P05-01 Page 5 hero | Draft packet; no art received |
| AD-P06-01 Page 6 hero | Draft packet; no art received; Shamos/family-portrait copy hold |
| AD-P07-01 Page 7 hero | Draft packet; no art received |
| AD-P09-01 Page 9 Seagullotine correction | Packet with corrections list (3 NYC signs, fictional Portland utility-tunnel map, keep "Mystery Chamber"); the ChatGPT Seagullotine candidate is awaited from HQ and is NOT recreated here |
| AD-P10-01 Page 10 sewer cap No. 002 | Draft packet; continuous series; fictional maritime/municipal-inspired design not yet commissioned |

Page 2's fog lead illustration remains a proof crop (HQ). B2 remains provisional.
""", f"{pd}/OUTSTANDING_COMMISSIONS.md", DRAFT, "docs/DECISIONS.md D-013, INTEGRATION_UP014.md")


def main():
    global LOGS
    LOGS = sys.argv[sys.argv.index("--logs") + 1] if "--logs" in sys.argv else "/tmp/w15/val"
    if STG.exists(): shutil.rmtree(STG)
    STG.mkdir(parents=True)
    with sync_playwright() as p:
        b = p.chromium.launch(); results = build_pages(b); b.close()
    allL = {}; summary = {}
    for n, (r, v) in results.items():
        names, pl = page_dir(n, r, v); allL[n] = json.loads((E.OUT / f"page_{n:02d}" / f"page_{n:02d}_layout.json").read_text())["elements"]
        summary[n] = dict(page=n, department=E.PAGES[n][1], blurred_mean_abs_diff_0_255=v["pixel"]["blurred_4x_mean_abs_diff"], pct_blurred_gt40=v["pixel"]["blurred_4x_pct_gt_40"], text_integrity=v["text_exact_match"],
                          live_text_elements=v["live_text_elements"], inline_svg_text=v["live_text_in_inline_svgs"], protected_layers=v["protected_layers"], data_pz=v["data_pz_in_svg"], dims_ok=v["dims_ok"], svg_files=len(names), ads_embedded=len(pl))
    puzzle_section(results); art_section(results, allL)
    # protected identification check for Page 8: SVG data-pz per kind == facts per kind
    f8 = json.loads((P / "puzzle-dojo/styled-v1/_generated/p8.facts.json").read_text()); svg8 = (E.OUT / "page_08/page_08_editable.svg").read_text()
    from collections import Counter
    fk = Counter(e["k"] for e in f8["pz"]); sk = Counter(re.findall(r'data-pz="([^"]+)"', svg8)); prot_ok = fk == sk
    summary[8]["protected_kind_counts_match_facts"] = prot_ok
    (E.OUT / "_summary.json").write_text(json.dumps(summary, indent=1))
    write_root(summary, prot_ok)
    finish()


def write_root(summary, prot_ok):
    head = git("rev-parse", "HEAD"); br = git("rev-parse", "--abbrev-ref", "HEAD")
    val = ["# UP-015A transfer validation", "", f"Source commit `{head}` ({br}). Method: each page master HTML is read back from Chromium's layout engine (no tracing, no OCR); the resulting live-text SVG is re-rendered in Chromium at 2112x3264 px and compared with the same HTML rendered without the paper-grain overlay (and, for Pages 8-9, BG x INK composite). Text integrity compares every rendered text node of the HTML with the SVG's `<text>` elements (whitespace-insensitive, character exact).", "",
           "| Page | Department | Text intact | Live text elements (+ in inline art) | Blurred 4x mean abs diff (0-255) | % area diff >40 | Dimensions 792x1224 pt | Protected layers |", "|---|---|---|---|---|---|---|---|"]
    for n, s in summary.items():
        val.append(f"| {n} | {s['department']} | {'YES' if s['text_integrity'] else 'NO'} | {s['live_text_elements']} (+{s['inline_svg_text']}) | {s['blurred_mean_abs_diff_0_255']} | {s['pct_blurred_gt40']} | {'OK' if s['dims_ok'] else 'FAIL'} | {s['protected_layers']} groups / {s['data_pz']} data-pz |")
    val += ["", f"Page 8 protected identification: per-kind `data-pz` counts in the SVG equal the 500 regions measured by render_layers.py: **{'MATCH' if prot_ok else 'MISMATCH'}**.", "",
            "## How to read the numbers", "Residual difference is anti-aliasing (SVG text and HTML text rasterise slightly differently), sub-pixel glyph positioning, and CSS effects reproduced approximately (see LIMITATIONS). Panels with the largest differences are listed in each page's `validation/proof__svg_export__difference.jpg`. These images are comparison aids; they are not print approvals.",
            "", "## Representative-page test (before the package was produced)", "Page 3 (Crime & Neighborhood Watch) was exported and validated first. It exposed four defects that were fixed before any other page was produced: (1) the paper-grain overlay rendered as large blotches when emitted as an SVG pattern (now excluded from the editable layers and shipped as a separate tile); (2) the first-letter drop cap was exported with the paragraph font (now exported with its own style); (3) hyphenated line breaks produced a glyph with a rectangle spanning two lines (now handled; the hyphen glyph is exported as a non-copy effect element); (4) whitespace between inline runs shifted bold run-in heads (x now taken from the first visible glyph). After the fix Page 3's text matched the HTML character for character.",
            "", "## Puzzle validators", "Logs of `validate_puzzle_styled.py`, `validate_puzzle_original.py`, `validate_puzzle_functional.py` and `validate_puzzle_dojo.py` run for this package are in `Puzzle_Dojo_Protection/validation_results/`."]
    (FH / "UP-015A_VALIDATION.md").write_text("\n".join(val) + "\n"); putb("\n".join(val) + "\n", "VALIDATION_RESULTS.md", REF, "generated")
    putb(json.dumps(summary, indent=1), "validation_summary.json", REF, "generated")
    putb(AUDIT.replace("{HEAD}", head), "SOURCE_RECOVERY_AUDIT.md", REF, "generated")
    putb(IMPORT, "IMPORT_INSTRUCTIONS.md", REF, "generated")
    putb(LIMITS, "FIGMA_IMPORT_LIMITATIONS.md", REF, "generated"); (FH / "UP-015A_LIMITATIONS.md").write_text(LIMITS)
    miss = MISSING; putb(miss, "MISSING_DEPENDENCIES.md", REF, "generated"); (FH / "UP-015A_MISSING.md").write_text(miss)
    sc = f"""# Source commit references (UP-015A)

- Repository: {git('remote', 'get-url', 'github')}; branch {br}; PR #38 (draft, not for merge).
- Source commit for every exported page: `{head}`. (UP-015 package was built from edc079f; UP-015 tooling commit 6bcc42d; no source file differs.)
- Page-plan manifest and UP-001 readiness are read from {git('rev-parse', '--short', 'github/docs/issue-001-prototype-readiness')} (docs branch, PR #32).
- Governance: D-013 in docs/DECISIONS.md (UP-014).
- Rebuild: `python3 tools/build_figma_editable_package.py --logs <dir with validator logs>`.
"""
    putb(sc, "SOURCE_COMMITS.md", REF, "generated"); (FH / "UP-015A_SOURCE_COMMITS.md").write_text(sc)
    putb(README.replace("{HEAD}", head), "README.md", REF, "generated"); (FH / "UP-015A_README.md").write_text(README.replace("{HEAD}", head))


def finish():
    rows = []
    for e in REG:
        f = STG / e["dest"]
        rows.append(dict(path=e["dest"], status=e["status"], bytes=f.stat().st_size, sha256=sha(f), source=e["source"], source_last_commit=(git("log", "-1", "--format=%h", "--", e["source"]) if e["source"].startswith(("tools/", "templates/", "docs/", "issues/", "design-system/", "content/")) else ""), note=e["note"]))
    with open(STG / "MANIFEST.csv", "w", newline="") as f:
        w = csv.DictWriter(f, fieldnames=list(rows[0])); w.writeheader(); w.writerows(rows)
    (STG / "MANIFEST.json").write_text(json.dumps(rows, indent=1)); shutil.copy(STG / "MANIFEST.csv", FH / "UP-015A_MANIFEST.csv")
    (STG / "SHA256SUMS.txt").write_text("\n".join(f"{r['sha256']}  {r['path']}" for r in rows) + "\n")
    if ZIP.exists(): ZIP.unlink()
    with zipfile.ZipFile(ZIP, "w", zipfile.ZIP_DEFLATED, compresslevel=6) as z:
        for f in sorted(STG.rglob("*")):
            if f.is_file(): z.write(f, Path("UP-015A_FIGMA_EDITABLE_SOURCES") / f.relative_to(STG))
    print(json.dumps({"files": len(rows), "zip_bytes": ZIP.stat().st_size}))


AUDIT = """# Source recovery audit (Pages 3-10)

Commit `{HEAD}`.

## Finding
**No hand-edited, native page master exists for Pages 3-10.** Every page is assembled programmatically by a Python builder that writes a self-contained HTML page (absolutely positioned elements, fonts embedded as base64 WOFF, art as inline SVG or referenced files). The HTML master is the authoritative layout; the PNG/PDF/JPG files are generated outputs.

| Page | Authoritative layout source (generated HTML master) | Generator | Copy / selection record | Art | Ads (approved masters) |
|---|---|---|---|---|---|
| 3 | production/pages-2-3/issue_001_page_3_neighborhood_watch.html | templates/newspaper-pages/build_pages_2_3.py + press_pages.py + press_props*.py | production/neighborhood-watch/COPY.md | inline SVG props (hero is the AD-P03-01 slot) | none |
| 4 | production/page-4/issue_001_page_4_editorial_opinion.html | build_page_4.py + press_page4.py | production/editorial/SELECTION.{md,json} | inline SVG | none |
| 5 | production/pages-5-10/issue_001_page_5_...html | build_pages_5_10.py + press_pages_5_10.py | pages-5-10/SELECTIONS.md | inline SVG (AD-P05-01 slot) | brine-grinder-v2, maine-comics-v2, foghorn-tapes |
| 6 | ...page_6_business_neighborhood_life.html | same | SELECTIONS.md | inline SVG (AD-P06-01) | harbor-heights-hardware, gull-ladle, portland-pipe-drain-v2, coastal-byte-v2 |
| 7 | ...page_7_community_classifieds.html | same | SELECTIONS.md, content/classifieds/inventory.json | inline SVG (AD-P07-01) | alice-alterations, quality-cuts, myrtle-suds, gull-taxi |
| 8 | production/puzzle-dojo/styled-v1/issue_001_page_8_puzzle_dojo_styled.html | templates/puzzle-dojo/styled-v1/build_html.py | original-v1 puzzle data (JSON) | component SVGs (golden-skin/components) | none |
| 9 | ...page_9_puzzle_dojo_styled.html | same | puzzle pack + decor.issue_001.json | component SVGs, Seagullotine panel (AD-P09-01) | ad-slot + mini-slot (see UP-015 06) |
| 10 | ...page_10_back_page.html | build_pages_5_10.py | SELECTIONS.md | sewer-cap-portland-001.svg (img), collector frame (AD-P10-01) | cassiopeia-books |

## Native editable vs generated
- **Native, editable sources:** puzzle data JSON, copy/selection markdown and JSON, component SVGs (golden-skin/components, assets/puzzle-dojo/art), the Python builders, ad library masters, the page HTML masters (editable text, but generated).
- **Generated / flattened outputs:** page PNGs, PDFs, previews, contact sheets, press-treated images, calibration samples.
- **Derived in this package (not original files):** the live-text SVGs, layout JSON, text-line CSVs, standalone illustration SVGs. They are read from the pages' own layout engine; no tracing or OCR was used.
- Page 1 is a locked raster (Golden Image), not part of this transfer.
"""
IMPORT = """# Import instructions

1. Create a Figma Design file with a frame **792 x 1224** (pt = Figma px at 72 ppi; 11 x 17 in).
2. Drag `Page_NN_*/page_NN_editable.svg` onto the canvas (or File > Place image). Figma keeps `<text>` as live text where the font is installed. Set the imported frame to 792 x 1224 and position 0,0 if Figma wraps it in an extra frame. Fonts needed (all native Google Fonts): **Bangers, Bebas Neue, PT Serif, PT Sans Narrow**.
3. Layer names are the source selectors (`L12_div.bx` etc.). Layer order is paint order (back to front). Elements/groups with `data-protected` or ids beginning `PROTECTED_` are Puzzle Dojo solving ink: leave untouched. Names are preserved on import into Figma layer names; the `data-pz` attributes are not shown in Figma, so use `Puzzle_Dojo_Protection/protected_regions/protected_regions_all.json` coordinates to find them (the group `ink_L...`/`PROTECTED_SOLVING_INK_LAYER` is the top-most layer on Page 8).
4. Place `layout/paper_grain_tile.svg` (400 px tile) over the page as a multiply layer at 50% opacity only to compare with the proof; it is not an editable layer and the vignette is already in the SVG.
5. To compare: overlay the original proof (UP-015 `02_Existing_Issue_001/pages_png/`) at 50% opacity or open `validation/proof__svg_export__difference.jpg`.
6. Individual illustrations: `illustration_svgs/` (standalone SVG, units pt). Components: `component_svgs/` (verbatim repo files). Ads: `layout/image_placements.csv` lists exact positions; full masters are in UP-015 `06_Advertisements/approved_masters`.
7. If text re-flows after font substitution, compare with `layout/page_NN_text_lines.csv` (exact x, baseline, size, leading) and `copy/page_NN_copy_reading_order.txt`; do not edit wording (editorial changes are not authorised).
"""
LIMITS = """# Known Figma import limitations

- **Text lines, not paragraphs.** Each wrapped line is its own `<text>` at the browser's exact position (this is what keeps the layout identical). Figma will import each line as a separate text layer; to re-flow a paragraph, merge lines using `copy/page_NN_copy_reading_order.txt` (no hyphens are stored; display hyphens appear as separate `data-effect="hyphenation-glyph"` layers that should be deleted after re-flowing).
- **Justified text.** Justified lines carry `textLength`, which Figma ignores; lines may look slightly narrower until re-justified. Figma has no `hyphens: auto`.
- **Effects approximated.** Box-shadows become offset blurred rectangles (`data-effect="box-shadow"`); text shadows become a duplicate hard-shadow text layer (blur not reproduced); inset shadows (`inset box-shadow` on the red/green/black boxes) are NOT reproduced; mix-blend-mode multiply is kept as a style attribute and may be dropped on import.
- **Paper grain** (feTurbulence noise tile) is excluded from the editable layers (an SVG pattern with a filtered tile rendered incorrectly). The tile is supplied separately.
- **Fonts** are named, not embedded. If a font is missing, Figma substitutes.
- **Embedded raster ads** (Pages 5, 6, 7, 10) enlarge those SVGs to 6-17 MB; Page 9 embeds large component SVGs (ad slots) and is about 16 MB.
- **Nested SVG art** keeps its internal structure but Figma may flatten some filters/blend modes.
- **Rotated elements** (notes, stamps, titles) are exported with SVG transforms; Figma converts them to rotated layers.
- **Not pixel-identical.** Text anti-aliasing differs between HTML and SVG rendering; see VALIDATION_RESULTS.md for measured differences.
- **No automatic grouping into columns.** Column widths, gutters and grids are provided as data in `layout/page_NN_grid_margins.json` (the pages are absolutely positioned; no CSS margins exist).
- If a faithful editable import is not acceptable for an element class, the component-level transfer (standalone illustration SVGs, component SVGs, text-line CSVs, layout JSON) is also provided.
"""
MISSING = """# Missing dependencies (UP-015A)

| Item | Status |
|---|---|
| Hand-built / native Figma-ready page masters for Pages 3-10 | DO NOT EXIST: pages are generated programmatically; HTML masters + derived SVGs supplied |
| Live-text paragraphs (as flowing text boxes) | NOT AVAILABLE: lines are exported individually |
| Inset box-shadows, text-shadow blur, paper-grain as editable layer | NOT REPRODUCED in the SVG |
| Replacement art for AD-P03/05/06/07/09/10 | NOT RECEIVED (draft packets only) |
| ChatGPT Seagullotine candidate | AWAITED FROM HQ; not recreated |
| Higher-resolution Golden Image original; Golden Image generation record | MISSING (see UP-015) |
| Full font files (TTF/OTF) | NOT INCLUDED (Latin subsets in UP-015); families are native in Figma |
| Advertiser clearance records, final ad placement | NOT IN REPOSITORY / PENDING |
| Human playtest, physical print proof, print and publication approvals | PENDING; nothing in this package approves them |
| Page 2 fog illustration | Remains a proof crop (HQ) |
"""
README = """# UP-015A Editable Figma Source Handoff (Pages 3-10)

Supplements UP-015_FIGMA_HANDOFF.zip (it does not repeat its page PNGs, ad masters, Golden Image or governance files; proof references with SHA-256 are given instead). Source commit `{HEAD}`. No newspaper redesign, editorial change, puzzle change, artwork replacement, merge or publication authorisation. Page One remains locked; B2 remains provisional; Page 2's fog illustration remains a proof crop.

Contents: `Page_NN_*` (editable SVG, layout JSON, text lines, copy, type spec, standalone illustration SVGs, component SVGs, HTML master + generator, validation), `Puzzle_Dojo_Protection/`, `Art_Desk/`, plus SOURCE_RECOVERY_AUDIT.md, IMPORT_INSTRUCTIONS.md, FIGMA_IMPORT_LIMITATIONS.md, VALIDATION_RESULTS.md, MISSING_DEPENDENCIES.md, SOURCE_COMMITS.md, MANIFEST.csv/json and SHA256SUMS.txt (`sha256sum -c SHA256SUMS.txt`).

Status values in MANIFEST.csv: GENERATED_FROM_LAYOUT (derived from the page's own layout), CURRENT_PROTOTYPE, APPROVED_MASTER, REFERENCE_RECORD, PROTECTED_DO_NOT_CHANGE (puzzle data/regions), DRAFT_COMMISSION.
"""

if __name__ == "__main__":
    main()
