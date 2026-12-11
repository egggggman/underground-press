#!/usr/bin/env python3
"""Styled Puzzle Dojo Pages 8-9 (UP-011): HTML masters built from the validated original-v1 data.

Two layers are produced from ONE html master (add class 'ink' to <html> to get the ink layer):
  BG  layer - paper, panels, headings, comic props, ads, approved components. Gets the full Page One press treatment.
  INK layer - everything a solver reads or writes on: grid lines, letters, numbers, clues, givens, word list, cipher text,
              answer lines (elements with class 'pz', data-pz attributes). Gets only a *light* ink treatment
              (soft edge, slight density mottle), never dropout, warp or pinholes.
Nothing here edits puzzle data, approved ad art or any component file.
"""
import json, sys
import os
from html import escape
from pathlib import Path

HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[2]
sys.path.insert(0, str(ROOT / "templates/newspaper-pages"))
sys.path.insert(0, str(ROOT / "templates/puzzle-dojo/golden-skin"))
import press_pages as P            # fonts, base CSS, chrome
import comic                       # comic props (original vector art)

D = ROOT / "issues/issue_001/assets/puzzle-dojo/original-v1/data"
COMP = ROOT / "templates/puzzle-dojo/golden-skin/components"
OUT = ROOT / "issues/issue_001/production/puzzle-dojo/styled-v1"
INK, RED, GREEN, BOX, MUSTARD = P.INK, P.RED, P.GREEN, P.BOX, P.MUSTARD
INK = "#0b0b08"   # UP-012A: solving ink darkened from #171812 toward Page One's near-black
CELL_FILL = "#f6ecc9"
xw, su, ns, pc = (json.loads((D / f"{n}.json").read_text()) for n in ("crossword", "sudoku", "neighborhood_search", "pizza_cipher"))

EXTRA = """
html.ink .page{background:#fff!important}
html.ink .grain,html.ink .vig{display:none}
html.ink .page *{visibility:hidden}
html.ink .pz,html.ink .pz *{visibility:visible}
html:not(.ink) .pz{visibility:hidden}
html:not(.ink) .pz *{visibility:hidden}
.pz{font-family:'PT Sans Narrow',sans-serif}
.bx{position:absolute;background:%(box)s;border:2.2pt solid %(ink)s;box-shadow:3pt 3pt 0 rgba(23,24,18,.85)}
.bx .hd{height:22pt;color:#fff8df;font-family:Bangers,sans-serif;font-size:16pt;letter-spacing:1.2pt;display:flex;justify-content:space-between;align-items:center;padding:1pt 9pt 0}
.bx .hd small{background:#f6ecc9;border:1pt solid #0b0b08;padding:0 6pt 2pt;line-height:12pt;height:12pt;box-sizing:border-box;display:inline-block;overflow:hidden}
.bx .hd small .pz{font-family:'Bebas Neue',sans-serif;font-size:10.5pt;letter-spacing:1.2pt;color:#0b0b08}
.sub8{font-family:'PT Serif',serif;font-style:italic;font-size:9.6pt}
.clues .h{font-family:Bangers,sans-serif;font-size:13pt;letter-spacing:1pt;color:%(red)s;margin:0 0 2pt}
.clues p{margin:0 0 1.4pt;line-height:1.16}
.clues b{font-weight:bold}
"""

W_, H_ = 792, 1224


def deco(items):
    return (f"<svg class='abs' style='left:0;top:0;pointer-events:none' width='{W_}pt' height='{H_}pt' viewBox='0 0 {W_} {H_}' "
            f"xmlns='http://www.w3.org/2000/svg'>{comic.layer(items)}</svg>")


COMP_STYLED = ROOT / "templates/puzzle-dojo/styled-v1/components"   # UP-016C accepted decor overlay


def comp(name, x, y, w, h):
    src = COMP_STYLED / name if (COMP_STYLED / name).exists() else COMP / name
    url = Path(os.path.relpath(src, OUT)).as_posix()   # RPR-003: relative to the HTML master, never a machine-specific file:/// URI
    return f"<img class='abs' src='{url}' style='left:{x}pt;top:{y}pt;width:{w}pt;height:{h}pt'>"


