#!/usr/bin/env python3
"""Puzzle Dojo functional-v1: regenerate the Issue 001 puzzle artwork from data.

Why this exists (see issues/issue_001/production/puzzle-dojo/functional-v1/FAILURE_REPORT.md):
the v0.1 Neighborhood Search, Pizza Cipher and Crossword assets did not work for a human solver.
Sudoku is unchanged and is linked from the original hash-locked asset.

Outputs (deterministic, live text, plain SVG) go to issues/issue_001/assets/puzzle-dojo/functional-v1/:
  crossword.svg, crossword-clues.svg, neighborhood-search.svg, pizza-cipher.svg

The originals under issues/issue_001/assets/puzzle-dojo/ are never touched.
Layout notes are exported to layout.json so build_page8.py and the validator share the numbers.
"""
import json
import math
from pathlib import Path
from xml.sax.saxutils import escape

from PIL import ImageFont

ROOT = Path(__file__).resolve().parents[3]
ASSETS = ROOT / "issues/issue_001/assets/puzzle-dojo"
OUT = ASSETS / "functional-v1"
DATA = OUT / "data"

SANS = "Helvetica, Arial, 'Liberation Sans', sans-serif"
SERIF = "Georgia, 'Times New Roman', 'Liberation Serif', serif"
MONO = "'Courier New', 'Liberation Mono', monospace"
PAPER, INK, GREEN, RED, CREAM = "#e8d6a8", "#17130f", "#103726", "#8a2118", "#f1e2b6"
_REG = "/usr/share/fonts/truetype/liberation/LiberationSans-Regular.ttf"
_BOLD = "/usr/share/fonts/truetype/liberation/LiberationSans-Bold.ttf"


def _w(text: str, size: float, bold=False) -> float:
    return ImageFont.truetype(_BOLD if bold else _REG, 100).getlength(text) * size / 100.0


def _svg(w, h, body, title):
    return (f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {w} {h}" width="{w}" height="{h}" '
            f'role="img"><title>{escape(title)}</title>{body}</svg>\n')


def crossword() -> tuple[str, dict]:
    d = json.loads((DATA / "crossword.json").read_text())
    W, H, cell = 468, 380, 21
    gx, gy = (W - 15 * cell) / 2, 52
    nums = {(e["row"], e["col"]): e["number"] for e in d["entries"]}
    b = [f'<rect x=".75" y=".75" width="{W-1.5}" height="{H-1.5}" fill="{PAPER}" stroke="{INK}" stroke-width="1.5"/>',
         f'<rect x=".75" y=".75" width="{W-1.5}" height="26" fill="{GREEN}"/>',
         f'<text x="{W/2}" y="20" text-anchor="middle" font-family="{SANS}" font-weight="700" font-size="17" '
         f'letter-spacing="1" fill="{CREAM}">CROSSWORD</text>',
         f'<text x="{W/2}" y="43" text-anchor="middle" font-family="{SERIF}" font-style="italic" font-weight="700" '
         f'font-size="12" fill="{INK}">{escape(d["subtitle"])}</text>']
    for r in range(15):
        for c in range(15):
            x, y = gx + c * cell, gy + r * cell
            if d["solution"][r][c] == "#":
                b.append(f'<rect x="{x}" y="{y}" width="{cell}" height="{cell}" fill="#10100a"/>')
            else:
                b.append(f'<rect x="{x}" y="{y}" width="{cell}" height="{cell}" fill="#fffdf5" stroke="{INK}" stroke-width=".6"/>')
                if (r + 1, c + 1) in nums:
                    b.append(f'<text x="{x+1.8}" y="{y+7.4}" font-family="{SANS}" font-size="6.2" font-weight="700" '
                             f'fill="{INK}" data-clue-number="{nums[(r+1, c+1)]}">{nums[(r+1, c+1)]}</text>')
    b.append(f'<rect x="{gx}" y="{gy}" width="{15*cell}" height="{15*cell}" fill="none" stroke="{INK}" stroke-width="1.8"/>')
    return _svg(W, H, "".join(b), "Crossword: The Bridge Builder"), {"w": W, "h": H, "cell_pt": cell, "number_pt": 6.2}


