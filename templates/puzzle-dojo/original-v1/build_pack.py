#!/usr/bin/env python3
"""Builds the spoiler-free playtest pack and the separate answer-key document from data/*.json.
  python3 templates/puzzle-dojo/original-v1/build_pack.py [--out issues/issue_001/production/puzzle-dojo/<folder>] [--md-only]
Outputs (issues/issue_001/production/puzzle-dojo/original-v1/):
  PLAYTEST_PACK.pdf   - what a tester receives: 4 puzzles + record sheet. Contains NO answers, NO difficulty label.
  ANSWER_KEYS.pdf / ANSWER_KEYS.md - separate; facilitator only.
Sizes are playtest scale (US Letter) and meet the G6 minimums; they are not the Page 8 newsprint layout.
"""
import json, os, html
from playwright.sync_api import sync_playwright

ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), "../../.."))
D = f"{ROOT}/issues/issue_001/assets/puzzle-dojo/original-v1/data"
OUT = f"{ROOT}/issues/issue_001/production/puzzle-dojo/original-v1"
import sys
if "--out" in sys.argv:   # versioned pack folder (e.g. playtest-v2-2026-12-14); default stays original-v1
    OUT = os.path.join(ROOT, sys.argv[sys.argv.index("--out") + 1])
os.makedirs(OUT, exist_ok=True)
xw, su, ns, pc = (json.load(open(f"{D}/{n}.json")) for n in ("crossword", "sudoku", "neighborhood_search", "pizza_cipher"))
E = html.escape
CSS = """
@page{size:Letter;margin:0.5in}
body{font-family:'Liberation Serif',serif;color:#111;margin:0}
.page{page-break-after:always;min-height:9.9in}
h1{font-size:22pt;margin:0 0 4pt;letter-spacing:.5pt} h2{font-size:15pt;margin:0 0 2pt} .sub{font-size:10pt;color:#333;margin:0 0 8pt}
.small{font-size:9.5pt} .box{border:1.2pt solid #111;padding:8pt;margin:8pt 0}
table{border-collapse:collapse;width:100%;font-size:10pt} td,th{border:1pt solid #111;padding:5pt;vertical-align:top}
.clues{columns:2;column-gap:20pt;font-size:9.5pt;line-height:1.28} .clues b{display:block;margin:4pt 0 2pt;font-size:10.5pt}
.clues div{break-inside:avoid;margin-bottom:1.5pt} .words{columns:4;font-size:12pt;line-height:1.5;margin:8pt 0}
.ans{display:flex;gap:4pt;margin-top:6pt}.ans span{display:inline-block;width:22pt;height:26pt;border:1.2pt solid #111}
.line{display:inline-block;border-bottom:1pt solid #111;width:140pt}
"""


def crossword_svg(filled=False):
    cs, n = 30, {}
    for e in xw["entries"]:
        n[(e["row"] - 1, e["col"] - 1)] = e["number"]
    w, h = xw["width"], xw["height"]
    o = [f'<svg width="{w*cs}pt" height="{h*cs}pt" viewBox="0 0 {w*cs} {h*cs}" xmlns="http://www.w3.org/2000/svg">']
    edges = []
    for r, row in enumerate(xw["grid"]):
        for c, ch in enumerate(row):
            if ch == "#":
                continue
            o.append(f'<rect x="{c*cs}" y="{r*cs}" width="{cs}" height="{cs}" fill="#fff" stroke="none"/>')
            edges.append(f'<rect x="{c*cs}" y="{r*cs}" width="{cs}" height="{cs}" fill="none" stroke="#111" stroke-width="1.2"/>')
            if (r, c) in n:
                o.append(f'<text x="{c*cs+2}" y="{r*cs+9}" font-size="8" font-family="Liberation Sans" font-weight="bold">{n[(r, c)]}</text>')
            if filled:
                o.append(f'<text x="{c*cs+cs/2}" y="{r*cs+cs-8}" font-size="17" text-anchor="middle" font-family="Liberation Sans" font-weight="bold">{ch}</text>')
    o.extend(edges)
    o.append("</svg>")
    return "".join(o)


def clues_html():
    out = ""
    for d, label in (("A", "ACROSS"), ("D", "DOWN")):
        out += f"<div><b>{label}</b>"
        for e in sorted((e for e in xw["entries"] if e["dir"] == d), key=lambda e: e["number"]):
            out += f"<div>{e['number']}. {E(e['clue'])} ({len(e['answer'])})</div>"
        out += "</div>"
    return f'<div class="clues">{out}</div>'