def panel(x, y, w, h, colour, title, tag="", body="", extra=""):
    return (f"<div class='bx' style='left:{x}pt;top:{y}pt;width:{w}pt;height:{h}pt' data-panel='{escape(title)}'>"
            f"<div class='hd' style='background:{colour}'><span>{escape(title)}</span>{('<small><b class="pz" data-pz="hdr-tag" style="font-weight:400">'+escape(tag)+'</b></small>') if tag else ''}</div>{body}{extra}</div>")


# ---------------------------------------------------------------- crossword (inside panel, local coords)
XW_CELL = 28


def crossword_body(px, py):
    cs, w, h = XW_CELL, xw["width"], xw["height"]
    gx, gy = 20, 30
    nums = {(e["row"] - 1, e["col"] - 1): e["number"] for e in xw["entries"]}
    bg, ink = [], []
    for r, row in enumerate(xw["grid"]):
        for c, ch in enumerate(row):
            if ch == "#":
                continue
            bg.append(f'<rect x="{c*cs}" y="{r*cs}" width="{cs}" height="{cs}" fill="{CELL_FILL}"/>')
            ink.append(f'<rect data-pz="xw-cell" data-r="{r}" data-c="{c}" x="{c*cs}" y="{r*cs}" width="{cs}" height="{cs}" fill="none" stroke="{INK}" stroke-width="1.15"/>')
            if (r, c) in nums:
                ink.append(f'<text data-pz="xw-num" data-n="{nums[(r, c)]}" data-r="{r}" data-c="{c}" x="{c*cs+2.2}" y="{r*cs+8.4}" font-size="7.6" font-weight="bold" font-family="PT Sans Narrow" fill="{INK}">{nums[(r, c)]}</text>')
    svg = lambda body, cls="": (f'<svg {cls} style="position:absolute;left:{gx}pt;top:{gy}pt" width="{w*cs}pt" height="{h*cs}pt" viewBox="0 0 {w*cs} {h*cs}">{body}</svg>')
    sub = f"<div class='sub8' style='position:absolute;left:{gx}pt;top:24pt;display:none'></div>"
    return svg("".join(bg)) + svg("".join(ink), "class='pz'")


def clues_html():
    out = ""
    for d, label in (("A", "ACROSS"), ("D", "DOWN")):
        out += f"<div><div class='h'>{label}</div>"
        for e in sorted((e for e in xw["entries"] if e["dir"] == d), key=lambda e: e["number"]):
            out += f"<p data-pz='clue' data-n='{e['number']}' data-d='{d}' data-len='{len(e['answer'])}'><b>{e['number']}.</b> {escape(e['clue'])} ({len(e['answer'])})</p>"
        out += "</div>"
    return out


# ---------------------------------------------------------------- sudoku
SU_CELL = 24


def sudoku_body():
    cs = SU_CELL
    bg, ink = [], []
    for r in range(9):
        for c in range(9):
            bg.append(f'<rect x="{c*cs}" y="{r*cs}" width="{cs}" height="{cs}" fill="{CELL_FILL}"/>')
            ch = su["givens"][r][c]
            if ch != ".":
                ink.append(f'<text data-pz="su-given" data-r="{r}" data-c="{c}" x="{c*cs+cs/2}" y="{r*cs+cs-6.6}" text-anchor="middle" font-size="18" font-weight="bold" font-family="PT Serif" fill="{INK}">{ch}</text>')
    for i in range(10):
        wd = 2.6 if i % 3 == 0 else 0.9
        ink.append(f'<line data-pz="su-line" x1="0" y1="{i*cs}" x2="{9*cs}" y2="{i*cs}" stroke="{INK}" stroke-width="{wd}"/><line data-pz="su-line" x1="{i*cs}" y1="0" x2="{i*cs}" y2="{9*cs}" stroke="{INK}" stroke-width="{wd}"/>')
    left = (330 - 9 * cs) / 2
    s = lambda body, cls="": (f'<svg {cls} style="position:absolute;left:{left}pt;top:46pt;overflow:visible" width="{9*cs}pt" height="{9*cs}pt" viewBox="0 0 {9*cs} {9*cs}">{body}</svg>')
    return s("".join(bg)) + s("".join(ink), "class='pz'")