def clues() -> tuple[str, dict]:
    d = json.loads((DATA / "crossword.json").read_text())
    W, colw, gap, fs, lh = 748, 175, 16, 8.0, 9.8
    pad_x, top = 14, 12
    colw = (W - 2 * pad_x - 3 * gap) / 4

    def wrap(text, width):
        words, lines, cur = text.split(), [], ""
        for w in words:
            t = (cur + " " + w).strip()
            if _w(t, fs) <= width or not cur:
                cur = t
            else:
                lines.append(cur)
                cur = w
        lines.append(cur)
        return lines

    cols = []
    for direction in ("across", "down"):
        items = [(f'{e["number"]}.', wrap(f'{e["number"]}. {e["clue"]}', colw)) for e in d["entries"] if e["direction"] == direction]
        total = sum(len(l) for _, l in items)
        a, acc = [], 0
        split_at = len(items)
        for i, (_, l) in enumerate(items):
            acc += len(l)
            if acc >= total / 2:
                split_at = i + 1
                break
        cols += [(direction.upper(), items[:split_at]), (direction.upper(), items[split_at:])]
    maxlines = max(sum(len(l) for _, l in c[1]) for c in cols)
    H = int(top + 16 + maxlines * lh + 12)
    b = [f'<rect x=".75" y=".75" width="{W-1.5}" height="{H-1.5}" fill="{PAPER}" stroke="{INK}" stroke-width="1.2"/>']
    for i, (title, items) in enumerate(cols):
        x = pad_x + i * (colw + gap)
        y = top + 10
        b.append(f'<text x="{x}" y="{y}" font-family="{SANS}" font-weight="700" font-size="10.5" fill="{RED}">{title}</text>')
        y += 5
        for _, lines in items:
            for ln_i, ln in enumerate(lines):
                y += lh
                if ln_i == 0 and ". " in ln:
                    n, rest = ln.split(". ", 1)
                    b.append(f'<text x="{x}" y="{y:.2f}" font-family="{SANS}" font-size="{fs}" fill="{INK}">'
                             f'<tspan font-weight="700">{n}.</tspan> {escape(rest)}</text>')
                else:
                    b.append(f'<text x="{x}" y="{y:.2f}" font-family="{SANS}" font-size="{fs}" fill="{INK}">{escape(ln)}</text>')
    return _svg(W, H, "".join(b), "Crossword clues"), {"w": W, "h": H, "font_pt": fs}


def neighborhood() -> tuple[str, dict]:
    d = json.loads((ASSETS / "neighborhood-search.json").read_text())
    W, H, cell, gx, gy = 508, 500, 22, 18, 112
    b = [f'<rect width="{W}" height="{H}" rx="10" fill="#f3ead5"/>',
         f'<rect x="8" y="8" width="{W-16}" height="{H-16}" rx="7" fill="none" stroke="#254b3c" stroke-width="4"/>',
         f'<text x="20" y="38" font-family="{SERIF}" font-size="27" font-weight="700" fill="#254b3c">Neighborhood Search</text>',
         f'<text x="20" y="62" font-family="{SANS}" font-size="13" font-weight="700" fill="#7a2933">WELCOME TO PORTLAND BENEATH PORTLAND</text>',
         f'<text x="20" y="83" font-family="{SANS}" font-size="11" fill="#222">Find the places, people, businesses, and landmarks</text>',
         f'<text x="20" y="98" font-family="{SANS}" font-size="11" fill="#222">that make our neighborhood feel like home.</text>',
         f'<rect x="{gx}" y="{gy}" width="{15*cell}" height="{15*cell}" fill="#fffaf0" stroke="#254b3c" stroke-width="2"/>']
    marked = {(r, c) for r, c in d["hidden_message"]["cells"]}
    for r in range(15):
        for c in range(15):
            cx, cy = gx + c * cell + cell / 2, gy + r * cell + cell / 2
            b.append(f'<text x="{cx}" y="{cy+5.6:.2f}" text-anchor="middle" font-family="{MONO}" font-size="16" '
                     f'font-weight="700" fill="#1d1d1d" data-row="{r+1}" data-col="{c+1}">{d["grid"][r][c]}</text>')
            if (r + 1, c + 1) in marked:
                b.append(f'<circle cx="{cx}" cy="{cy}" r="9.8" fill="none" stroke="#7a2933" stroke-width="1.7" '
                         f'data-marked-row="{r+1}" data-marked-col="{c+1}"/>')
    for i, p in enumerate(d["placements"]):
        b.append(f'<text x="368" y="{128+i*20}" font-family="{SANS}" font-size="14.5" font-weight="700" fill="#254b3c">{p["word"]}</text>')
    b.append(f'<text x="20" y="466" font-family="{SANS}" font-size="11" fill="#222">Words may run horizontally, vertically, diagonally, and backward.</text>')
    b.append(f'<text x="20" y="482" font-family="{SANS}" font-size="11" font-style="italic" fill="#7a2933">Then read marked cells left to right, top to bottom.</text>')
    return _svg(W, H, "".join(b), "Neighborhood Search"), {"w": W, "h": H, "cell_pt": cell, "letter_pt": 16, "word_pt": 14.5}


