#!/usr/bin/env python3
"""UP-015: build UP-015_FIGMA_HANDOFF.zip from the exact preserved repository sources.

Read-only with respect to the repository: nothing under issues/, design-system/, templates/ or docs/ is modified.
Output (git-ignored): issues/issue_001/figma-handoff/_generated/UP-015_FIGMA_HANDOFF/ and ../UP-015_FIGMA_HANDOFF.zip
Tracked text records: issues/issue_001/figma-handoff/{README.md,MANIFEST.csv,SOURCE_COMMITS.md,MISSING.md}
Needs: Playwright/Chromium, pdftocairo, git. Run from anywhere."""
import csv, hashlib, json, re, shutil, subprocess, zipfile
from pathlib import Path
from PIL import Image
from playwright.sync_api import sync_playwright

ROOT = Path(__file__).resolve().parents[1]
FH = ROOT / "issues/issue_001/figma-handoff"
GEN = FH / "_generated"
STAGE = GEN / "UP-015_FIGMA_HANDOFF"
ZIP = GEN / "UP-015_FIGMA_HANDOFF.zip"
P = ROOT / "issues/issue_001/production"
DOCS_BRANCH = "github/docs/issue-001-prototype-readiness"

AM, CP, PC, REF, MISS, DRAFT = ("APPROVED_MASTER", "CURRENT_PROTOTYPE", "PROVISIONAL_CANDIDATE", "REFERENCE_RECORD", "MISSING", "DRAFT_COMMISSION")
ENTRIES = []   # dicts: dest, status, source, note


def git(*a):
    return subprocess.run(["git", *a], cwd=ROOT, capture_output=True, text=True).stdout.strip()


def sha(p):
    h = hashlib.sha256()
    with open(p, "rb") as f:
        for chunk in iter(lambda: f.read(1 << 20), b""):
            h.update(chunk)
    return h.hexdigest()


def put(src, dest, status, note="", gen=None):
    """Copy a repository file into the stage. gen = script that produced an untracked file."""
    src = Path(src); src = src if src.is_absolute() else ROOT / src
    d = STAGE / dest; d.parent.mkdir(parents=True, exist_ok=True)
    shutil.copy2(src, d)
    rel = str(src.relative_to(ROOT)) if str(src).startswith(str(ROOT)) else str(src)
    ENTRIES.append(dict(dest=dest, status=status, source=rel, note=note, gen=gen))


def put_bytes(data, dest, status, source, note=""):
    d = STAGE / dest; d.parent.mkdir(parents=True, exist_ok=True)
    d.write_bytes(data if isinstance(data, bytes) else data.encode())
    ENTRIES.append(dict(dest=dest, status=status, source=source, note=note, gen=source))


def put_tree(srcdir, destdir, status, note="", exclude=()):
    for f in sorted(Path(ROOT / srcdir).rglob("*")):
        if f.is_file() and not any(x in f.parts for x in exclude) and f.suffix != ".pyc":
            put(f, f"{destdir}/{f.relative_to(ROOT / srcdir)}", status, note)


PAGES = {
    2: ("pages-2-3", "issue_001_page_2_city_beat", "City Beat"),
    3: ("pages-2-3", "issue_001_page_3_neighborhood_watch", "Crime & Neighborhood Watch"),
    4: ("page-4", "issue_001_page_4_editorial_opinion", "Editorial & Opinion"),
    5: ("pages-5-10", "issue_001_page_5_arts_music_entertainment", "Arts, Music & Entertainment"),
    6: ("pages-5-10", "issue_001_page_6_business_neighborhood_life", "Business & Neighborhood Life"),
    7: ("pages-5-10", "issue_001_page_7_community_classifieds", "Community & Classifieds"),
    8: ("puzzle-dojo/styled-v1", "issue_001_page_8_puzzle_dojo_styled", "Puzzle Dojo (styled)"),
    9: ("puzzle-dojo/styled-v1", "issue_001_page_9_puzzle_dojo_styled", "Puzzle Dojo (styled)"),
    10: ("pages-5-10", "issue_001_page_10_back_page", "Back Page: Sewer Cap & Community Features"),
}


def png_of(n):
    d, stem, _ = PAGES[n]
    for c in (P / d / f"{stem}.png", P / d / "_generated" / f"{stem}.png"):
        if c.exists():
            return c
    raise FileNotFoundError(stem)


def html_of(n):
    d, stem, _ = PAGES[n]
    return P / d / f"{stem}.html"


JS_EL = """() => {
 const pt=.75, pg=document.querySelector('.page'); const pr=pg.getBoundingClientRect(); const out=[];
 const skip=new Set(['style','script','defs','path','g','rect','circle','line','polygon','ellipse','text','tspan','use','filter','lineargradient','radialgradient','stop','clippath','mask','pattern','polyline','fegaussianblur']);
 pg.querySelectorAll('*').forEach(e=>{
  const t=e.tagName.toLowerCase(); if(skip.has(t)) return; if(e.closest('svg') && t!=='svg') return;
  const r=e.getBoundingClientRect(); if(r.width<1||r.height<1) return;
  const cs=getComputedStyle(e);
  const own=[...e.childNodes].filter(n=>n.nodeType===3).map(n=>n.textContent).join('').replace(/\\s+/g,' ').trim();
  out.push({i:out.length,tag:t,cls:(e.getAttribute('class')||'').slice(0,80),id:e.id||'',
   x:+((r.x-pr.x)*pt).toFixed(2),y:+((r.y-pr.y)*pt).toFixed(2),w:+(r.width*pt).toFixed(2),h:+(r.height*pt).toFixed(2),text:own.slice(0,400),
   font:own?{family:cs.fontFamily.split(',')[0].replace(/["']/g,''),size_pt:+(parseFloat(cs.fontSize)*pt).toFixed(2),weight:cs.fontWeight,style:cs.fontStyle,color:cs.color,
        line_height_pt:cs.lineHeight==='normal'?'normal':+(parseFloat(cs.lineHeight)*pt).toFixed(2),letter_spacing:cs.letterSpacing,align:cs.textAlign,transform:cs.textTransform}:null,
   bg:cs.backgroundColor!=='rgba(0, 0, 0, 0)'?cs.backgroundColor:'',border:cs.borderTopWidth!=='0px'?cs.borderTopWidth+' '+cs.borderTopStyle+' '+cs.borderTopColor:'',
   position:cs.position,z:cs.zIndex,src:(e.getAttribute('src')||'').slice(0,120)});
 });
 return out; }"""


