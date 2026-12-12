#!/usr/bin/env python3
"""Render the BG and INK layers of a styled page master to PNG (2x) and report layout facts."""
import json, sys
from pathlib import Path
from playwright.sync_api import sync_playwright


def render(html: Path, out_prefix: Path):
    facts = {}
    with sync_playwright() as p:
        b = p.chromium.launch()
        pg = b.new_page(viewport={"width": 1056, "height": 1632}, device_scale_factor=2)
        pg.goto(html.as_uri())
        pg.wait_for_selector("body[data-ready='1']", timeout=20000)
        pg.wait_for_timeout(500)
        facts = pg.evaluate("""() => {
          const pt = 0.75, page = document.getElementById('page').getBoundingClientRect();
          const rect = e => {const r = e.getBoundingClientRect(); return [ (r.left-page.left)*pt, (r.top-page.top)*pt, (r.width)*pt, (r.height)*pt ].map(v => +v.toFixed(2))};
          const out = {panels: [...document.querySelectorAll('[data-panel]')].map(e => ({name: e.dataset.panel, box: rect(e),
                        over_h: Math.max(e.scrollHeight - e.clientHeight, 0), over_w: Math.max(e.scrollWidth - e.clientWidth, 0)})),
                       auto: [...document.querySelectorAll('.auto')].map(e => ({size_pt: parseFloat(e.style.fontSize), over: e.scrollHeight > e.clientHeight + 1 || e.scrollWidth > e.clientWidth + 1})),
                       pz: []};
          document.querySelectorAll('[data-pz]').forEach(e => {
            const cs = getComputedStyle(e), svgish = e instanceof SVGElement;
            let size = parseFloat(cs.fontSize) * pt;                       // css px -> pt
            if (svgish && e.tagName.toLowerCase() === 'text') { const m = e.getScreenCTM(); size = parseFloat(e.getAttribute('font-size')) * Math.hypot(m.a, m.b) * pt; }
            out.pz.push({k: e.dataset.pz, n: e.dataset.n || null, r: e.dataset.r || null, c: e.dataset.c || null, d: e.dataset.d || null, i: e.dataset.i || null,
                         text: (e.textContent || '').trim(), size_pt: +size.toFixed(2), box: rect(e)});
          });
          return out; }""")
        pg.screenshot(path=str(out_prefix) + ".bg.png", clip={"x": 0, "y": 0, "width": 1056, "height": 1632})
        pg.evaluate("document.documentElement.classList.add('ink')")
        pg.wait_for_timeout(200)
        pg.screenshot(path=str(out_prefix) + ".ink.png", clip={"x": 0, "y": 0, "width": 1056, "height": 1632})
        b.close()
    Path(str(out_prefix) + ".facts.json").write_text(json.dumps(facts, indent=1))
    return facts


if __name__ == "__main__":
    f = render(Path(sys.argv[1]).resolve(), Path(sys.argv[2]).resolve())
    print("panels", [(x["name"], x["over_h"], x["over_w"]) for x in f["panels"]], "auto", f["auto"])