def sudoku_svg(grid_rows, solution=False):
    cs = 36
    o = [f'<svg width="{9*cs}pt" height="{9*cs}pt" viewBox="0 0 {9*cs} {9*cs}" xmlns="http://www.w3.org/2000/svg">']
    for r in range(9):
        for c in range(9):
            o.append(f'<rect x="{c*cs}" y="{r*cs}" width="{cs}" height="{cs}" fill="#fff" stroke="none"/>')
            ch = grid_rows[r][c]
            if ch not in ".":
                given = su["givens"][r][c] != "."
                o.append(f'<text x="{c*cs+cs/2}" y="{r*cs+cs-10}" font-size="22" text-anchor="middle" font-family="Liberation Sans" '
                         f'font-weight="{"bold" if (given or not solution) else "normal"}" fill="{"#111" if given or not solution else "#a00"}">{ch}</text>')
    for i in range(10):
        w_ = 2.6 if i % 3 == 0 else 0.8
        o.append(f'<line x1="0" y1="{i*cs}" x2="{9*cs}" y2="{i*cs}" stroke="#111" stroke-width="{w_}"/><line x1="{i*cs}" y1="0" x2="{i*cs}" y2="{9*cs}" stroke="#111" stroke-width="{w_}"/>')
    for i in range(0, 0, 3):
        o.append(f'<line x1="0" y1="{i*cs}" x2="{9*cs}" y2="{i*cs}" stroke="#111" stroke-width="2.6"/>')
        o.append(f'<line x1="{i*cs}" y1="0" x2="{i*cs}" y2="{9*cs}" stroke="#111" stroke-width="2.6"/>')
    o.append("</svg>")
    return "".join(o)


def ns_svg(circle=False):
    cs = 26
    R, C = len(ns["grid"]), len(ns["grid"][0])
    o = [f'<svg width="{C*cs}pt" height="{R*cs}pt" viewBox="0 0 {C*cs} {R*cs}" xmlns="http://www.w3.org/2000/svg">']
    cov = set()
    for w, p in ns["placements"].items():
        dr, dc = {"E": (0, 1), "W": (0, -1), "S": (1, 0), "N": (-1, 0), "SE": (1, 1), "NW": (-1, -1), "SW": (1, -1), "NE": (-1, 1)}[p["dir"]]
        cov.update((p["row"] - 1 + dr * i, p["col"] - 1 + dc * i) for i in range(len(w)))
    msg = {(a - 1, b - 1) for a, b in ns["message_cells"]}
    for r, row in enumerate(ns["grid"]):
        for c, ch in enumerate(row):
            fill = "#fff"
            if circle:
                fill = "#ffe08a" if (r, c) in msg else ("#dfe8f2" if (r, c) in cov else "#fff")
            o.append(f'<rect x="{c*cs}" y="{r*cs}" width="{cs}" height="{cs}" fill="{fill}" stroke="none"/>')
            o.append(f'<text x="{c*cs+cs/2}" y="{r*cs+cs-8}" font-size="16" text-anchor="middle" font-family="Liberation Sans" font-weight="bold">{ch}</text>')
    o.append(f'<rect x="0" y="0" width="{C*cs}" height="{R*cs}" fill="none" stroke="#111" stroke-width="1.6"/></svg>')
    return "".join(o)


def wheel_svg():
    import math
    R, r0 = 150, 100
    o = [f'<svg width="{2*R+10}pt" height="{2*R+10}pt" viewBox="{-R-5} {-R-5} {2*R+10} {2*R+10}" xmlns="http://www.w3.org/2000/svg">']
    for i in range(26):
        a0, a1 = (i - 0.5) * 2 * math.pi / 26 - math.pi / 2, (i + 0.5) * 2 * math.pi / 26 - math.pi / 2
        pts = [(R * math.cos(a0), R * math.sin(a0)), (R * math.cos(a1), R * math.sin(a1)), (r0 * math.cos(a1), r0 * math.sin(a1)), (r0 * math.cos(a0), r0 * math.sin(a0))]
        o.append(f'<path d="M{pts[0][0]:.1f},{pts[0][1]:.1f} A{R},{R} 0 0 1 {pts[1][0]:.1f},{pts[1][1]:.1f} L{pts[2][0]:.1f},{pts[2][1]:.1f} A{r0},{r0} 0 0 0 {pts[3][0]:.1f},{pts[3][1]:.1f} Z" fill="{"#f6e3b0" if i%2 else "#fff"}" stroke="#111" stroke-width="1.2"/>')
        am = i * 2 * math.pi / 26 - math.pi / 2
        x, y = (R + r0) / 2 * math.cos(am), (R + r0) / 2 * math.sin(am)
        o.append(f'<text x="{x:.1f}" y="{y+6:.1f}" font-size="17" text-anchor="middle" font-family="Liberation Sans" font-weight="bold">{chr(65+i)}</text>')
    o.append(f'<text x="0" y="-8" font-size="13" text-anchor="middle" font-family="Liberation Serif" font-weight="bold">PIZZA</text><text x="0" y="12" font-size="13" text-anchor="middle" font-family="Liberation Serif" font-weight="bold">WHEEL</text></svg>')
    return "".join(o)


