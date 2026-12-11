#!/usr/bin/env python3
"""UP-016: verify every advertisement on Pages 5-7, 9, 10 is the approved full-resolution master (byte identity), report its placement and crop,
and measure how the rendered page reproduces the master. Read-only. Writes JSON/MD report to --out (default issues/issue_001/production/up-016/ads_verification.*)."""
import base64, hashlib, io, json, re, sys
from pathlib import Path
from urllib.parse import unquote, urlparse
import numpy as np
from PIL import Image
from playwright.sync_api import sync_playwright

ROOT = Path(__file__).resolve().parents[1]; P = ROOT / "issues/issue_001/production"; LIB = ROOT / "design-system/ad-library"
PAGES = {5: "pages-5-10/issue_001_page_5_arts_music_entertainment", 6: "pages-5-10/issue_001_page_6_business_neighborhood_life", 7: "pages-5-10/issue_001_page_7_community_classifieds",
         9: "puzzle-dojo/styled-v1/issue_001_page_9_puzzle_dojo_styled", 10: "pages-5-10/issue_001_page_10_back_page"}
sha = lambda b: hashlib.sha256(b).hexdigest()
masters = {}
for f in list((LIB / "approved").glob("*.png")) + list((LIB / "approved_v2").glob("*.png")):
    masters[sha(f.read_bytes())] = f.relative_to(ROOT).as_posix()
lib = json.loads((LIB / "ad_library.json").read_text())["ads"]
JS = """()=>[...document.querySelectorAll('img')].filter(i=>/ad-library/.test(i.src)).map(i=>{const r=i.getBoundingClientRect(),c=getComputedStyle(i);return {src:i.src,x:r.x*.75,y:r.y*.75,w:r.width*.75,h:r.height*.75,fit:c.objectFit,pos:c.objectPosition,nw:i.naturalWidth,nh:i.naturalHeight}})"""


