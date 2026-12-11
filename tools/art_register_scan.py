"""UP-012A: scan the ten page masters for every image/SVG/art slot; write art-register scan JSON + crops from the existing renders.
Usage: python3 tools/art_register_scan.py   (needs Playwright). Output: issues/issue_001/art-desk/scan.json and crops/."""
import json, sys
from pathlib import Path
from PIL import Image
from playwright.sync_api import sync_playwright
ROOT = Path(__file__).resolve().parents[1]
P = ROOT / "issues/issue_001/production"
PAGES = {
 2: (P / "pages-2-3/issue_001_page_2_city_beat.html", P / "pages-2-3/issue_001_page_2_city_beat.png"),
 3: (P / "pages-2-3/issue_001_page_3_neighborhood_watch.html", P / "pages-2-3/issue_001_page_3_neighborhood_watch.png"),
 4: (P / "page-4/issue_001_page_4_editorial_opinion.html", P / "page-4/issue_001_page_4_editorial_opinion.png"),
 5: (P / "pages-5-10/issue_001_page_5_arts_music_entertainment.html", P / "pages-5-10/_generated/issue_001_page_5_arts_music_entertainment.png"),
 6: (P / "pages-5-10/issue_001_page_6_business_neighborhood_life.html", P / "pages-5-10/_generated/issue_001_page_6_business_neighborhood_life.png"),
 7: (P / "pages-5-10/issue_001_page_7_community_classifieds.html", P / "pages-5-10/_generated/issue_001_page_7_community_classifieds.png"),
 8: (P / "puzzle-dojo/styled-v1/issue_001_page_8_puzzle_dojo_styled.html", P / "puzzle-dojo/styled-v1/_generated/issue_001_page_8_puzzle_dojo_styled.png"),
 9: (P / "puzzle-dojo/styled-v1/issue_001_page_9_puzzle_dojo_styled.html", P / "puzzle-dojo/styled-v1/_generated/issue_001_page_9_puzzle_dojo_styled.png"),
 10: (P / "pages-5-10/issue_001_page_10_back_page.html", P / "pages-5-10/_generated/issue_001_page_10_back_page.png"),
}
JS = """() => {
  const pt = .75, out = [];
  const near = e => { let n = e; for (let i = 0; i < 6 && n; i++, n = n.parentElement) {
      const h = n.querySelector && n.querySelector('h1,h2,h3,.hd,.cap,figcaption,.title'); if (h && h.textContent.trim()) return h.textContent.trim().slice(0, 90); } return ''; };
  document.querySelectorAll('img, svg, [style*="background-image"]').forEach(e => {
    if (e.closest('svg') && e.tagName.toLowerCase() !== 'svg') return;
    if (e.parentElement && e.parentElement.closest('svg')) return;
    const r = e.getBoundingClientRect(); if (r.width < 24 || r.height < 24) return;
    out.push({tag: e.tagName.toLowerCase(), src: e.getAttribute('src') || '', alt: e.getAttribute('alt') || e.getAttribute('aria-label') || '',
              cls: (e.getAttribute('class') || '').slice(0, 60), x: +(r.x * pt).toFixed(1), y: +(r.y * pt).toFixed(1), w: +(r.width * pt).toFixed(1), h: +(r.height * pt).toFixed(1),
              near: near(e)});
  });
  return out; }"""


def main():
    out = {}
    (ROOT / "issues/issue_001/art-desk/crops").mkdir(parents=True, exist_ok=True)
    with sync_playwright() as p:
        b = p.chromium.launch()
        for n, (html, png) in PAGES.items():
            pg = b.new_page(viewport={"width": 1056, "height": 1632}, device_scale_factor=2)
            pg.goto(html.resolve().as_uri()); pg.wait_for_timeout(700)
            items = pg.evaluate(JS); pg.close()
            im = Image.open(png).convert("RGB"); sx = im.width / 792
            for i, it in enumerate(items):
                box = [int(it["x"] * sx), int(it["y"] * sx), int((it["x"] + it["w"]) * sx), int((it["y"] + it["h"]) * sx)]
                name = f"p{n:02d}_{i:02d}.jpg"
                im.crop(box).save(ROOT / "issues/issue_001/art-desk/crops" / name, quality=88)
                it["crop"] = name
            out[n] = items
        b.close()
    (ROOT / "issues/issue_001/art-desk/scan.json").write_text(json.dumps(out, indent=1).replace(ROOT.as_uri() + "/", ""))
    for n, items in out.items():
        print(n, len(items))
        for it in items:
            print("  ", it["crop"], it["tag"], it["w"], "x", it["h"], "pt", (it["src"].split("/")[-1] or it["cls"]), "|", it["near"][:50])


if __name__ == "__main__":
    main()