def fields(title, extra=""):
    rows = "".join(f"<tr><td style='width:36%'>{a}</td><td>{b}</td></tr>" for a, b in [
        ("Finished it?", "&#9633; Yes &nbsp; &#9633; Partly &nbsp; &#9633; No"),
        ("Start time / stop time", "<span class='line' style='width:80pt'></span> / <span class='line' style='width:80pt'></span>"),
        ("Difficulty (1 easy &ndash; 5 very hard)", "1 &nbsp; 2 &nbsp; 3 &nbsp; 4 &nbsp; 5"),
        ("Legibility of print (1 poor &ndash; 5 great)", "1 &nbsp; 2 &nbsp; 3 &nbsp; 4 &nbsp; 5"),
        ("Enjoyment (1 &ndash; 5)", "1 &nbsp; 2 &nbsp; 3 &nbsp; 4 &nbsp; 5"),
        ("Anything ambiguous or unfair? (clue, rule, answer with two readings)", "<br><br><br>"),
        ("Did you get stuck? Where, and how did you get unstuck?", "<br><br><br>")])
    return f"<h2>{title}</h2><table>{rows}</table>{extra}"


def pack():
    p = []
    p.append(f"""<div class="page"><h1>THE UNDERGROUND PRESS &mdash; PUZZLE DOJO</h1><p class="sub">Issue 001 playtest pack &middot; Sheet for solvers</p>
<div class="box"><b>Thank you for testing.</b> You will solve four puzzles on paper. Please:<ul class="small">
<li>Use a pencil or pen, no phone, no web search, no help from anyone.</li><li>Write your start and stop time on the record page.</li>
<li>If something is unclear, circle it and write what confused you. Confusion is useful information.</li>
<li>Stuck for more than ten minutes? Note where, then keep going or skip.</li></ul></div>
<p>The four puzzles are: <b>1 Crossword</b>, <b>2 Sudoku</b>, <b>3 Neighborhood Search</b>, <b>4 Pizza Cipher</b>. Do them in any order.</p>
<p class="small">Your answers are checked against a separate facilitator key. Nothing in this pack contains solutions.</p>
<p class="small">Tester name (optional): <span class="line"></span> &nbsp; Date: <span class="line" style="width:90pt"></span> &nbsp; Usually solves puzzles: &#9633; never &#9633; sometimes &#9633; often</p></div>""")
    p.append(f"""<div class="page"><h2>1 &middot; The Underground Crossword</h2><p class="sub">Fill the white squares. Numbers in parentheses show how many letters.</p>{crossword_svg()}{clues_html()}</div>""")
    p.append(f"""<div class="page"><h2>2 &middot; Sudoku</h2><p class="sub">Fill every square so each row, each column and each 3 &times; 3 box holds the digits 1 to 9 once.</p>{sudoku_svg(su["givens"])}
<p class="small">There is exactly one solution. You never need to guess.</p></div>""")
    words = "".join(f"<div>{E(w)}</div>" for w in sorted(ns["words"]))
    p.append(f"""<div class="page"><h2>3 &middot; Neighborhood Search</h2><p class="sub">Find and circle all 16 words. Words run in any of eight directions, forwards or backwards.</p>{ns_svg()}
<div class="words">{words}</div>
<div class="box small"><b>The secret message.</b> {E(ns['rule'].split('Then')[1].strip().capitalize()) if False else 'When every word is circled, look at the letters that are <u>not</u> part of any word. In each row, the <b>first</b> unused letter (reading left to right) is one letter of the message. Read the rows from top to bottom.'}
<div class="ans">{''.join('<span></span>' for _ in range(12))}</div></div></div>""")
    ct = "<br>".join(E(x) for x in pc["ciphertext_lines"])
    p.append(f"""<div class="page"><h2>4 &middot; The Pizza Cipher</h2><p class="sub">A secret note slid under the door. Decode it with the pizza wheel.</p>
<div style="display:flex;gap:18pt;align-items:center">{wheel_svg()}<div><p style="font-size:11pt;margin:0 0 8pt"><b>Move each coded letter three slices backward</b> (counter-clockwise) around the wheel. Example: S &rarr; P, K &rarr; H. Leave spaces as they are.</p>
<div style="font:bold 20pt 'Liberation Mono',monospace;letter-spacing:2pt;line-height:1.6;border:1.5pt solid #111;padding:10pt">{ct}</div>
<p class="small">Your decoded message:</p><p><span class="line" style="width:260pt"></span></p><p><span class="line" style="width:260pt"></span></p></div></div></div>""")
    p.append(f"""<div class="page"><h1>PLAYTEST RECORD</h1><p class="sub">One block per puzzle. Be honest; harsh is helpful.</p>{fields("1 Crossword")}{fields("2 Sudoku")}</div>""")
    p.append(f"""<div class="page"><h1>PLAYTEST RECORD (continued)</h1>{fields("3 Neighborhood Search", "<p class='small'>Did the secret-message rule make sense without help? &#9633; Yes &#9633; Needed re-reading &#9633; No</p>")}{fields("4 Pizza Cipher", "<p class='small'>Was the wheel and direction clear? &#9633; Yes &#9633; Needed re-reading &#9633; No</p>")}
<p class="small">Overall: would you read a set like this every issue? &#9633; Yes &#9633; Maybe &#9633; No. &nbsp; Comments: <span class="line" style="width:300pt"></span></p></div>""")
    return f"<html><head><meta charset='utf-8'><style>{CSS}</style></head><body>{''.join(p)}</body></html>"