# ---------------------------------------------------------------- neighborhood search
NS_CELL = 21


def ns_body(left):
    cs = NS_CELL
    R, C = len(ns["grid"]), len(ns["grid"][0])
    bg, ink = [], []
    for r in range(R):
        for c in range(C):
            bg.append(f'<rect x="{c*cs}" y="{r*cs}" width="{cs}" height="{cs}" fill="{CELL_FILL}"/>')
            ink.append(f'<text data-pz="ns-letter" data-r="{r}" data-c="{c}" x="{c*cs+cs/2}" y="{r*cs+cs-6.2}" text-anchor="middle" font-size="14.5" font-weight="bold" font-family="PT Sans Narrow" fill="{INK}">{ns["grid"][r][c]}</text>')
    ink.append(f'<rect data-pz="ns-frame" x="0" y="0" width="{C*cs}" height="{R*cs}" fill="none" stroke="{INK}" stroke-width="1.8"/>')
    for i in range(1, R):
        ink.append(f'<line data-pz="ns-line" x1="0" y1="{i*cs}" x2="{C*cs}" y2="{i*cs}" stroke="{INK}" stroke-opacity=".28" stroke-width=".6"/>')
    for j in range(1, C):
        ink.append(f'<line data-pz="ns-line" x1="{j*cs}" y1="0" x2="{j*cs}" y2="{R*cs}" stroke="{INK}" stroke-opacity=".28" stroke-width=".6"/>')
    s = lambda body, cls="": (f'<svg {cls} style="position:absolute;left:{left}pt;top:44pt" width="{C*cs}pt" height="{R*cs}pt" viewBox="0 0 {C*cs} {R*cs}">{body}</svg>')
    return s("".join(bg)) + s("".join(ink), "class='pz'")