def scan_pages():
    res = {}
    with sync_playwright() as p:
        b = p.chromium.launch()
        for n in PAGES:
            pg = b.new_page(viewport={"width": 1056, "height": 1632}, device_scale_factor=2)
            pg.goto(html_of(n).resolve().as_uri()); pg.wait_for_timeout(800)
            els = pg.evaluate(JS_EL)
            svgs = pg.evaluate("""()=>[...document.querySelectorAll('.page svg')].filter(s=>!s.parentElement.closest('svg')).map(s=>{const r=s.getBoundingClientRect();const pr=document.querySelector('.page').getBoundingClientRect();
                 return {x:(r.x-pr.x)*.75,y:(r.y-pr.y)*.75,w:r.width*.75,h:r.height*.75,html:s.outerHTML,ext:/url\\(#|<use|href="#/.test(s.outerHTML)}})""")
            css = pg.evaluate("""()=>[...document.querySelectorAll('style')].map(s=>s.textContent).join('\\n')""")
            pg.close()
            res[n] = dict(els=els, svgs=svgs, css=css)
        b.close()
    return res


def margins(els):
    boxes = [e for e in els if not (e["w"] > 780 and e["h"] > 1200) and e["tag"] != "html"]
    boxes = [e for e in boxes if e["w"] > 12 and e["h"] > 8]
    if not boxes:
        return None
    x0 = min(e["x"] for e in boxes); y0 = min(e["y"] for e in boxes)
    x1 = max(e["x"] + e["w"] for e in boxes); y1 = max(e["y"] + e["h"] for e in boxes)
    return dict(left=round(x0, 1), top=round(y0, 1), right=round(792 - x1, 1), bottom=round(1224 - y1, 1))


