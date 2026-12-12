#!/usr/bin/env python3
"""UP-015A: derive Figma-importable editable sources for Pages 3-10 from the pages' own layout engine.
Usage: export_figma_sources.py PAGE...   (writes to issues/issue_001/figma-handoff/_generated/UP-015A_stage/page_NN/)
Read-only for the repository. No tracing / OCR."""
import base64, csv, json, re, shutil, sys
from pathlib import Path
from urllib.parse import unquote, urlparse
import numpy as np
from PIL import Image
from playwright.sync_api import sync_playwright

ROOT = Path(__file__).resolve().parents[1]
P = ROOT / "issues/issue_001/production"
OUT = ROOT / "issues/issue_001/figma-handoff/_generated/UP-015A_stage"
JS = (ROOT / "tools/figma_export.js").read_text()
PAGES = {
    3: ("pages-2-3/issue_001_page_3_neighborhood_watch", "Crime & Neighborhood Watch"),
    4: ("page-4/issue_001_page_4_editorial_opinion", "Editorial & Opinion"),
    5: ("pages-5-10/issue_001_page_5_arts_music_entertainment", "Arts, Music & Entertainment"),
    6: ("pages-5-10/issue_001_page_6_business_neighborhood_life", "Business & Neighborhood Life"),
    7: ("pages-5-10/issue_001_page_7_community_classifieds", "Community & Classifieds"),
    8: ("puzzle-dojo/styled-v1/issue_001_page_8_puzzle_dojo_styled", "Puzzle Dojo (styled)"),
    9: ("puzzle-dojo/styled-v1/issue_001_page_9_puzzle_dojo_styled", "Puzzle Dojo (styled)"),
    10: ("pages-5-10/issue_001_page_10_back_page", "Back Page"),
}


def proof_png(n):
    rel = PAGES[n][0]; d, stem = rel.rsplit("/", 1)
    for c in (P / d / f"{stem}.png", P / d / "_generated" / f"{stem}.png"):
        if c.exists():
            return c


def src_path(src):
    u = urlparse(src)
    return Path(unquote(u.path))


def inline_svg_file(path, x, y, w, h, par, tag_id, n):
    t = Path(path).read_text()
    t = re.sub(r"<\?xml[^>]*\?>", "", t).strip()
    m = re.search(r"<svg\b([^>]*)>", t); attrs = m.group(1)
    vbm = re.search(r'viewBox="([^"]+)"', attrs)
    if vbm: vb = vbm.group(1)
    else:
        wm = re.search(r'width="([\d.]+)', attrs); hm = re.search(r'height="([\d.]+)', attrs); vb = f"0 0 {wm.group(1) if wm else w} {hm.group(1) if hm else h}"
    inner = t[m.end():t.rindex("</svg>")]
    def _st(mm):
        return "" if not re.sub(r"@font-face\{[^}]*\}", "", mm.group(1)).strip() else mm.group(0)
    inner = re.sub(r"<style[^>]*>(.*?)</style>", _st, inner, flags=re.S)   # fonts are named, not embedded, in the lean SVG
    ids = re.findall(r'\sid="([^"]+)"', inner)
    for i in ids:
        inner = inner.replace(f'id="{i}"', f'id="c{n}_{i}"').replace(f"url(#{i})", f"url(#c{n}_{i})").replace(f'href="#{i}"', f'href="#c{n}_{i}"')
    return f'<svg id="{tag_id}_svg" x="{x}" y="{y}" width="{w}" height="{h}" viewBox="{vb}" preserveAspectRatio="{par}" overflow="visible" data-source="{Path(path).name}">{inner}</svg>'