# ---------------------------------------------------------------- pizza wheel
def wheel(cx, cy, R=104):
    """Returns (bg_svg_body, ink_svg_body) centred on (cx, cy) in svg user units (pt)."""
    import math
    r_in, r_crust = R - 36, R + 11
    bg = [f'<circle cx="{cx}" cy="{cy}" r="{r_crust}" fill="#c98a3c" stroke="{INK}" stroke-width="2.4"/>',
          f'<circle cx="{cx}" cy="{cy}" r="{R+3}" fill="#e2a954" stroke="{INK}" stroke-width="1.2"/>']
    for k in range(18):  # crust blisters
        a = k * 2 * math.pi / 18 + .1
        bg.append(f'<circle cx="{cx+(R+7)*math.cos(a):.1f}" cy="{cy+(R+7)*math.sin(a):.1f}" r="2.2" fill="#a86a22" fill-opacity=".7"/>')
    ink = []
    for i in range(26):
        a0, a1 = (i - .5) * 2 * math.pi / 26 - math.pi / 2, (i + .5) * 2 * math.pi / 26 - math.pi / 2
        p = lambda r, a: (cx + r * math.cos(a), cy + r * math.sin(a))
        x0, y0, x1, y1, x2, y2, x3, y3 = *p(R, a0), *p(R, a1), *p(r_in, a1), *p(r_in, a0)
        d = f'M{x0:.1f},{y0:.1f} A{R},{R} 0 0 1 {x1:.1f},{y1:.1f} L{x2:.1f},{y2:.1f} A{r_in},{r_in} 0 0 0 {x3:.1f},{y3:.1f} Z'
        bg.append(f'<path d="{d}" fill="{"#f3d36b" if i % 2 else "#e9bb55"}"/>')
        ink.append(f'<path data-pz="wheel-slice" d="{d}" fill="none" stroke="{INK}" stroke-width="1.1"/>')
        am = i * 2 * math.pi / 26 - math.pi / 2
        x, y = p((R + r_in) / 2, am)
        ink.append(f'<text data-pz="wheel-letter" data-i="{i}" x="{x:.1f}" y="{y+6.2:.1f}" text-anchor="middle" font-size="18" font-weight="bold" font-family="PT Sans Narrow" fill="{INK}">{chr(65+i)}</text>')
    # pepperoni on the sauce disc + hub
    bg.append(f'<circle cx="{cx}" cy="{cy}" r="{r_in-1}" fill="#b3321f"/>')
    for ang, rr in ((20, 38), (110, 36), (200, 40), (290, 34), (60, 16), (240, 16)):
        x, y = cx + rr * math.cos(math.radians(ang)), cy + rr * math.sin(math.radians(ang))
        bg.append(f'<circle cx="{x:.1f}" cy="{y:.1f}" r="9" fill="#8c2118" stroke="{INK}" stroke-width="1.4"/><circle cx="{x-2:.1f}" cy="{y-2:.1f}" r="2" fill="#c8503a"/>')
    bg.append(f'<circle cx="{cx}" cy="{cy}" r="21" fill="{BOX}" stroke="{INK}" stroke-width="2.2"/>')
    ink.append(f'<text data-pz="wheel-hub" x="{cx}" y="{cy-2}" text-anchor="middle" font-size="9.5" font-weight="bold" font-family="Bebas Neue" fill="{INK}">3 SLICES</text>'
               f'<text data-pz="wheel-hub" x="{cx}" y="{cy+9}" text-anchor="middle" font-size="9.5" font-weight="bold" font-family="Bebas Neue" fill="{RED}">BACK!</text>')
    return "".join(bg), "".join(ink)


def cipher_body(px, pw):
    pw = pw - 6
    cx = pw / 2
    cy = 30 + 104 + 11 + 2
    wb, wi = wheel(cx, cy)
    bgsvg = f'<svg style="position:absolute;left:0;top:0;overflow:visible" width="{pw}pt" height="{cy+128}pt" viewBox="0 0 {pw} {cy+128}">{wb}</svg>'
    inksvg = f'<svg class="pz" style="position:absolute;left:0;top:0;overflow:visible" width="{pw}pt" height="{cy+128}pt" viewBox="0 0 {pw} {cy+128}">{wi}</svg>'
    y0 = cy + 104 + 11 + 9
    lines = "".join(f"<div data-pz='cipher-line' style=\"font-family:'PT Sans Narrow';font-weight:bold;font-size:20pt;letter-spacing:3.2pt;line-height:1.32\">{escape(t)}</div>" for t in pc["ciphertext_lines"])
    txt = (f"<div class='pz' style='position:absolute;left:12pt;top:{y0}pt;width:{pw-24}pt'>"
           f"<div data-pz='cipher-instr' style=\"font-family:'PT Serif',serif;font-size:10pt;line-height:1.25;margin-bottom:4pt\"><b>Move each coded letter three slices backward</b> (counterclockwise). Example: S &rarr; P, K &rarr; H. Keep the spaces.</div>"
           f"<div style='border:1.6pt solid {INK};padding:4pt 9pt;text-align:center;background:transparent'>{lines}</div>"
           f"<div data-pz='cipher-answer' style=\"font-family:'PT Sans Narrow';font-size:10pt;margin-top:5pt;letter-spacing:.8pt\">DECODED: <span style='display:inline-block;border-bottom:1pt solid {INK};width:{pw-122}pt'>&nbsp;</span></div>"
           f"<div style='border-bottom:1pt solid {INK};height:15pt;margin-left:62pt'></div></div>")
    return bgsvg + inksvg + txt


