#!/usr/bin/env python3
"""Compose the functional-v1 Puzzle Dojo Page 8 (792x1224 pt) and render proofs.

Page furniture (banner, footer, Puzzle Tip, Seagullotine quote) is linked unchanged from the
v0.1 assets. Page 9 is NOT rebuilt: the v0.1 Page 9 is rendered as-is for the functional spread
(its Cipher Corner text, "three slices backward / S -> P", agrees with the corrected wheel).

Outputs:
  issues/issue_001/production/puzzle-dojo/functional-v1/issue_001_page_8_functional_v1.svg   (committed)
  .../_generated/*.png|pdf                                                                  (git-ignored)
"""
import json
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[3]
A = ROOT / "issues/issue_001/assets/puzzle-dojo"
F = A / "functional-v1"
PROD = ROOT / "issues/issue_001/production/puzzle-dojo/functional-v1"
GEN = PROD / "_generated"
V01 = ROOT / "issues/issue_001/production/puzzle-dojo/issue_001_pages_8_9.svg"


def rel(p: Path) -> str:
    return Path(__import__("os").path.relpath(p, PROD)).as_posix()


def zone(i, p, x, y, w, h):
    return (f'<image id="{i}" x="{x}" y="{y}" width="{w}" height="{h}" preserveAspectRatio="xMidYMid meet" '
            f'href="{rel(p)}" xlink:href="{rel(p)}"/>')


def page8_svg() -> tuple[str, dict]:
    L = json.loads((F / "layout.json").read_text())
    cw, ch = L["crossword"]["w"], L["crossword"]["h"]
    clue_h = L["crossword-clues"]["h"]
    y_a, y_clues = 85, 85 + ch + 8
    y_c = y_clues + clue_h + 8
    row_c_h = 1001 - 6 - y_c
    ns_w = ns_h = row_c_h
    ns_scale = min(ns_w / 508, ns_h / 500)
    ns_w, ns_h = 508 * ns_scale, 500 * ns_scale
    zones = {
        "crossword": (22, y_a, cw, ch),
        "sudoku": (22 + cw + 8, y_a + (ch - 323) / 2, 272, 323),
        "clues": (22, y_clues, 748, clue_h),
        "neighborhood_search": (22, y_c, round(ns_w, 2), round(ns_h, 2)),
        "pizza_cipher": (22 + ns_w + 10, y_c, 770 - (22 + ns_w + 10), row_c_h),
    }
    body = ['<rect width="792" height="1224" fill="#EDE0B3"/>',
            zone("page_8_issue_banner", A / "art/masthead-page-8.svg", 22, 22, 748, 51),
            zone("crossword", F / "crossword.svg", *zones["crossword"]),
            zone("sudoku", A / "sudoku.svg", *zones["sudoku"]),
            zone("clues", F / "crossword-clues.svg", *zones["clues"]),
            zone("neighborhood_search", F / "neighborhood-search.svg", *zones["neighborhood_search"]),
            zone("pizza_cipher", F / "pizza-cipher.svg", *zones["pizza_cipher"]),
            zone("puzzle_tip", ROOT / "design-system/components/puzzle-dojo/puzzle_tip.svg", 22, 1001, 360, 145),
            zone("seagullotine", ROOT / "design-system/components/puzzle-dojo/seagullotine_quote.svg", 400, 1001, 370, 145),
            zone("page_8_footer", A / "art/footer-page-8.svg", 22, 1172, 748, 30)]
    svg = ('<svg xmlns="http://www.w3.org/2000/svg" xmlns:xlink="http://www.w3.org/1999/xlink" width="11in" height="17in" '
           'viewBox="0 0 792 1224" data-template="puzzle-dojo.functional-v1"><title>Puzzle Dojo Page 8 (functional v1)</title>'
           + "".join(body) + "</svg>\n")
    meta = {"scale": {"neighborhood_search": round(ns_scale, 4)}, "zones": {k: list(map(lambda v: round(v, 2), z)) for k, z in zones.items()}}
    return svg, meta


def render(svg_path: Path, png: Path, pdf: Path | None = None, w=1056, h=1632, clip=None):
    from playwright.sync_api import sync_playwright
    with sync_playwright() as p:
        b = p.chromium.launch()
        pg = b.new_page(viewport={"width": w, "height": h}, device_scale_factor=2)
        pg.goto(svg_path.resolve().as_uri())
        pg.wait_for_timeout(900)
        pg.screenshot(path=str(png), clip=clip or {"x": 0, "y": 0, "width": w, "height": h})
        if pdf:
            pg.pdf(path=str(pdf), width="11in", height="17in", print_background=True, page_ranges="1")
        b.close()


def main() -> int:
    PROD.mkdir(parents=True, exist_ok=True)
    GEN.mkdir(exist_ok=True)
    svg, meta = page8_svg()
    out = PROD / "issue_001_page_8_functional_v1.svg"
    out.write_text(svg, encoding="utf-8")
    (PROD / "issue_001_page_8_functional_v1.layout.json").write_text(json.dumps(meta, indent=1) + "\n")
    render(out, GEN / "page8_functional_v1.png", GEN / "page8_functional_v1.pdf")
    # individual puzzle proofs
    for name, path, (w, h) in (("crossword", F / "crossword.svg", (468, 380)), ("crossword_clues", F / "crossword-clues.svg", (748, 245)),
                               ("sudoku", A / "sudoku.svg", (272, 323)), ("neighborhood_search", F / "neighborhood-search.svg", (508, 500)),
                               ("pizza_cipher", F / "pizza-cipher.svg", (440, 280))):
        render(path, GEN / f"proof_{name}.png", None, w, h)
    # v0.1 page 9 unchanged, plus the complete functional spread image
    from PIL import Image
    render(V01, GEN / "_v01_spread.png", None, 1056, 3264)
    v01 = Image.open(GEN / "_v01_spread.png").convert("RGB")
    p9i = v01.crop((0, v01.height // 2, v01.width, v01.height))
    p9i.save(GEN / "page9_v0.1_unchanged.png")
    p8 = Image.open(GEN / "page8_functional_v1.png").convert("RGB")
    spread = Image.new("RGB", (p8.width, p8.height + p9i.height))
    spread.paste(p8, (0, 0)); spread.paste(p9i, (0, p8.height))
    spread.save(GEN / "spread_8_9_functional_v1.png")
    print(json.dumps(meta, indent=1))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