def main():
    if STAGE.exists():
        shutil.rmtree(STAGE)
    STAGE.mkdir(parents=True)
    head = git("rev-parse", "HEAD")
    scanned = scan_pages()

    # ---------------------------------------------------------------- 01 Golden Image
    g = "design-system/references/the-underground-press-golden-image.png"
    put(g, "01_Golden_Image/the-underground-press-golden-image.png", AM, "LOCKED MASTER. Never edit, regenerate, recolor, reconstruct or replace.")
    gi = Image.open(ROOT / g)
    first = git("log", "--format=%h|%an|%ad|%s", "--date=short", "--", g).splitlines()[-1]
    put_bytes(f"""# Golden Image (Page One), LOCKED MASTER

**Designation: LOCKED MASTER. Page One is the visual authority for The Underground Press. Do not edit, regenerate, recolor, reconstruct, crop-and-reuse or replace it.** Its illustrations are authority for reproduction quality (paper, ink, edge wear), not necessarily for the composition of every illustration. It is reference art: none of its content (including its New York-style masthead line and ad copy) is a production asset.

| Property | Value |
|---|---|
| File | the-underground-press-golden-image.png (SHA-256 in MANIFEST.csv) |
| Pixel size | {gi.width} x {gi.height} px, {gi.mode}, no embedded DPI metadata |
| Aspect ratio | 2:3 (0.667). The production page is 11 x 17 in (792 x 1224 pt, 0.647), so the two differ by about 3%: the Golden Image is not an exact 11 x 17 export |
| Physical size | Not recorded in the file. If scaled to 11 in wide it is about 93 ppi; the repository holds NO higher-resolution original |
| Repository path | {g} |
| First commit | {first} |
| Provenance | Established as the visual authority by commit {first.split('|')[0]} ("Establish visual Golden Image"). The repository does not record the tool or prompt that originally produced the image; HQ holds that record |
| Where measured | Press-treatment targets (paper RGB, grain, ink floor) come from templates/newspaper-pages/analyze_golden.py run on this exact file (see 03_Press_Calibration) |
""", "01_Golden_Image/GOLDEN_IMAGE.md", REF, "generated from file metadata + git log")

    # ---------------------------------------------------------------- 02 Existing Issue 001
    put(g, "02_Existing_Issue_001/pages_png/p01_front_page_golden_image_1024x1536.png", AM, "Page One IS the Golden Image, supplied at native 1024x1536 (not upscaled).")
    for n, (d, stem, dept) in PAGES.items():
        put(png_of(n), f"02_Existing_Issue_001/pages_png/p{n:02d}_{stem.split('_', 3)[3]}_2112x3264.png", CP,
            f"Page {n} {dept}: current prototype render, 2112x3264 px (192 dpi at 11x17 in).", gen=None if png_of(n).parent.name != "_generated" else "regenerable build output")
    put(P / "puzzle-dojo/styled-v1/_generated/issue_001_complete_proof_up012a.pdf", "02_Existing_Issue_001/UP-012A_complete_10_page_proof.pdf", CP,
        "UP-012A ten-page proof (Page 1 = Golden Image resampled to 2112x3264; pages 2-10 current prototypes). Untracked build output regenerated in UP-012A from the sources preserved at 0ebbaa9.", gen="UP-012A proof assembly")
    put(P / "puzzle-dojo/styled-v1/issue_001_complete_proof_up011.contact_sheet.jpg", "02_Existing_Issue_001/contact_sheet_10_pages.jpg", CP, "Complete contact sheet (5x2), as built for UP-012A.")
    for n in PAGES:
        put(html_of(n), f"02_Existing_Issue_001/page_html_masters/{html_of(n).name}", CP, "Self-contained HTML master (fonts embedded as base64).")
    m = json.loads(git("show", f"{DOCS_BRANCH}:issues/issue_001/production/issue_001_manifest.json"))
    put_bytes(json.dumps(m, indent=1), "02_Existing_Issue_001/issue_001_manifest_UP-001.json", REF, f"{DOCS_BRANCH}@{git('rev-parse', DOCS_BRANCH)[:7]}:issues/issue_001/production/issue_001_manifest.json", "Page plan and per-page source status (PR #32, not merged into this branch).")
    rows = ["# Page assignments and editorial hierarchy (Issue 001)\n",
            f"Page plan (HQ UP-002): {m['page_plan_source']}\n",
            "Hierarchy below is measured from the current HTML masters (largest type first); status columns come from the UP-001 manifest. Page 1 is the Golden Image (raster only).\n",
            "| Page | Department | Manifest status | Largest type on page (pt, family, text) |", "|---|---|---|---|"]
    mp = {str(p["page"]): p for p in m["pages"]}
    rows.append(f"| 1 | Front Page | {mp['1']['status']} | raster only (Golden Image) |")
    for n, (d, stem, dept) in PAGES.items():
        key = "8-9" if n in (8, 9) else str(n)
        txt = [e for e in scanned[n]["els"] if e["font"] and e["text"]]
        top = sorted(txt, key=lambda e: -e["font"]["size_pt"])[:4]
        desc = "; ".join(f"{e['font']['size_pt']} {e['font']['family']}: {e['text'][:48]}" for e in top)
        rows.append(f"| {n} | {dept} | {mp[key]['status']} | {desc} |")
    rows.append("\n## Dimensions and margins\nAll pages: 792 x 1224 pt (11 x 17 in), HTML at 1056 x 1632 CSS px, rendered at device scale 2 = 2112 x 3264 px. No page defines a CSS margin: layout is absolute within the page. Content margins below are measured (union of non-background elements) and are NOT a specified safe area.\n")
    rows.append("| Page | left pt | top pt | right pt | bottom pt |\n|---|---|---|---|---|")
    mj = {}
    for n in PAGES:
        mg = margins(scanned[n]["els"]); mj[n] = mg
        rows.append(f"| {n} | {mg['left']} | {mg['top']} | {mg['right']} | {mg['bottom']} |" if mg else f"| {n} | n/a | | | |")
    put_bytes("\n".join(rows) + "\n", "02_Existing_Issue_001/PAGE_ASSIGNMENTS_HIERARCHY_DIMENSIONS.md", REF, "generated by tools/build_figma_handoff.py from page HTML + UP-001 manifest")
    put_bytes(json.dumps({"page_size_pt": [792, 1224], "px_render": [2112, 3264], "measured_content_margins_pt": mj}, indent=1), "02_Existing_Issue_001/page_dimensions_margins.json", REF, "generated")

    # ---------------------------------------------------------------- 03 Press Calibration
    cal = "issues/issue_001/production/calibration/up-012"
    for f in ("full_page_comparison.jpg", "detail_paper.jpg", "detail_typography_body.jpg", "detail_typography_headline.jpg", "detail_illustration.jpg"):
        put(f"{cal}/{f}", f"03_Press_Calibration/{f}", PC, "Panels: Golden | A current | B restrained | B2 revised (PROVISIONAL) | C stronger, identical 1009 px width.")
    for f in ("measurements.json", "patch_measurements.json", "CALIBRATION_GATE.md", "dilation_reproduction.log"):
        put(f"{cal}/{f}", f"03_Press_Calibration/{f}", PC if f != "dilation_reproduction.log" else REF, "")
    for f in ("page2_A_current.png",):
        pass
    put_bytes("Full-resolution treated Page 2 samples (B restrained, B2 revised, C stronger; ~12 MB each) are untracked build output and are omitted for size. Regenerate with: python3 templates/newspaper-pages/calibration_gate.py. The comparison JPGs in this folder are the supplied reference.\n", "03_Press_Calibration/FULL_RES_SAMPLES_NOT_INCLUDED.txt", REF, "pointer")
    sys_path = str(ROOT / "templates/newspaper-pages")
    import sys; sys.path.insert(0, sys_path)
    import press_treatment as PT
    put_bytes(json.dumps({"profiles": PT.PROFILES, "golden_targets": PT.GOLDEN, "note": "restrained_b2 is the UP-013 Revised B (B2). Provisional: HQ D-013 'preferred, not visually accepted'. No whole-issue propagation until an editor accepts it."}, indent=1, default=str),
              "03_Press_Calibration/treatment_specifications.json", PC, "templates/newspaper-pages/press_treatment.py PROFILES", "dump of PROFILES")
    put("templates/newspaper-pages/press_treatment.py", "03_Press_Calibration/source/press_treatment.py", REF, "Treatment source (raster post-process).")
    put("templates/newspaper-pages/calibration_gate.py", "03_Press_Calibration/source/calibration_gate.py", REF, "")
    put("templates/newspaper-pages/PRESS_TREATMENT_CHECKPOINT.md", "03_Press_Calibration/PRESS_TREATMENT_CHECKPOINT.md", REF, "")
    put_bytes("""# B2 (`restrained_b2`) is PROVISIONAL

HQ D-013: "B2 preferred, not visually accepted." Treat B2 as the working direction for the revised Page 2 candidate only. It is not an approved press standard. Do not apply it to other pages and do not treat any of these comparison images as an approval. The Golden Image remains the authority. Numerical closeness to the Golden measurements is not visual approval.
""", "03_Press_Calibration/B2_IS_PROVISIONAL.md", PC, "statement from docs/DECISIONS.md D-013")

    # ---------------------------------------------------------------- 04 Editable Page 2
    s2 = scanned[2]
    e2 = "04_Editable_Page2"
    put(html_of(2), f"{e2}/source/issue_001_page_2_city_beat.html", CP, "THE Page 2 production master (self-contained, fonts embedded). Edit this, not the PNG.")
    put(P / "pages-2-3/issue_001_page_2_city_beat.fit.json", f"{e2}/source/issue_001_page_2_city_beat.fit.json", CP, "Text-fit audit from the builder.")
    put(P / "pages-2-3/issue_001_page_2_city_beat.pdf", f"{e2}/render/page2_vector.pdf", CP, "Vector PDF (text as text, embedded subset fonts).")
    put(png_of(2), f"{e2}/render/page2_2112x3264.png", CP, "Current render, no press treatment.")
    put(ROOT / "issues/issue_001/assets/art-style-studies/city-beat-fog-lead-study-v1.png", f"{e2}/assets/city-beat-fog-lead-study-v1.png", CP, "Original lead illustration (raster, the only external image on Page 2). Preserved for calibration per HQ.")
    for f in ("templates/newspaper-pages/press_pages.py", "templates/newspaper-pages/build_pages_2_3.py", "templates/newspaper-pages/press_props.py", "templates/newspaper-pages/press_props2.py"):
        put(f, f"{e2}/builder_source/{Path(f).name}", REF, "Python builder that generates the HTML master.")
    put(P / "city-beat/COPY.md", f"{e2}/copy/COPY.md", CP, "Page 2 article copy as built. Manifest status PARTIAL; copy is HQ 'provisionally accepted' (UP-004), not publication-approved.")
    put_bytes(json.dumps(s2["els"], indent=1), f"{e2}/layout/page2_elements.json", CP, "tools/build_figma_handoff.py (Playwright DOM read-back)", "Every placed element: bbox in pt from page top-left, text, font family/size/weight/colour/leading/tracking, fills, borders.")
    csvp = STAGE / e2 / "layout/page2_text_blocks.csv"
    csvp.parent.mkdir(parents=True, exist_ok=True)
    with open(csvp, "w", newline="") as f:
        w = csv.writer(f); w.writerow(["x_pt", "y_pt", "w_pt", "h_pt", "family", "size_pt", "weight", "style", "color", "leading_pt", "tracking", "align", "text"])
        for e in s2["els"]:
            if e["font"] and e["text"]:
                ft = e["font"]; w.writerow([e["x"], e["y"], e["w"], e["h"], ft["family"], ft["size_pt"], ft["weight"], ft["style"], ft["color"], ft["line_height_pt"], ft["letter_spacing"], ft["align"], e["text"]])
    ENTRIES.append(dict(dest=f"{e2}/layout/page2_text_blocks.csv", status=CP, source="generated", note="Text blocks with exact placement and type specs.", gen="build_figma_handoff.py"))
    css = re.sub(r"@font-face\{[^}]*\}", "", s2["css"])
    put_bytes(css, f"{e2}/layout/page2_styles_without_fontfaces.css", CP, "extracted from HTML master", "All page CSS with the base64 font blobs removed.")
    # SVG icons
    for i, sv in enumerate(s2["svgs"]):
        h = sv["html"]
        if "xmlns" not in h.split(">")[0]:
            h = h.replace("<svg", '<svg xmlns="http://www.w3.org/2000/svg"', 1)
        put_bytes(h, f"{e2}/svg_assets/p2_inline_svg_{i:02d}_x{sv['x']:.0f}_y{sv['y']:.0f}_{sv['w']:.0f}x{sv['h']:.0f}pt.svg", CP, "inline <svg> in page2 html", f"Standalone editable vector. External references: {sv['ext']}.")
    # vector-converted full page
    tmp = GEN / "_tmp_page2"; tmp.mkdir(parents=True, exist_ok=True)
    subprocess.run(["pdftocairo", "-svg", str(P / "pages-2-3/issue_001_page_2_city_beat.pdf"), str(tmp / "page2.svg")], check=True)
    put(tmp / "page2.svg", f"{e2}/render/page2_from_pdf.svg", CP, "Full-page vector via pdftocairo from the vector PDF. Text is converted to glyph outlines (not live text) and filters/blends may be flattened; it is a Figma-importable convenience, NOT pixel-identical to the HTML master.", gen="pdftocairo -svg")
    fdir = ROOT / "templates/puzzle-dojo/golden-skin/fonts"
    for f in sorted(fdir.iterdir()):
        put(f, f"{e2}/fonts/{f.name}", REF, "Latin subset used by the page builders (git-ignored build output; regenerable via templates/newspaper-pages/fetch_fonts.py). OFL licence text beside it.")
    fam = {}
    for e in s2["els"]:
        if e["font"]:
            k = (e["font"]["family"], e["font"]["weight"], e["font"]["style"], e["font"]["size_pt"]); fam[k] = fam.get(k, 0) + 1
    tl = ["# Page 2 typography specification\n",
          "Families are all SIL OFL Google Fonts, installed by default in Figma: **Bangers, Bebas Neue, PT Serif (Regular/Bold/Italic), PT Sans Narrow (Regular/Bold)**. The WOFF files in `fonts/` are Latin SUBSETS of the sources, intended for rendering fidelity checks; for design work use the full Google Fonts families.\n",
          "Page colours (CSS): paper #e9d9ab, ink #171812 (Puzzle Dojo pages use #0b0b08), press red #8c2118, green #1f4d36, mustard #d9a441, box cream #f2e6c0.\n",
          "Type styles actually used on Page 2 (family, weight, style, size pt: count of text blocks):\n"]
    for k, v in sorted(fam.items(), key=lambda kv: (-kv[0][3], kv[0][0])):
        tl.append(f"- {k[0]} {k[1]} {k[2]} {k[3]} pt: {v}")
    put_bytes("\n".join(tl) + "\n", f"{e2}/fonts/TYPOGRAPHY_SPEC.md", REF, "generated from DOM read-back")
    put_bytes("Page 2 contains NO advertisements: its only external image is the fog lead study; the 11 other pictures are inline SVG icons and rules (see svg_assets/). Page 2 ad inventory: none.\n", f"{e2}/ADS_ON_PAGE_2.txt", REF, "verified from DOM read-back")

    # ---------------------------------------------------------------- 05 Art Desk
    ad = ROOT / "issues/issue_001/art-desk"
    for f in sorted(ad.rglob("*")):
        if f.is_file() and "_generated" not in f.parts:
            rel = f.relative_to(ad)
            st = DRAFT if "packets" in rel.parts or "transfer" in rel.parts else (CP if rel.name.endswith(".jpg") or rel.name == "scan.json" else REF)
            put(f, f"05_Art_Desk/{rel}", st, "Commission packets are DRAFT briefs; nothing is commissioned or approved." if st == DRAFT else "")
    put(P / "UP-012A_RETURN_REPORT.md", "05_Art_Desk/UP-012A_RETURN_REPORT.md", REF, "")
    put(P / "UP-013A_RETURN_REPORT.md", "05_Art_Desk/UP-013A_RETURN_REPORT.md", REF, "")

    # ---------------------------------------------------------------- 06 Advertisements
    al = ROOT / "design-system/ad-library"
    for f in sorted((al / "approved").glob("*.png")):
        put(f, f"06_Advertisements/approved_masters/{f.name}", AM, "Approved advertisement master. Never silently replace; protect pixels in press treatment.")
    for f in sorted((al / "approved_v2").glob("*")):
        put(f, f"06_Advertisements/approved_v2/{f.name}", AM, "approved_v2 folder as stored in the ad library; check ad_library.json for which ads each version applies to.")
    for f in sorted((al / "approved_sheets").glob("*")):
        put(f, f"06_Advertisements/approved_sheets/{f.name}", AM, "Approved contact sheet.")
    for f in ("ad_library.json", "README.md", "PRINT_RESOLUTION.md"):
        put(al / f, f"06_Advertisements/records/{f}", REF, "Approval / provenance / print records.")
    for sub in ("handoff_2026-11-02", "handoff_2026-11-02_five_new"):
        for f in sorted((al / sub).glob("*")):
            put(f, f"06_Advertisements/records/{sub}/{f.name}", REF, "Approval and handoff record.")
    put("templates/puzzle-dojo/golden-skin/ad_assignments.issue_001.json", "06_Advertisements/placement/ad_assignments.issue_001.json", CP, "Page 9 slot assignments (editorial placement still pending).")
    for f in ("ad-slot.svg", "mini-slot.svg"):
        put(f"templates/puzzle-dojo/golden-skin/components/{f}", f"06_Advertisements/placement/{f}", CP, "Editable slot frame (SVG) used on Page 9.")
    put("templates/puzzle-dojo/styled-v1/compose_press.py", "06_Advertisements/placement/compose_press.py", REF, "PROTECT9 rects in this file give the exact protected ad pixels on Page 9 ((22,102,476,280) and (510,676,260,248) pt).")
    for f in ("content/classifieds/inventory.json",):
        put(f, f"06_Advertisements/classifieds/{Path(f).name}", REF, "Classified inventory (ids, copy, status) incl. CLS-016.")
    cs = ROOT / "issues/issue_001/art-desk/crops"
    for n, nm in ((7, "page7_community_classifieds"), (9, "page9_ad_and_coupon_slots")):
        im = Image.open(png_of(n)).convert("RGB"); im.thumbnail((1056, 1632)); tp = GEN / f"_tmp_{nm}.jpg"; im.save(tp, quality=90)
        put(tp, f"06_Advertisements/existing_designs/{nm}_preview_1056w.jpg", CP, f"Preview only; full-resolution page is 02_Existing_Issue_001/pages_png (page {n}).", gen="downsized from page PNG")
    put("design-system/ad-library/approved/deez-bait-coupon.png", "06_Advertisements/existing_designs/deez-bait-coupon_master.png", AM, "Coupon master.")
    put_bytes("Approval source of truth: design-system/ad-library/ad_library.json and the handoff_2026-11-02* folders (records/). Ad placement on Page 9 (crust-bucket large; tonys-donuts and deez-bait-coupon mini) is NOT final; editorial placement decision is pending. Rights/clearance of each ad's depicted business is not recorded in the repository.\n", "06_Advertisements/APPROVAL_NOTE.txt", REF, "generated")

    # ---------------------------------------------------------------- 07 Puzzle Dojo
    sv = P / "puzzle-dojo/styled-v1"
    for n in (8, 9):
        put_bytes(f"Full-resolution Page {n} PNG (validator 38/38, not approved) is stored once at 02_Existing_Issue_001/pages_png/ to avoid duplication.\n", f"07_Puzzle_Dojo/styled_pages/p{n}_FULL_RES_POINTER.txt", REF, "pointer")
        put(sv / f"issue_001_page_{n}_puzzle_dojo_styled.preview.jpg", f"07_Puzzle_Dojo/styled_pages/p{n}_preview.jpg", CP, "")
        put(sv / f"issue_001_page_{n}_puzzle_dojo_styled.html", f"07_Puzzle_Dojo/styled_pages/p{n}_html_master.html", CP, "HTML master (ink elements carry data-pz).")
        put(sv / "_generated" / f"issue_001_page_{n}_puzzle_dojo_styled.pdf", f"07_Puzzle_Dojo/styled_pages/p{n}_styled.pdf", CP, "Raster PDF, 11x17.")
    put(sv / "_generated/issue_001_pages_8_9_puzzle_dojo_styled_11x17.pdf", "07_Puzzle_Dojo/styled_pages/pages_8_9_11x17.pdf", CP, "")
    for f in ("functional_vs_styled_page8.jpg", "README.md"):
        put(sv / f, f"07_Puzzle_Dojo/styled_pages/{f}", CP if f.endswith("jpg") else REF, "")
    put(sv / "_generated/p8.facts.json", "07_Puzzle_Dojo/protected_regions/p8.facts.json", CP, "Raw DOM facts: every solving-ink element box (pt).", gen="render_layers.py")
    put(sv / "_generated/p9.facts.json", "07_Puzzle_Dojo/protected_regions/p9.facts.json", CP, "", gen="render_layers.py")
    f8 = json.loads((sv / "_generated/p8.facts.json").read_text())
    kinds = {}
    for e in f8["pz"]:
        kinds.setdefault(e["k"], []).append(e["box"])
    spec = {"units": "pt, origin top-left of the 792x1224 page", "page": 8,
            "rule": "Every box listed is a PROTECTED SOLVING REGION (solving ink: letters, clues, numbers, instructions, grids, puzzle boundaries). Texture, decoration, props, shadows, color overlays, resizing or re-flow must not touch, cover, move or alter these regions.",
            "legibility_gates_pt": {"crossword_cell_min": 20, "crossword_number_min": 5.5, "clue_text_min": 7.5, "word_search_cell_min": 11.5, "word_search_letter_min": 8, "cipher_text_min": 14, "instruction_min": 9},
            "achieved": {"crossword_cell": 28, "crossword_number": 7.6, "clue": 8.72, "sudoku_cell": 24, "sudoku_digit": 18, "word_search_cell": 21, "word_search_letter": 14.5, "cipher_text": 20, "instruction": 10, "wheel_letters": 18},
            "regions_by_kind": {k: {"count": len(v), "boxes": v} for k, v in kinds.items()},
            "page9": "Page 9 carries no solving ink; its protected items are the approved ad pixels: (22,102,476,280) and (510,676,260,248) pt."}
    put_bytes(json.dumps(spec, indent=1), "07_Puzzle_Dojo/protected_regions/protected_solving_regions_page8.json", CP, "tools/build_figma_handoff.py from p8.facts.json", "Derived specification.")
    oroot = P / "puzzle-dojo/original-v1"
    for f in sorted(oroot.glob("*")):
        if f.is_file():
            put(f, f"07_Puzzle_Dojo/functional_originals/original-v1/{f.name}", CP, "Functional puzzle pack (four original puzzles); validated by UP-009 gates; human playtest pending.")
    for f in sorted((ROOT / "issues/issue_001/assets/puzzle-dojo/original-v1/data").glob("*")):
        put(f, f"07_Puzzle_Dojo/functional_originals/original-v1/data/{f.name}", CP, "Puzzle data = the solutions. Do not change.")
    fo = P / "puzzle-dojo/functional-v1"
    for f in sorted(fo.glob("*")):
        if f.is_file():
            put(f, f"07_Puzzle_Dojo/functional_originals/functional-v1_historical/{f.name}", CP, "Historical functional recovery edition (retired master; do not modify).")
    put("issues/issue_001/assets/puzzle-dojo/functional-v1/data/clue_corrections.json", "07_Puzzle_Dojo/functional_originals/functional-v1_historical/clue_corrections_overlay.json", CP, "Historical clue-correction overlay (preserved, per D-013).")
    for f in sorted((ROOT / "templates/puzzle-dojo/golden-skin/components").glob("*.svg")):
        put(f, f"07_Puzzle_Dojo/svg_components/{f.name}", CP, "Editable SVG component (Golden-skin).")
    put_bytes("""# Puzzle Dojo: NO FUNCTIONAL CHANGES

Figma work on Pages 8-9 may restyle ONLY the non-solving layers (paper, panels, banners, props, decorative art, advertisements). It must not:
- change, move, resize, re-flow, re-letter or recolor any puzzle geometry, grid cell, number, clue, instruction, ciphertext, decode line, wheel letter, word list or solution;
- obscure any solving-region box in `protected_regions/` with texture, shadows, props or overlays;
- reduce any legibility gate (crossword cell >= 20 pt, crossword number >= 5.5 pt, clue >= 7.5 pt, word-search cell >= 11.5 pt and letters >= 8 pt, cipher text >= 14 pt, instruction >= 9 pt);
- alter puzzle data (`functional_originals/original-v1/data/*.json`), answer keys or the Pizza Cipher (shift 3, THE GREEN LAMP).
Mechanics are frozen pending human playtest evidence (HQ UP-012). Any Figma output touching Pages 8-9 must be re-validated with `python3 tools/validate_puzzle_styled.py` and the UP-009 original validator before it is accepted. The styled pages are candidates; formal playtest sign-off, print approval and publication approval are all still pending.
""", "07_Puzzle_Dojo/NO_FUNCTIONAL_CHANGES.md", REF, "HQ UP-011/UP-012 constraints")
    put(ROOT / "tools/validate_puzzle_styled.py", "07_Puzzle_Dojo/validators/validate_puzzle_styled.py", REF, "38-check validator for the styled pages.")
    put(ROOT / "tools/validate_puzzle_original.py", "07_Puzzle_Dojo/validators/validate_puzzle_original.py", REF, "Independent solution validator for the original puzzles.")

    # ---------------------------------------------------------------- 08 Governance
    gv = "08_Governance"
    put(P / "UP-014_RETURN_REPORT.md", f"{gv}/UP-014_RETURN_REPORT.md", REF, "")
    put("docs/DECISIONS.md", f"{gv}/DECISIONS_incl_D-013.md", REF, "Full decision log; D-013 is the UP-014 editorial closure.")
    for f in ("docs/EDITORIAL_REAL_WORLD_POLICY.md", "docs/CANON.md", "docs/NEWSROOM_CHARTER.md", "docs/STYLE_BIBLE.md", "docs/PUZZLE_ACCEPTANCE_GATES.md", "docs/EDITORIAL_PHILOSOPHY.md"):
        put(f, f"{gv}/{Path(f).name}", REF, "")
    put("issues/issue_001/art-desk/INTEGRATION_UP014.md", f"{gv}/INTEGRATION_UP014_artwork_integration_requirements.md", REF, "Artwork integration register (slots, seams, gate).")
    put("issues/issue_001/art-desk/EDITORIAL_VERIFICATION.md", f"{gv}/EDITORIAL_VERIFICATION.md", REF, "")
    put("design-system/README.md", f"{gv}/design-system_README.md", REF, "")
    put("design-system/ad-library/PRINT_RESOLUTION.md", f"{gv}/PRINT_RESOLUTION.md", REF, "Print production requirement for artwork.")
    for f in sorted((ROOT / "design-system/tokens").glob("*")):
        if f.is_file():
            put(f, f"{gv}/design_tokens/{f.name}", REF, "Design tokens.")
    put_bytes(git("show", f"{DOCS_BRANCH}:issues/issue_001/production/PROTOTYPE_READINESS.md"), f"{gv}/PROTOTYPE_READINESS_UP-001.md", REF, f"{DOCS_BRANCH}@{git('rev-parse', '--short', DOCS_BRANCH)}:issues/issue_001/production/PROTOTYPE_READINESS.md", "UP-001 readiness audit (PR #32 branch; not on this branch).")

    # ---------------------------------------------------------------- root documents
    (FH).mkdir(parents=True, exist_ok=True)
    write_root(head)
    # manifest
    rows = []
    for e in ENTRIES:
        f = STAGE / e["dest"]
        rows.append(dict(path=e["dest"], status=e["status"], bytes=f.stat().st_size, sha256=sha(f), source=e["source"],
                         source_last_commit=(git("log", "-1", "--format=%h", "--", e["source"]) if e["source"] and not e.get("gen") and (ROOT / e["source"]).exists() else ""),
                         generated_by=e.get("gen") or "", note=e["note"]))
    with open(STAGE / "MANIFEST.csv", "w", newline="") as f:
        w = csv.DictWriter(f, fieldnames=list(rows[0])); w.writeheader(); w.writerows(rows)
    (STAGE / "MANIFEST.json").write_text(json.dumps(rows, indent=1))
    shutil.copy(STAGE / "MANIFEST.csv", FH / "MANIFEST.csv")
    # checksums file
    lines = [f"{r['sha256']}  {r['path']}" for r in rows]
    (STAGE / "SHA256SUMS.txt").write_text("\n".join(lines) + "\n")
    # zip
    if ZIP.exists():
        ZIP.unlink()
    with zipfile.ZipFile(ZIP, "w", zipfile.ZIP_DEFLATED, compresslevel=6) as z:
        for f in sorted(STAGE.rglob("*")):
            if f.is_file():
                z.write(f, Path("UP-015_FIGMA_HANDOFF") / f.relative_to(STAGE))
    print(json.dumps({"files": len(rows), "zip_bytes": ZIP.stat().st_size, "by_status": {s: sum(1 for r in rows if r['status'] == s) for s in {r['status'] for r in rows}}}))