# ---------------------------------------------------------------- page 8
PAGE8_DECOR = [
    {"type": "magnifier", "x": 410, "y": 112, "r": 0.01, "rot": 10},
    {"type": "burst", "x": 62, "y": 1118, "r": 27, "rot": -6, "text": "?!"},
    {"type": "pencil", "x": 100, "y": 1156, "r": 15, "rot": -20},
    {"type": "eraser", "x": 506, "y": 1150, "r": 12, "rot": 10},
    {"type": "pencil", "x": 492, "y": 1112, "r": 15, "rot": -50},
    {"type": "pizza", "x": 462, "y": 1096, "r": 20, "rot": 12},
    {"type": "sparkle", "x": 128, "y": 1068, "r": 6},
]
PAGE8_DECOR = [i for i in PAGE8_DECOR if i["r"] > 1]


def page8():
    L = []
    L.append(comp("masthead-p8.svg", 22, 22, 748, 51))
    xw_h = 30 + XW_CELL * xw["height"] + 12
    L.append(panel(22, 84, 408, xw_h, GREEN, "CROSSWORD", "THE UNDERGROUND CROSSWORD", crossword_body(22, 84)))
    cl = (f"<div class='clues pz auto' data-max='9.2' data-min='7.8' style='position:absolute;left:10pt;top:28pt;right:10pt;bottom:6pt;display:grid;grid-template-columns:1fr 1fr;column-gap:9pt;font-size:8.8pt;"
          f"font-family:\"PT Sans Narrow\",sans-serif;line-height:1.16;overflow:hidden'>{clues_html()}</div>")
    L.append(panel(440, 84, 330, 250, RED, "CLUES", "ACROSS · DOWN", cl))
    su_sub = ("<div class='pz sub8' data-pz='su-rule' style='position:absolute;left:0;right:0;top:25pt;text-align:center;font-size:9.8pt'>"
              "Every row, column and 3 &times; 3 box holds 1 to 9 once.</div>")
    L.append(panel(440, 344, 330, 46 + 9 * SU_CELL + 10, GREEN, "SUDOKU", "ONE SOLUTION · NO GUESSING", su_sub + sudoku_body()))
    # tip + quote under the crossword
    y_t = 84 + xw_h + 10
    L.append(comp("puzzle-tip.svg", 22, y_t, 198, 112))
    L.append(comp("seagullotine-says.svg", 232, y_t, 198, 112))
    # row B
    yB = max(84 + xw_h + 10 + 112, 344 + 46 + 9 * SU_CELL + 10) + 10
    hB = 1054 - yB
    rule = ("<div class='pz' data-pz='ns-rule' style=\"position:absolute;left:10pt;right:10pt;top:%spt;font-family:'PT Serif',serif;font-size:9.4pt;line-height:1.22\">"
            "<b>Find and circle all 16 words</b> (any direction, forwards or backwards). Then read the letters <u>not</u> used by any word: "
            "in each row, the <b>first</b> unused letter, left to right, is one letter of the message. Read the rows top to bottom.</div>")
    ns_left = (408 - 22 * len(ns["grid"][0]) - 4) / 2
    grid_h = NS_CELL * len(ns["grid"])
    words = "".join(f"<span data-pz='ns-word'>{escape(w)}</span>" for w in sorted(ns["words"]))
    y_rule = 44 + grid_h + 3
    body = ns_body(ns_left) + rule % y_rule
    body += (f"<div class='pz' style=\"position:absolute;left:10pt;right:10pt;top:{y_rule+39}pt;display:grid;grid-template-columns:repeat(4,1fr);gap:0 6pt;line-height:1.05;"
             f"font-family:'PT Sans Narrow';font-weight:bold;font-size:10pt;letter-spacing:.5pt\">{words}</div>")
    body += (f"<div class='pz' style='position:absolute;left:10pt;top:{y_rule+95}pt;display:flex;gap:3pt;align-items:center;font-family:\"PT Sans Narrow\";font-size:9.5pt;font-weight:bold'>"
             f"MESSAGE: {''.join(f'<span data-pz=ans-box style=\"display:inline-block;width:15pt;height:17pt;border:1.3pt solid {INK}\"></span>' for _ in range(12))}</div>")
    sub = ("<div class='pz sub8' style='position:absolute;left:10pt;top:23pt;font-size:9.2pt' data-pz='ns-sub'>Welcome to Portland Beneath Portland. Find the places, people, businesses and landmarks.</div>")
    L.append(panel(22, yB, 408, hB, GREEN, "NEIGHBORHOOD SEARCH", "16 WORDS · 1 SECRET", sub + body))
    L.append(panel(440, yB, 330, hB, RED, "PIZZA CIPHER", "CAESAR · SHIFT 3", cipher_body(440, 330)))
    # bottom row
    L.append(comp("scorecard.svg", 524, 1064, 246, 102))
    L.append("<div class='abs' style=\"left:104pt;top:1062pt;width:350pt;height:100pt;display:flex;align-items:center;justify-content:center;text-align:center;line-height:.95;font-family:Bangers,sans-serif;font-size:29pt;letter-spacing:1.6pt;color:%s;transform:rotate(-2deg);text-shadow:2pt 2pt 0 rgba(23,24,18,.85)\">NO PEEKING AT THE ANSWERS!</div>" % RED)
    L.append(comp("footer-p8.svg", 22, 1172, 748, 30))
    L.append(deco(PAGE8_DECOR))
    return "".join(L)