def keys_md():
    L = ["# Original-v1 answer keys (facilitator only)", "", "**Do not hand to testers.** Generated from `data/*.json` by `build_pack.py`. Not a publication approval.", ""]
    L += ["## 1 Crossword", "", "Grid (`#` = blank):", "", "```"] + xw["grid"] + ["```", "", "| # | Dir | Answer | Clue | Source kind |", "|---|---|---|---|---|"]
    for e in sorted(xw["entries"], key=lambda e: (e["dir"], e["number"])):
        L.append(f"| {e['number']} | {e['dir']} | {e['answer']} | {e['clue']} | {e['kind']} |")
    L += ["", "## 2 Sudoku", "", f"Seed {su['seed']}, {su['clue_count']} givens, rated **{su['difficulty']}**, human-solvable without guessing: {su['human_solvable_without_guessing']}; technique steps: `{json.dumps(su['technique_steps'])}`.", "", "```"] + su["solution"] + ["```", "",
          "## 3 Neighborhood Search", "", f"Message: **{ns['message']}** (first unused letter in each row, top to bottom). Message cells (row, col): {ns['message_cells']}.", "", "| Word | Start (row, col) | Direction |", "|---|---|---|"]
    for w, p in ns["placements"].items():
        L.append(f"| {w} | {p['row']}, {p['col']} | {p['dir']} |")
    L += ["", "```"] + ns["grid"] + ["```", "", "## 4 Pizza Cipher", "", "Plain text: " + " / ".join(pc["plaintext_lines"]), "", f"Ciphertext: {' / '.join(pc['ciphertext_lines'])}; shift {pc['shift']}.", "", f"Source for destination: {pc['provenance']['source']}.", ""]
    return "\n".join(L)


def keys_html():
    clue_rows = "".join(f"<div><b>{e['number']}{e['dir']}</b> {e['answer']} &mdash; {E(e['clue'])}</div>" for e in sorted(xw["entries"], key=lambda e: (e["dir"], e["number"])))
    return f"""<html><head><meta charset='utf-8'><style>{CSS}</style></head><body>
<div class="page"><h1>ANSWER KEYS &mdash; FACILITATOR ONLY</h1><p class="sub">Original-v1 candidates &middot; not a publication approval</p><h2>1 Crossword</h2>{crossword_svg(True)}<div class="clues" style="font-size:8pt;margin-top:6pt">{clue_rows}</div></div>
<div class="page"><h2>2 Sudoku (answers in red)</h2>{sudoku_svg(su["solution"], True)}<p class="small">Seed {su['seed']} &middot; {su['clue_count']} givens &middot; rated {su['difficulty']} &middot; steps {json.dumps(su['technique_steps'])}</p>
<h2>3 Neighborhood Search (words blue, message letters gold)</h2>{ns_svg(True)}<p class="small">Message: <b>{ns['message']}</b></p>
<h2>4 Pizza Cipher</h2><p><b>{' / '.join(pc['plaintext_lines'])}</b> &nbsp;(shift {pc['shift']})</p></div></body></html>"""


if __name__ == "__main__":
    open(f"{OUT}/ANSWER_KEYS.md", "w").write(keys_md())
    if "--md-only" in sys.argv:   # no Chromium: answer-key Markdown only
        print("built", OUT, "(ANSWER_KEYS.md only)"); sys.exit(0)
    with sync_playwright() as pw:
        b = pw.chromium.launch()
        for name, h in (("PLAYTEST_PACK", pack()), ("ANSWER_KEYS", keys_html())):
            pg = b.new_page()
            pg.set_content(h)
            pg.pdf(path=f"{OUT}/{name}.pdf", format="Letter", print_background=True, margin={"top": "0.5in", "bottom": "0.5in", "left": "0.5in", "right": "0.5in"})
        b.close()
    print("built", OUT)