def pizza() -> tuple[str, dict]:
    d = json.loads((DATA / "pizza_cipher.json").read_text())
    W, H = 440, 280
    cx, cy, R = 112, 182, 92
    b = [f'<rect x=".75" y=".75" width="{W-1.5}" height="{H-1.5}" fill="{PAPER}" stroke="{INK}" stroke-width="1.5"/>',
         f'<rect x=".75" y=".75" width="{W-1.5}" height="26" fill="{GREEN}"/>',
         f'<text x="{W/2}" y="20" text-anchor="middle" font-family="{SANS}" font-weight="700" font-size="17" letter-spacing="1" fill="{CREAM}">PIZZA CIPHER</text>',
         f'<text x="16" y="47" font-family="{SERIF}" font-size="11.5" fill="{INK}">{escape(d["instruction_v0_1"])}</text>',
         f'<text x="16" y="62" font-family="{SERIF}" font-size="11.5" fill="{INK}">The wheel runs A to Z clockwise. Example: S → P.</text>',
         f'<text x="16" y="77" font-family="{SERIF}" font-size="11.5" font-style="italic" fill="{RED}">More help: Cipher Corner, page 9.</text>',
         f'<circle cx="{cx}" cy="{cy}" r="{R}" fill="#c98f3a" stroke="{INK}" stroke-width="1.6"/>',
         f'<circle cx="{cx}" cy="{cy}" r="{R-9}" fill="#ebbd55" stroke="#8a5a1c" stroke-width=".8"/>']
    step = 360 / 26
    for i in range(26):
        a = math.radians(-90 + i * step)
        b.append(f'<line x1="{cx+22*math.cos(a):.2f}" y1="{cy+22*math.sin(a):.2f}" x2="{cx+(R-9)*math.cos(a):.2f}" '
                 f'y2="{cy+(R-9)*math.sin(a):.2f}" stroke="{RED}" stroke-width=".9"/>')
    for i in range(26):
        a = math.radians(-90 + (i + .5) * step)
        x, y = cx + 66 * math.cos(a), cy + 66 * math.sin(a)
        b.append(f'<text x="{x:.2f}" y="{y+4.2:.2f}" text-anchor="middle" font-family="{SANS}" font-weight="700" '
                 f'font-size="12.5" fill="{INK}" data-wheel-letter="{chr(65+i)}">{chr(65+i)}</text>')
    b.append(f'<circle cx="{cx}" cy="{cy}" r="22" fill="{RED}"/>')
    b.append(f'<text x="{cx}" y="{cy-2}" text-anchor="middle" font-family="{SANS}" font-weight="700" font-size="8.5" fill="{CREAM}">BACK</text>')
    b.append(f'<text x="{cx}" y="{cy+9}" text-anchor="middle" font-family="{SANS}" font-weight="700" font-size="8.5" fill="{CREAM}">3 SLICES</text>')
    ys = [118, 178]
    for line, y in zip(d["ciphertext"], ys):
        b.append(f'<text x="232" y="{y}" font-family="{SANS}" font-weight="700" font-size="17" letter-spacing="1.4" fill="{INK}" data-cipher-line="1">{line}</text>')
        b.append(f'<line x1="232" y1="{y+26}" x2="{W-16}" y2="{y+26}" stroke="{INK}" stroke-width="1"/>')
    return _svg(W, H, "".join(b), "Pizza Cipher"), {"w": W, "h": H, "cipher_pt": 17, "instruction_pt": 11.5, "wheel_letter_pt": 12.5}


def main() -> int:
    OUT.mkdir(parents=True, exist_ok=True)
    layout = {}
    for name, fn in (("crossword", crossword), ("crossword-clues", clues),
                     ("neighborhood-search", neighborhood), ("pizza-cipher", pizza)):
        svg, meta = fn()
        (OUT / f"{name}.svg").write_text(svg, encoding="utf-8")
        layout[name] = meta
        print(f"{name}.svg  {meta}")
    (OUT / "layout.json").write_text(json.dumps(layout, indent=1) + "\n")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