# ---------------------------------------------------------------- page 9 (approved components, golden positions)
PAGE9 = [("masthead-p9.svg", 22, 22, 748, 51), ("ad-slot.svg", 22, 102, 476, 280), ("sewer-cap.svg", 510, 102, 260, 280),
         ("puzzle-bench.svg", 22, 400, 476, 258), ("cipher-corner.svg", 510, 400, 260, 258), ("seagullotine-panel.svg", 22, 676, 476, 248),
         ("mini-slot.svg", 510, 676, 260, 248), ("portland-memory.svg", 22, 942, 476, 204), ("last-solutions.svg", 510, 942, 260, 204),
         ("footer-p9.svg", 22, 1172, 748, 30)]
PAGE9_DECOR = json.loads((ROOT / "templates/puzzle-dojo/golden-skin/decor.issue_001.json").read_text())["pages"]["9"]


def page9():
    return "".join(comp(*c) for c in PAGE9) + deco(PAGE9_DECOR)


JS = """
function over(e){return e.scrollHeight>e.clientHeight+1||e.scrollWidth>e.clientWidth+1}
function fit(e,mx,mn){let lo=mn,hi=mx;e.style.fontSize=hi+'pt';if(!over(e))return;for(let i=0;i<16;i++){const m=(lo+hi)/2;e.style.fontSize=m+'pt';if(over(e))hi=m;else lo=m}e.style.fontSize=lo+'pt'}
function run(){document.querySelectorAll('.auto').forEach(e=>fit(e,+e.dataset.max,+e.dataset.min));document.body.dataset.ready='1'}
document.fonts.ready.then(()=>setTimeout(run,60));
"""


def build(name, body):
    css = P.CSS % {"paper": P.PAPER, "ink": INK, "red": RED, "green": GREEN, "box": BOX, "mustard": MUSTARD, "grain": P.grain_uri()} + EXTRA % {"box": BOX, "ink": INK, "red": RED}
    return (f"<!doctype html><html lang='en'><head><meta charset='utf-8'><title>{name}</title><style>{P.font_css()}{css}</style></head>"
            f"<body><div class='page' id='page'>{body}<div class='grain'></div><div class='vig'></div></div><script>{JS}</script></body></html>")


if __name__ == "__main__":
    OUT.mkdir(parents=True, exist_ok=True)
    (OUT / "issue_001_page_8_puzzle_dojo_styled.html").write_text(build("Puzzle Dojo styled - Page 8", page8()))
    (OUT / "issue_001_page_9_puzzle_dojo_styled.html").write_text(build("Puzzle Dojo styled - Page 9", page9()))
    print("html written", OUT)