def export_page(n, browser):
    stem = PAGES[n][0]; html = P / (stem + ".html")
    od = OUT / f"page_{n:02d}"
    if od.exists(): shutil.rmtree(od)
    (od / "assets").mkdir(parents=True); (od / "svg_assets").mkdir()
    pg = browser.new_page(viewport={"width": 1056, "height": 1632}, device_scale_factor=2)
    pg.goto(html.resolve().as_uri()); pg.wait_for_timeout(900)
    # original text for integrity comparison (document order, whitespace-normalised, rendered text transform applied)
    ref_text = pg.evaluate("""()=>{const o=[];const w=document.createTreeWalker(document.querySelector('.page'),NodeFilter.SHOW_TEXT);let n;while(n=w.nextNode()){if(n.parentElement.closest('svg,style,script'))continue;const cs=getComputedStyle(n.parentElement);if(cs.display==='none'||cs.visibility==='hidden')continue;let t=n.textContent.replace(/\\s+/g,' ').trim();if(!t)continue;const x=cs.textTransform;t=x==='uppercase'?t.toUpperCase():x==='lowercase'?t.toLowerCase():t;o.push(t)}return o}""")
    fonts_css = "".join(re.findall(r"@font-face\{[^}]*\}", html.read_text()))
    res = pg.evaluate(JS)
    # Pages with a two-layer ink system (html.ink): export the solving ink as its own protected layer
    has_ink = pg.evaluate("document.querySelectorAll('[data-pz]').length") > 0
    if has_ink:
        pg.evaluate("document.documentElement.classList.add('ink'); window.__UPMODE='ink'")
        ink = pg.evaluate(JS)
        ref_ink = pg.evaluate("""()=>{const o=[];const w=document.createTreeWalker(document.querySelector('.page'),NodeFilter.SHOW_TEXT);let n;while(n=w.nextNode()){if(n.parentElement.closest('style,script'))continue;const cs=getComputedStyle(n.parentElement);if(cs.display==='none'||cs.visibility==='hidden')continue;let t=n.textContent.replace(/\\s+/g,' ').trim();if(t)o.push(t)}return o}""")
        ids = set(re.findall(r'\sid="([^"]+)"', ink["body"] + ink["defs"]))
        def pre(t):
            for i in sorted(ids, key=len, reverse=True):
                t = t.replace(f'id="{i}"', f'id="ink_{i}"').replace(f"url(#{i})", f"url(#ink_{i})").replace(f'href="#{i}"', f'href="#ink_{i}"')
            return t
        res["body"] += '<g id="PROTECTED_SOLVING_INK_LAYER" data-protected="true" data-note="Puzzle solving ink (all data-pz elements). Must remain untouched.">' + pre(ink["body"]) + "</g>"
        res["defs"] += pre(ink["defs"]); res["layout"] += [dict(e, layer="ink", id="ink_" + e["id"]) if e["kind"] == "element" else e for e in ink["layout"] if e["kind"] == "element" or True]
        res["notes"] += ink["notes"]; ref_text = ref_text + ref_ink
    pg.close()
    for gi, g in enumerate(res["grains"]):
        (od / "paper_grain_tile.svg").write_text(g["uri"])
    body = res["body"]
    # inline svg-file placeholders (editable vector components)
    k = [0]
    def rep(m):
        a = dict(re.findall(r'data-(\w+)="([^"]*)"', m.group(0))); tid = re.search(r'id="([^"]+)"', m.group(0)).group(1)
        k[0] += 1; sp = src_path(re.search(r'data-inline-svg-src="([^"]+)"', m.group(0)).group(1).replace("&amp;", "&"))
        shutil.copy2(sp, od / "svg_assets" / sp.name)
        return inline_svg_file(sp, a["x"], a["y"], a["w"], a["h"], a["par"], tid, k[0])
    body = re.sub(r'<g id="[^"]+" data-inline-svg-src="[^"]*"[^>]*/>', rep, body)
    seen = set(); assets_src = {}
    for a in res["assets"]:
        if a["name"] in seen: continue
        seen.add(a["name"]); shutil.copy2(src_path(a["src"]), od / "assets" / a["name"])
        assets_src[a["name"]] = str(src_path(a["src"]).resolve().relative_to(ROOT))
    svg_head = '<svg xmlns="http://www.w3.org/2000/svg" xmlns:xlink="http://www.w3.org/1999/xlink" width="792pt" height="1224pt" viewBox="0 0 792 1224" id="UP_ISSUE001_PAGE_%02d">' % n
    desc = f"<title>Issue 001 Page {n}: {PAGES[n][1].replace('&','&amp;')}</title><desc>UP-015A live-text export from production master {stem}.html. Units: pt, origin top-left, 11x17 in. Layer order = z order. Elements with data-protected=true are Puzzle Dojo solving regions and must not be edited.</desc>"
    defs = f"<defs>{res['defs']}</defs>"
    lean = svg_head + desc + defs + body + "</svg>"
    (od / f"page_{n:02d}_editable.svg").write_text(lean)
    # validation copy with fonts embedded and assets inlined as data URIs (not shipped as a source)
    vb = lean
    for f in (od / "assets").iterdir():
        mime = "image/png" if f.suffix == ".png" else "image/svg+xml"
        vb = vb.replace(f'href="assets/{f.name}"', f'href="data:{mime};base64,{base64.b64encode(f.read_bytes()).decode()}"')
    vb = vb.replace(desc, desc + f"<style>{fonts_css}</style>", 1)
    (OUT / f"_validate_page_{n:02d}.svg").write_text(vb)
    # layout JSON + csv
    els = [e for e in res["layout"] if e["kind"] == "element"]; lines = [e for e in res["layout"] if e["kind"] == "textline"]
    (od / f"page_{n:02d}_layout.json").write_text(json.dumps({"page": n, "department": PAGES[n][1], "size_pt": [792, 1224], "units": "pt", "origin": "top-left", "layer_order": "ascending z_order = back to front (DOM paint order, z-index applied among siblings)", "elements": els}, indent=1))
    with open(od / f"page_{n:02d}_text_lines.csv", "w", newline="") as f:
        w = csv.writer(f); w.writerow(["x_pt", "y_pt", "w_pt", "h_pt", "baseline_y_pt", "family", "size_pt", "weight", "style", "color", "line_height_pt", "letter_spacing", "align", "case_transform", "parent_layer", "text"])
        for l in lines: w.writerow([l["x"], l["y"], l["w"], l["h"], l["baseline_y"], l["family"], l["size_pt"], l["weight"], l["style"], l["color"], l["line_height_pt"], l["letter_spacing"], l["align"], l["transform"], l["parent"], l["text"]])
    # reading-order copy (lines joined) for integrity comparison
    (od / f"page_{n:02d}_copy_reading_order.txt").write_text("\n".join(l["text"] for l in lines) + "\n")
    # columns / gutters
    cols = [{"layer": e["id"], **e["columns"], "x": e["x"], "y": e["y"], "w": e["w"], "h": e["h"]} for e in els if "columns" in e]
    grids = [{"layer": e["id"], **e["grid"], "x": e["x"], "y": e["y"], "w": e["w"]} for e in els if "grid" in e]
    flex = [{"layer": e["id"], **e["flex"], "x": e["x"], "y": e["y"], "w": e["w"]} for e in els if "flex" in e]
    boxes = [e for e in els if not (e["w"] > 780 and e["h"] > 1200) and e["w"] > 12 and e["h"] > 8 and e["depth"] > 0]
    mg = dict(left=min(e["x"] for e in boxes), top=min(e["y"] for e in boxes), right=792 - max(e["x"] + e["w"] for e in boxes), bottom=1224 - max(e["y"] + e["h"] for e in boxes))
    (od / f"page_{n:02d}_grid_margins.json").write_text(json.dumps({"page_pt": [792, 1224], "measured_content_margins_pt": {k: round(v, 1) for k, v in mg.items()}, "css_columns": cols, "css_grids": grids, "flex_containers": flex, "note": "Margins are measured from the union of placed elements; the pages are absolutely positioned and define no CSS margin or safe area."}, indent=1))
    (od / f"page_{n:02d}_export_notes.txt").write_text("\n".join(sorted(set(res["notes"]))) + "\n" if res["notes"] else "No unsupported CSS encountered.\n")
    protected = [e for e in els if e.get("protected")]
    return dict(page=n, svg=str(od / f"page_{n:02d}_editable.svg"), elements=len(els), text_lines=len(lines), protected=len(protected), notes=sorted(set(res["notes"])), ref_text=ref_text, assets=sorted(seen), assets_src=assets_src, transforms=res["tfm"])