def render_and_compare(pg_png, box, master, fit):
    W, H = pg_png.size; s = W / 792
    x0, y0, x1, y1 = [int(round(v * s)) for v in (box["x"], box["y"], box["x"] + box["w"], box["y"] + box["h"])]
    crop = pg_png.crop((x0, y0, x1, y1)).convert("RGB"); cw, ch = crop.size
    m = master.convert("RGB"); mw, mh = m.size
    if fit == "cover": k = max(cw / mw, ch / mh)
    elif fit == "fill": k = None
    else: k = min(cw / mw, ch / mh)
    if k is None: ref = m.resize((cw, ch), Image.LANCZOS); cropped = 0.0
    else:
        rw, rh = max(1, round(mw * k)), max(1, round(mh * k)); r = m.resize((rw, rh), Image.LANCZOS); ox, oy = (cw - rw) // 2, (ch - rh) // 2; ref = r; cropped = max(0, 1 - (min(cw, rw) * min(ch, rh)) / (rw * rh))
        crop = crop.crop((max(ox, 0), max(oy, 0), max(ox, 0) + min(rw, cw), max(oy, 0) + min(rh, ch))); ref = r.crop((max(-ox, 0), max(-oy, 0), max(-ox, 0) + min(rw, cw), max(-oy, 0) + min(rh, ch))); cw, ch = crop.size
    a = np.asarray(crop, np.int16); b = np.asarray(ref, np.int16)
    ga = np.asarray(crop.convert("L").resize((max(1, cw // 4), max(1, ch // 4))), np.int16); gb = np.asarray(ref.convert("L").resize((max(1, cw // 4), max(1, ch // 4))), np.int16)
    return dict(blurred_mean_abs_diff=round(float(np.abs(ga - gb).mean()), 2), pct_area_cropped_by_fit=round(cropped * 100, 2))


def main():
    out = {}
    with sync_playwright() as p:
        b = p.chromium.launch()
        for n, stem in PAGES.items():
            html = P / (stem + ".html"); pg = b.new_page(viewport={"width": 1056, "height": 1632}, device_scale_factor=2)
            pg.goto(html.resolve().as_uri()); pg.wait_for_timeout(1500)
            shot = Image.open(io.BytesIO(pg.screenshot(clip={"x": 0, "y": 0, "width": 1056, "height": 1632}))); rows = []
            for i in pg.evaluate(JS):
                path = Path(unquote(urlparse(i["src"]).path)); data = path.read_bytes(); ident = masters.get(sha(data))
                cmp = render_and_compare(shot, i, Image.open(io.BytesIO(data)), i["fit"]) if ident else {}
                rows.append(dict(kind="img", file=path.relative_to(ROOT).as_posix(), byte_identical_to_approved_master=bool(ident), approved_master=ident, natural_px=[i["nw"], i["nh"]], placed_pt=dict(x=round(i["x"], 1), y=round(i["y"], 1), w=round(i["w"], 1), h=round(i["h"], 1)),
                                 effective_ppi=round(i["nw"] / (i["w"] / 72), 0), object_fit=i["fit"], **cmp))
            # rasters embedded in component SVGs (Page 9 slots)
            for m in re.finditer(r"templates/puzzle-dojo/golden-skin/components/[\w.-]+\.svg|src=\"([^\"]*/components/[\w.-]+\.svg)\"", html.read_text()): pass
            pg.close(); out[n] = rows
        b.close()
    # Page 9: embedded rasters in ad-slot / mini-slot components
    emb = []
    for comp in ("ad-slot.svg", "mini-slot.svg"):
        t = (ROOT / "templates/puzzle-dojo/golden-skin/components" / comp).read_text()
        for m in re.finditer(r'<image\b[^>]*?(?:xlink:)?href="data:image/(?:png|jpeg);base64,([^"]+)"([^>]*)>', t):
            raw = base64.b64decode(m.group(1)); ident = masters.get(sha(raw))
            im = Image.open(io.BytesIO(raw)); emb.append(dict(component=comp, byte_identical_to_approved_master=bool(ident), approved_master=ident, embedded_px=list(im.size), bytes=len(raw)))
    out["9_embedded_in_components"] = emb
    ass = json.loads((ROOT / "templates/puzzle-dojo/golden-skin/ad_assignments.issue_001.json").read_text()); out["page9_assignments"] = ass
    rep = ROOT / "issues/issue_001/production/up-016"; rep.mkdir(exist_ok=True)
    (rep / "ads_verification.json").write_text(json.dumps(out, indent=1))
    L = ["# UP-016 advertisement verification (read-only)", "", "Byte identity = SHA-256 of the file the page loads equals an approved master in design-system/ad-library/approved or approved_v2. Blurred diff compares the rendered page crop with the master scaled with the same object-fit (0-255; small = faithful; includes page paper/press differences).", "",
         "| Page | Ad file | Identical to approved master | Natural px | Placed pt (x,y,w,h) | PPI | Fit | Cropped % | Blurred diff |", "|---|---|---|---|---|---|---|---|---|"]
    bad = 0
    for n in PAGES:
        for r in out[n]:
            bad += not r["byte_identical_to_approved_master"]; pl = r["placed_pt"]
            L.append(f"| {n} | {Path(r['file']).name} | {'YES' if r['byte_identical_to_approved_master'] else 'NO'} | {r['natural_px'][0]}x{r['natural_px'][1]} | {pl['x']},{pl['y']},{pl['w']},{pl['h']} | {r['effective_ppi']:.0f} | {r['object_fit']} | {r.get('pct_area_cropped_by_fit', '')} | {r.get('blurred_mean_abs_diff', '')} |")
    L += ["", "## Page 9 slots (rasters embedded in component SVGs)", ""] + [f"- {e['component']}: {'IDENTICAL to ' + e['approved_master'] if e['byte_identical_to_approved_master'] else 'NOT byte-identical to an approved master'} ({e['embedded_px'][0]}x{e['embedded_px'][1]} px, {e['bytes']} bytes)" for e in emb]
    L += ["", f"Non-identical `img` placements on Pages 5-7 and 10: {bad}."]
    (rep / "ads_verification.md").write_text("\n".join(L) + "\n"); print("\n".join(L))


if __name__ == "__main__":
    main()