def write_root(head):
    br = git("rev-parse", "--abbrev-ref", "HEAD")
    remote = git("remote", "get-url", "github")
    pr = {n: git("rev-parse", "--short", ref) for n, ref in (("main", "github/main"), ("#25", "github/puzzle-dojo-golden-skin"), ("#27", "github/ads/approved-art-import"), ("#33", "github/pages/issue-001-pages-2-3"), ("#34", "github/pages/issue-001-page-4"), ("#35", "github/pages/issue-001-pages-5-10"), ("#32", DOCS_BRANCH), ("#36", "github/puzzle-dojo/functional-recovery-v1"), ("#37", "github/puzzle-dojo/up-009-originality"))}
    sc = f"""# Source commit references

- Repository: {remote}
- Branch: {br} (PR #38, draft, not merged)
- **Source commit for every file in this package: `{head}`** (UP-014 `edc079f`, on top of UP-013A `8aee7b9` and UP-012A `0ebbaa9`). The UP-015 commit that adds this tooling and the index records changes no source file.
- Stack beneath PR #38 (unmerged): {', '.join(f'{k} {v}' for k, v in pr.items())}
- Page-plan manifest is read from the UP-001 branch {DOCS_BRANCH} @ {git('rev-parse', '--short', DOCS_BRANCH)} (PR #32); it is not on the PR #38 branch.
- Per-file last-touch commits are in MANIFEST.csv (`source_last_commit`); files built from source and git-ignored are marked in `generated_by`.
- Rebuild: `python3 tools/build_figma_handoff.py`.
"""
    put_bytes(sc, "SOURCE_COMMITS.md", REF, "generated")
    (FH / "SOURCE_COMMITS.md").write_text(sc)
    missing = """# Missing or unavailable dependencies

| Item | Status | Evidence / consequence |
|---|---|---|
| Higher-resolution Golden Image original | MISSING | The repository holds only the 1024 x 1536 PNG (git history shows a single version since commit 85c3246). No DPI metadata. HQ must supply any larger original. |
| Golden Image generation record (tool/prompt) | MISSING | Not recorded in the repository. |
| Live-text editable SVG of Page 2 | NOT AVAILABLE | The source is an HTML master. The SVG supplied is PDF-derived: text is outlined glyphs, filters may be flattened. Use `layout/page2_elements.json` and `page2_text_blocks.csv` (exact text, boxes, type specs) to rebuild live text in Figma. |
| Full TTF/OTF font sources | NOT INCLUDED | Only Latin WOFF subsets (git-ignored build output) are supplied. All four families are in Figma's built-in Google Fonts library. |
| Replacement artwork for the six commissions | NOT YET EXISTING | Packets are drafts; the ChatGPT Seagullotine candidate is to be supplied by HQ and was not recreated. |
| Approved Page 2 article copy sign-off | NOT RECORDED | Copy is HQ "provisionally accepted" at UP-004; no publication approval exists. |
| Advertiser rights / clearance records | NOT IN REPOSITORY | Only approval and handoff records in design-system/ad-library. |
| Final ad placement | PENDING | Editorial decision outstanding. |
| Human playtest, print proof, print and publication approval | PENDING | Nothing in this package approves any of them. |
| Page 1 as 2112 x 3264 | N/A | Supplied natively at 1024 x 1536; the UP-012A proof PDF contains a resampled copy. |
"""
    put_bytes(missing, "MISSING_DEPENDENCIES.md", REF, "generated")
    (FH / "MISSING.md").write_text(missing)
    readme = f"""# UP-015 Figma handoff: The Underground Press, Issue 001

Source-material transfer only. **Nothing here redesigns the newspaper, replaces artwork, changes a puzzle, approves a print or authorises publication.** Source commit `{head}` (branch {git('rev-parse', '--abbrev-ref', 'HEAD')}, PR #38 draft).

## Status vocabulary (column `status` in MANIFEST.csv)
- **APPROVED_MASTER**: locked or approved masters. Golden Image (Page One) and the approved advertisement masters. Never edit, regenerate, recolor or silently replace.
- **CURRENT_PROTOTYPE**: Issue 001 pages 2-10, styled Puzzle Dojo pages, proofs, functional puzzle packs. Prototypes, none approved for print or publication.
- **PROVISIONAL_CANDIDATE**: B2 press treatment and its comparison material. Preferred but not visually accepted (D-013).
- **DRAFT_COMMISSION**: the six Art Desk commission packets. Briefs only.
- **REFERENCE_RECORD**: governance, specifications, source code, records.
- **MISSING**: see MISSING_DEPENDENCIES.md (also lists unavailable items).

## Directories
01_Golden_Image: locked Page One, dimensions, provenance.
02_Existing_Issue_001: UP-012A 10-page proof PDF, ten page PNGs, contact sheet, HTML masters, page assignments, hierarchy, dimensions and margins.
03_Press_Calibration: Golden vs A/B/B2/C comparisons (full page, paper, typography, illustration), measurements, treatment specifications. **B2 is provisional.**
04_Editable_Page2: HTML master, vector PDF, PDF-derived SVG, inline SVG assets, fog illustration, fonts + typography spec, copy, exact element placement (JSON/CSV), CSS.
05_Art_Desk: register, six commission packets, existing art crops, placement specs, UP-014 integration requirements.
06_Advertisements: approved masters, records, placement specs, classified and coupon designs, approval/provenance records.
07_Puzzle_Dojo: styled Pages 8-9, functional originals, protected solving-region specification, explicit no-functional-change rules, validators.
08_Governance: UP-014 return report, DECISIONS (D-013), editorial real-world policy, canon/charter/style, integration requirements, tokens.

Integrity: `MANIFEST.csv`/`MANIFEST.json` (path, status, bytes, SHA-256, source path, last-touch commit, generator) and `SHA256SUMS.txt` (verify with `sha256sum -c SHA256SUMS.txt`). Source commit references: `SOURCE_COMMITS.md`.

## Standing HQ rules that apply to Figma work
Page One is the locked Golden Image. Never silently replace approved art. Never mark pages print-ready or approve final print. Never invent content. Puzzle mechanics frozen. Real-world business references follow docs/EDITORIAL_REAL_WORLD_POLICY.md (Quality Shop BSP-002: generic sandwich counter only; Shamos-family claim withheld).
"""
    put_bytes(readme, "README.md", REF, "generated")
    (FH / "README.md").write_text(readme)


if __name__ == "__main__":
    main()