def render_svg(svg, out, browser):
    pg = browser.new_page(viewport={"width": 1056, "height": 1632}, device_scale_factor=2)
    pg.goto(Path(svg).resolve().as_uri()); pg.wait_for_timeout(4000)
    pg.screenshot(path=str(out), clip={"x": 0, "y": 0, "width": 1056, "height": 1632}); pg.close()


def compare(a, b):
    A = np.asarray(Image.open(a).convert("RGB"), dtype=np.int16); B = np.asarray(Image.open(b).convert("RGB"), dtype=np.int16)
    if A.shape != B.shape: return {"shape_mismatch": [A.shape, B.shape]}
    d = np.abs(A - B).max(axis=2)
    ga = np.asarray(Image.open(a).convert("L").resize((A.shape[1] // 4, A.shape[0] // 4), Image.LANCZOS), dtype=np.int16); gb = np.asarray(Image.open(b).convert("L").resize((A.shape[1] // 4, A.shape[0] // 4), Image.LANCZOS), dtype=np.int16); dd = np.abs(ga - gb)
    return {"blurred_4x_mean_abs_diff": round(float(dd.mean()), 2), "blurred_4x_pct_gt_40": round(float((dd > 40).mean() * 100), 2), "blurred_4x_pct_gt_80": round(float((dd > 80).mean() * 100), 3),"size_px": [A.shape[1], A.shape[0]], "mean_abs_diff_0_255": round(float(np.abs(A - B).mean()), 3), "pct_pixels_diff_gt_24": round(float((d > 24).mean() * 100), 3), "pct_pixels_diff_gt_64": round(float((d > 64).mean() * 100), 3), "pct_pixels_identical": round(float((d == 0).mean() * 100), 2)}


def norm(t): return re.sub(r"\s+", " ", t).strip()


def render_html_nograin(n, out, browser):
    pg = browser.new_page(viewport={"width": 1056, "height": 1632}, device_scale_factor=2)
    pg.goto((P / (PAGES[n][0] + ".html")).resolve().as_uri()); pg.add_style_tag(content=".grain{display:none!important}"); pg.wait_for_timeout(900)
    clip = {"x": 0, "y": 0, "width": 1056, "height": 1632}
    if pg.evaluate("document.querySelectorAll('[data-pz]').length") > 0:
        pg.screenshot(path=str(out), clip=clip); ink = out.with_name(out.stem + "_ink.png")
        pg.evaluate("document.documentElement.classList.add('ink')"); pg.wait_for_timeout(300); pg.screenshot(path=str(ink), clip=clip)
        A = np.asarray(Image.open(out).convert("RGB"), dtype=np.float32); B = np.asarray(Image.open(ink).convert("RGB"), dtype=np.float32)
        Image.fromarray((A * B / 255).astype("uint8")).save(out)   # final = BG x INK (as in compose_press)
    else:
        pg.screenshot(path=str(out), clip=clip)
    pg.close()


def validate(r, browser):
    n = r["page"]; vd = OUT / "_validate"; vd.mkdir(exist_ok=True)
    ref_ng = vd / f"html_nograin_p{n:02d}.png"; render_html_nograin(n, ref_ng, browser)
    out = vd / f"render_p{n:02d}.png"; render_svg(OUT / f"_validate_page_{n:02d}.svg", out, browser)
    cmp = compare(ref_ng, out); cmp_proof = compare(proof_png(n), out)
    svg = (OUT / f"page_{n:02d}" / f"page_{n:02d}_editable.svg").read_text()
    top = re.sub(r'<svg id="L\d+_[^>]*>.*?</svg>', "", svg, flags=re.S)
    got = norm(" ".join(re.sub(r"<[^>]+>", "", m) for m in re.findall(r'<text(?![^>]*data-effect)[^>]*>(.*?)</text>', top)))
    svg_icon_text = len(re.findall(r"<text\b", svg)) - len(re.findall(r"<text\b", top))
    got = got.replace("&amp;", "&").replace("&lt;", "<").replace("&gt;", ">").replace("&quot;", '"')
    ref = norm(" ".join(r["ref_text"]))
    wd = lambda s: re.findall(r"\S+", s)
    gw, rw = wd(got), wd(ref)
    exact_chars = re.sub(r"\s+", "", got) == re.sub(r"\s+", "", ref)
    return dict(page=n, render_png=str(out), pixel=cmp, pixel_vs_stored_proof_with_grain=cmp_proof, text_words_html=len(rw), text_words_svg=len(gw), text_exact_match=exact_chars, text_missing_words=[w for w in rw if w not in set(gw)][:10],
                live_text_elements=len(re.findall(r"<text\b", svg)), live_text_in_inline_svgs=svg_icon_text, protected_layers=svg.count('data-protected="true"'), images=len(re.findall(r"<image\b", svg)), nested_svgs=len(re.findall(r"<svg\b", svg)) - 1,
                data_pz_in_svg=svg.count("data-pz="), dims_ok=('width="792pt" height="1224pt"' in svg and 'viewBox="0 0 792 1224"' in svg))


if __name__ == "__main__":
    pages = [int(a) for a in sys.argv[1:]] or list(PAGES)
    OUT.mkdir(parents=True, exist_ok=True)
    allr = []
    with sync_playwright() as p:
        b = p.chromium.launch()
        for n in pages:
            r = export_page(n, b); v = validate(r, b); r.pop("ref_text"); allr.append({**r, "validation": v})
            print(json.dumps({"page": n, **{k: v[k] for k in ("pixel", "text_exact_match", "pixel_vs_stored_proof_with_grain", "text_words_html", "text_words_svg", "live_text_elements", "protected_layers", "dims_ok", "text_missing_words")}, "notes": r["notes"][:6]}))
        b.close()
    (OUT / "_validation_results.json").write_text(json.dumps(allr, indent=1))
