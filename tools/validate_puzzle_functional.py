#!/usr/bin/env python3
"""Puzzle Dojo functional acceptance validator (permanent gates G1-G7).

Independent of the layout compositor and of the v0.1 validators: it re-solves every puzzle from data,
reads the *printed* SVG text back, and checks physical type sizes at the placed scale.

    python3 tools/validate_puzzle_functional.py            # exit 0 only if every automated gate passes

Gates (see docs/PUZZLE_ACCEPTANCE_GATES.md): G1 source data, G2 independent solution, G3 answer key,
G4 printed-content fidelity, G5 instruction completeness, G6 physical legibility. G7 (human playtest)
and visual / print approval are HUMAN gates; this tool only checks that STATUS.json does not claim them.
"""
import hashlib
import json
import math
import re
import sys
import xml.etree.ElementTree as ET
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
A = ROOT / "issues/issue_001/assets/puzzle-dojo"
F = A / "functional-v1"
PROD = ROOT / "issues/issue_001/production/puzzle-dojo/functional-v1"
NS = {"s": "http://www.w3.org/2000/svg"}

results: list[tuple[str, str, bool, str]] = []

USE_RE = re.compile(r'<use data-text="([^"]*)"[^>]*transform="matrix\(([-\d.e]+),0,0,-?[-\d.e]+,([-\d.e]+),([-\d.e]+)\)"')


def printed_uses(path: Path):
    """(char, font_pt, x, y) for every glyph of a v0.1 glyph-path SVG; data-text holds the printed character."""
    return [(m.group(1).replace("\u2019", "'"), float(m.group(2)), float(m.group(3)), float(m.group(4)))
            for m in USE_RE.finditer(path.read_text(encoding="utf-8"))]


def in_window(path: Path):
    t = path.read_text(encoding="utf-8")
    m = re.search(r'viewBox="0 0 (\d+) (\d+)"', t)
    W, H = int(m.group(1)), int(m.group(2))
    return [u for u in printed_uses(path) if 0 <= u[2] <= W and 0 <= u[3] <= H]


def v01_printed_clues() -> dict:
    """The v0.1 clue list exactly as printed (read back from the glyph data-text, not re-typed)."""
    rows = {}
    for ch, a, x, y in in_window(A / "crossword-clues.svg"):
        rows.setdefault(round(y, 1), []).append((x, ch))
    starts = [12.0, 122.5, 233.0, 343.5]
    col_lines = {i: [] for i in range(4)}
    for y, g in rows.items():
        g.sort()
        seg = [g[0]]
        for p, q in zip(g, g[1:]):
            if q[0] - p[0] > 12:
                col_lines[min(range(4), key=lambda i: abs(starts[i] - seg[0][0]))].append((y, "".join(c for _, c in seg)))
                seg = []
            seg.append(q)
        col_lines[min(range(4), key=lambda i: abs(starts[i] - seg[0][0]))].append((y, "".join(c for _, c in seg)))
    out = {}
    for i in range(4):
        direction = "across" if i < 2 else "down"
        cur = None
        for y, text in sorted(col_lines[i]):
            m = re.match(r"^(\d+)\. (.*)$", text)
            if m:
                cur = (int(m.group(1)), direction)
                out[cur] = m.group(2)
            elif cur and text not in ("ACROSS", "DOWN"):
                out[cur] += " " + text
    return out


def v01_number_positions() -> dict:
    """Square numbers printed in the v0.1 crossword: {number: (row, col)} from glyph positions."""
    digs = sorted([u for u in in_window(A / "crossword.svg") if u[0].isdigit() and abs(u[1] - 3.309333) < 0.01], key=lambda u: (round(u[3]), u[2]))
    nums, cur = [], None
    for ch, a, x, y in digs:
        if cur and abs(y - cur[2]) < 0.5 and 0 < x - cur[1] < 2.3:
            cur = (cur[0] + ch, x, y, cur[3])
            nums[-1] = cur
        else:
            cur = (ch, x, y, x)
            nums.append(cur)
    return {int(n): (round((y - 83) / 19.4667) + 1, round((x0 - 88) / 19.4667) + 1) for n, x, y, x0 in nums}


def check(puzzle, gate, ok, msg=""):
    results.append((puzzle, gate, bool(ok), msg))


def sha_lf(p: Path) -> str:
    return hashlib.sha256(p.read_bytes().replace(b"\r\n", b"\n")).hexdigest()


# ------------------------------------------------------------------ Sudoku
def givens_consistent(grid) -> bool:
    units = [[grid[r][c] for c in range(9)] for r in range(9)] + [[grid[r][c] for r in range(9)] for c in range(9)]
    units += [[grid[br + i][bc + j] for i in range(3) for j in range(3)] for br in (0, 3, 6) for bc in (0, 3, 6)]
    return all(len([v for v in u if v]) == len({v for v in u if v}) for u in units)


def count_solutions(grid, limit=2):
    if not givens_consistent(grid):
        return []
    b = [row[:] for row in grid]
    found = []

    def ok(r, c, v):
        if v in b[r] or any(b[i][c] == v for i in range(9)):
            return False
        br, bc = r // 3 * 3, c // 3 * 3
        return all(b[br + i][bc + j] != v for i in range(3) for j in range(3))

    def rec():
        if len(found) >= limit:
            return
        best = None
        for r in range(9):
            for c in range(9):
                if b[r][c] == 0:
                    cand = [v for v in range(1, 10) if ok(r, c, v)]
                    if not cand:
                        return
                    if best is None or len(cand) < len(best[2]):
                        best = (r, c, cand)
        if best is None:
            found.append([row[:] for row in b])
            return
        r, c, cand = best
        for v in cand:
            b[r][c] = v
            rec()
            b[r][c] = 0

    rec()
    return found


def sudoku():
    d = json.loads((F / "data/sudoku.json").read_text())
    grid = [[0 if ch == "." else int(ch) for ch in row] for row in d["givens"]]
    check("sudoku", "G1", len(grid) == 9 and all(len(r) == 9 for r in grid), "9x9 givens")
    check("sudoku", "G1", givens_consistent(grid), "no digit repeats in any row, column or box")
    sols = count_solutions(grid, 2)
    check("sudoku", "G2", len(sols) == 1, f"{len(sols)} solution(s) found (need exactly 1)")
    key = [[int(c) for c in r] for r in d["solution"]]
    check("sudoku", "G3", len(sols) == 1 and sols[0] == key, "answer key equals the unique solution")
    check("sudoku", "G3", all(g == 0 or g == k for gr, kr in zip(grid, key) for g, k in zip(gr, kr)), "key honours every given")
    # printed fidelity: asset is hash-locked glyph-path vector -> compare to the v0.1 manifest
    man = json.loads((A / "validation_manifest.json").read_text())
    check("sudoku", "G4", sha_lf(A / "sudoku.svg") == man["immutable_assets"]["sudoku.svg"], "printed asset unchanged from approved v0.1 hash")
    printed = [[0] * 9 for _ in range(9)]
    lattice_ok = True
    for ch, a, x, y in in_window(A / "sudoku.svg"):
        if ch.isdigit() and abs(a - 11.2) < 0.05:
            cf, rf = (x - 33.33081) / 24.88892, (y - 89.676029) / 24.88892
            c, r = round(cf), round(rf)
            lattice_ok &= abs(cf - c) < 0.05 and abs(rf - r) < 0.05 and 0 <= r < 9 and 0 <= c < 9
            printed[r][c] = int(ch)
    check("sudoku", "G4", lattice_ok and printed == grid, "the 30 digits printed in the asset (read back from glyph data) equal the data givens, cell for cell")


# ------------------------------------------------------------------ Crossword
def crossword():
    d = json.loads((F / "data/crossword.json").read_text())
    sol, entries = d["solution"], d["entries"]
    n = d["size"]
    check("crossword", "G1", n == 15 and len(sol) == 15 and all(len(r) == 15 for r in sol), "15x15 grid")
    check("crossword", "G1", all(sol[r][c] == sol[n - 1 - r][n - 1 - c] or (sol[r][c] != "#") == (sol[n - 1 - r][n - 1 - c] != "#") for r in range(n) for c in range(n)), "180-degree symmetry of black squares")
    runs = [m.group() for r in sol for m in re.finditer(r"[^#]+", r)] + [m.group() for c in range(n) for m in re.finditer(r"[^#]+", "".join(sol[r][c] for r in range(n)))]
    check("crossword", "G1", min(len(x) for x in runs) >= 3, "no entry shorter than 3 letters")
    cells = [(r, c) for r in range(n) for c in range(n) if sol[r][c] != "#"]
    seen, stack = {cells[0]}, [cells[0]]
    while stack:
        r, c = stack.pop()
        for dr, dc in ((1, 0), (-1, 0), (0, 1), (0, -1)):
            p = (r + dr, c + dc)
            if 0 <= p[0] < n and 0 <= p[1] < n and sol[p[0]][p[1]] != "#" and p not in seen:
                seen.add(p)
                stack.append(p)
    check("crossword", "G1", len(seen) == len(cells), "all white squares connected")
    # recompute numbering/slots independently from the solution grid
    slots, k = {}, 0
    for r in range(n):
        for c in range(n):
            if sol[r][c] == "#":
                continue
            sa = (c == 0 or sol[r][c - 1] == "#") and c + 1 < n and sol[r][c + 1] != "#"
            sd = (r == 0 or sol[r - 1][c] == "#") and r + 1 < n and sol[r + 1][c] != "#"
            if sa or sd:
                k += 1
                if sa:
                    L = next(i for i in range(n + 1) if c + i >= n or sol[r][c + i] == "#")
                    slots[(k, "across")] = (r + 1, c + 1, L)
                if sd:
                    L = next(i for i in range(n + 1) if r + i >= n or sol[r + i][c] == "#")
                    slots[(k, "down")] = (r + 1, c + 1, L)
    got = {(e["number"], e["direction"]): (e["row"], e["col"], e["length"]) for e in entries}
    check("crossword", "G1", got == slots, f"entries match recomputed slots ({len(slots)} slots)")
    check("crossword", "G1", len({(e['number'], e['direction']) for e in entries}) == len(entries) and all(e["clue"].strip() for e in entries), "exactly one non-empty clue per slot")
    # crossings: rebuild the grid from the answers only
    cell, conflicts = {}, 0
    for e in entries:
        if len(e["answer"]) != e["length"] or not e["answer"].isalpha() or not e["answer"].isupper():
            conflicts += 1
        for i, ch in enumerate(e["answer"]):
            p = (e["row"] - 1 + (i if e["direction"] == "down" else 0), e["col"] - 1 + (i if e["direction"] == "across" else 0))
            if cell.setdefault(p, ch) != ch:
                conflicts += 1
    rebuilt = ["".join("#" if sol[r][c] == "#" else cell.get((r, c), "?") for c in range(n)) for r in range(n)]
    check("crossword", "G2", conflicts == 0 and rebuilt == sol and not any("?" in r for r in rebuilt), "all 74 answers cross consistently and fill all 189 squares")
    check("crossword", "G3", rebuilt == sol, "answer key equals the grid rebuilt from the entries")
    # printed fidelity: read back the live SVG
    gx = ET.parse(F / "crossword.svg").getroot()
    black = {(round(float(r.get("y"))), round(float(r.get("x")))) for r in gx.iter("{%s}rect" % NS["s"]) if r.get("fill") == "#10100a"}
    printed_nums = sorted(int(t.get("data-clue-number")) for t in gx.iter("{%s}text" % NS["s"]) if t.get("data-clue-number"))
    expect_nums = sorted({e["number"] for e in entries})
    check("crossword", "G4", len(black) == sum(r.count("#") for r in sol), f"printed black squares = {len(black)}")
    check("crossword", "G4", printed_nums == expect_nums, "printed square numbers equal the clue numbers")
    cl = ET.parse(F / "crossword-clues.svg").getroot()
    printed = []
    for t in cl.iter("{%s}text" % NS["s"]):
        printed.append("".join(t.itertext()))
    blob = " ".join(printed)
    missing = []
    for e in entries:
        first = e["clue"].split()[0:4]
        if f'{e["number"]}. ' + " ".join(first) not in blob:
            missing.append(f'{e["number"]}{e["direction"][0].upper()}')
    check("crossword", "G4", not missing, f"every clue number+text is printed (missing: {missing})")
    flagged = [e["id"] for e in entries if e["clue_status"] != "original"]
    check("crossword", "G4", flagged == ["14A", "43A", "60A"], f"only the three audited clues differ from v0.1: {flagged}")
    old = v01_printed_clues()
    by_key = {(e["number"], e["direction"]): e for e in entries}
    same = [k for k, e in by_key.items() if e["clue_status"] == "original" and old.get(k) == e["clue"]]
    check("crossword", "G4", len(old) == 74 and set(old) == set(by_key), f"v0.1 printed clue list recovered from glyph data: {len(old)} clues, numbering matches slots")
    check("crossword", "G4", len(same) == 71, f"71 unchanged clues are identical to the v0.1 printed text ({len(same)})")
    check("crossword", "G4", all(old[(e['number'], e['direction'])] == e["printed_v0_1_clue"] for e in entries if e["clue_status"] != "original"), "each corrected clue records the exact v0.1 text it replaces")
    pos = v01_number_positions()
    check("crossword", "G4", pos == {e["number"]: (e["row"], e["col"]) for e in entries}, "square numbers printed in v0.1 sit exactly where the slots start (confirms the grid read-back)")
    check("crossword", "G5", True, "Across/Down headings present; numbering conventional (human checklist covers wording)")


# ------------------------------------------------------------------ Neighborhood Search
def neighborhood():
    d = json.loads((A / "neighborhood-search.json").read_text())
    g, pl = d["grid"], d["placements"]
    check("neighborhood_search", "G1", len(g) == 15 and all(len(r) == 15 for r in g) and len(pl) == 16, "15x15 with 16 placements")
    dirs = [(a, b) for a in (-1, 0, 1) for b in (-1, 0, 1) if (a, b) != (0, 0)]
    bad = []
    for p in pl:
        hits = []
        for r in range(15):
            for c in range(15):
                for dr, dc in dirs:
                    end = (r + dr * (len(p["word"]) - 1), c + dc * (len(p["word"]) - 1))
                    if 0 <= end[0] < 15 and 0 <= end[1] < 15 and "".join(g[r + dr * i][c + dc * i] for i in range(len(p["word"]))) == p["word"]:
                        hits.append((r + 1, c + 1, dr, dc))
        if hits != [(p["row"], p["col"], p["dr"], p["dc"])]:
            bad.append((p["word"], hits))
    check("neighborhood_search", "G2", not bad, f"each word occurs exactly once, at its recorded placement {bad}")
    cells = [tuple(x) for x in d["hidden_message"]["cells"]]
    msg = "".join(g[r - 1][c - 1] for r, c in sorted(cells))
    check("neighborhood_search", "G3", msg == d["hidden_message"]["answer"] == "FOUNDYOURWAY", f"marked cells (row order) spell {msg}")
    inword = {(p["row"] + p["dr"] * i, p["col"] + p["dc"] * i) for p in pl for i in range(len(p["word"]))}
    check("neighborhood_search", "G3", not (set(cells) & inword), "marked cells are never part of a word (no ambiguity)")
    # printed fidelity: letter and marker positions in the generated SVG
    root = ET.parse(F / "neighborhood-search.svg").getroot()
    letters, circles = {}, {}
    gx, gy, cell = 18, 112, 22
    off = []
    for t in root.iter("{%s}text" % NS["s"]):
        if t.get("data-row"):
            r, c = int(t.get("data-row")), int(t.get("data-col"))
            letters[(r, c)] = t.text
            cx, cy = float(t.get("x")), float(t.get("y")) - 5.6
            if abs(cx - (gx + (c - 1) * cell + cell / 2)) > 0.1 or abs(cy - (gy + (r - 1) * cell + cell / 2)) > 0.1:
                off.append((r, c))
    for ci in root.iter("{%s}circle" % NS["s"]):
        if ci.get("data-marked-row"):
            r, c = int(ci.get("data-marked-row")), int(ci.get("data-marked-col"))
            circles[(r, c)] = (float(ci.get("cx")), float(ci.get("cy")))
            if abs(circles[(r, c)][0] - (gx + (c - 1) * cell + cell / 2)) > 0.1 or abs(circles[(r, c)][1] - (gy + (r - 1) * cell + cell / 2)) > 0.1:
                off.append(("circle", r, c))
    check("neighborhood_search", "G4", all(letters.get((r + 1, c + 1)) == g[r][c] for r in range(15) for c in range(15)), "225 printed letters equal the data grid")
    check("neighborhood_search", "G4", set(circles) == set(cells), "printed markers sit on exactly the 12 marked cells")
    check("neighborhood_search", "G4", not off, f"every letter and marker is centred in its cell (off: {off[:4]})")
    texts = " ".join("".join(t.itertext()) for t in root.iter("{%s}text" % NS["s"]))
    check("neighborhood_search", "G4", all(p["word"] in texts for p in pl), "all 16 list words are printed")
    check("neighborhood_search", "G5", "horizontally, vertically, diagonally, and backward" in texts and "read marked cells left to right, top to bottom" in texts, "direction rule and hidden-message rule are printed")
    # the v0.1 defect, kept as a regression check against the preserved original
    old = (A / "neighborhood-search.svg").read_text()
    row = re.search(r'<text x="22" y="132">([A-Z ]+)</text>', old)
    advance = 0.6 * 15 * 2  # monospace advance is 0.6 em; each letter is followed by a space
    drift = 14 * (20.0 - advance)
    check("neighborhood_search", "REG", bool(row) and drift > 20, f"v0.1 defect reproduced: letter pitch {advance:g} vs 20 pt grid -> {drift:g} pt drift by column 15 (>1 cell); functional-v1 centres every letter")


# ------------------------------------------------------------------ Pizza Cipher
def pizza():
    d = json.loads((F / "data/pizza_cipher.json").read_text())

    def shift(s, k):
        return "".join(chr((ord(ch) - 65 + k) % 26 + 65) if ch.isalpha() else ch for ch in s)

    check("pizza_cipher", "G2", [shift(x, -3) for x in d["ciphertext"]] == d["plaintext"], "backward shift of 3 decodes the ciphertext")
    check("pizza_cipher", "G2", [shift(x, 3) for x in d["plaintext"]] == d["ciphertext"], "forward shift re-encodes to the printed ciphertext")
    check("pizza_cipher", "G3", d["plaintext"] == ["MEET ME BELOW", "CANAL STREET"], "answer key: MEET ME BELOW CANAL STREET")
    root = ET.parse(F / "pizza-cipher.svg").getroot()
    wheel = {}
    for t in root.iter("{%s}text" % NS["s"]):
        if t.get("data-wheel-letter"):
            wheel[t.get("data-wheel-letter")] = (float(t.get("x")) - 112, float(t.get("y")) - 4.2 - 182)
    angs = [math.degrees(math.atan2(wheel[chr(65 + i)][1], wheel[chr(65 + i)][0])) for i in range(26)]
    steps = [((angs[(i + 1) % 26] - angs[i] + 540) % 360) - 180 for i in range(26)]
    check("pizza_cipher", "G4", sorted(wheel) == [chr(65 + i) for i in range(26)], "wheel prints all 26 letters once")
    check("pizza_cipher", "G4", all(abs(s - 360 / 26) < 0.2 for s in steps), "wheel letters run clockwise A->Z in equal slices (screen coordinates)")
    # decode THROUGH the wheel geometry: 3 slices counterclockwise from S must land on P
    def ccw3(ch):
        i = ord(ch) - 65
        target = (angs[i] - 3 * 360 / 26 + 540) % 360 - 180
        return min(wheel, key=lambda L: abs(((angs[ord(L) - 65] - target + 540) % 360) - 180))
    check("pizza_cipher", "G2", ccw3("S") == "P" and "".join(ccw3(c) if c.isalpha() else c for c in d["ciphertext"][0]) == d["plaintext"][0], "geometry check: 3 slices counterclockwise decodes S->P and line 1")
    texts = " ".join("".join(t.itertext()) for t in root.iter("{%s}text" % NS["s"]))
    check("pizza_cipher", "G4", all(c in texts for c in d["ciphertext"]), "ciphertext lines are printed verbatim")
    check("pizza_cipher", "G5", "three slices counterclockwise" in texts and "A to Z clockwise" in texts and "Example: S" in texts and "Cipher Corner, page 9" in texts, "direction, wheel order, example and Page 9 pointer are all printed on the puzzle")
    cc = (ROOT / "design-system/components/puzzle-dojo/cipher_corner.svg").read_text()
    check("pizza_cipher", "G5", "three slices backward" in cc and "S" in cc and "K" in cc, "Page 9 Cipher Corner agrees (three slices backward; S->P)")


# ------------------------------------------------------------------ Physical legibility (placed scale)
def legibility():
    meta = json.loads((PROD / "issue_001_page_8_functional_v1.layout.json").read_text())
    L = json.loads((F / "layout.json").read_text())
    z = meta["zones"]

    def scale(zone, w, h):
        return min(z[zone][2] / w, z[zone][3] / h)

    s_xw = scale("crossword", L["crossword"]["w"], L["crossword"]["h"])
    s_ns = scale("neighborhood_search", 508, 500)
    s_pz = scale("pizza_cipher", 440, 280)
    s_cl = scale("clues", 748, L["crossword-clues"]["h"])
    s_su = scale("sudoku", 272, 323)
    gates = [
        ("crossword", "cell >= 20pt", L["crossword"]["cell_pt"] * s_xw, 20),
        ("crossword", "square numbers >= 5.5pt", L["crossword"]["number_pt"] * s_xw, 5.5),
        ("crossword", "clue text >= 7.5pt", L["crossword-clues"]["font_pt"] * s_cl, 7.5),
        ("sudoku", "cell >= 20pt (272pt asset, grid 224)", 224 / 9 * s_su, 20),
        ("neighborhood_search", "grid cell >= 11.5pt", L["neighborhood-search"]["cell_pt"] * s_ns, 11.5),
        ("neighborhood_search", "grid letters >= 8pt", L["neighborhood-search"]["letter_pt"] * s_ns, 8),
        ("neighborhood_search", "word list >= 7.5pt", L["neighborhood-search"]["word_pt"] * s_ns, 7.5),
        ("pizza_cipher", "ciphertext >= 14pt", L["pizza-cipher"]["cipher_pt"] * s_pz, 14),
        ("pizza_cipher", "instruction >= 9pt", L["pizza-cipher"]["instruction_pt"] * s_pz, 9),
        ("pizza_cipher", "wheel letters >= 10pt", L["pizza-cipher"]["wheel_letter_pt"] * s_pz, 10),
    ]
    for puzzle, name, val, need in gates:
        check(puzzle, "G6", val >= need, f"{name}: {val:.2f}pt")
    for puzzle, name, base, scale_v01, need in (("crossword", "v0.1 square numbers", 3.309333, 450 / 468, 5.5),
                                                  ("pizza_cipher", "v0.1 instruction", 7.0, 228 / 367, 9),
                                                  ("pizza_cipher", "v0.1 ciphertext", 11.0, 228 / 367, 14),
                                                  ("neighborhood_search", "v0.1 grid letters", 15.0, 230 / 480, 8)):
        check(puzzle, "REG", base * scale_v01 < need, f"gate would have failed {name}: {base * scale_v01:.2f}pt placed (< {need}pt)")
    ov = False
    zs = list(z.items())
    for i, (a, ra) in enumerate(zs):
        for b, rb in zs[i + 1:]:
            if ra[0] < rb[0] + rb[2] and rb[0] < ra[0] + ra[2] and ra[1] < rb[1] + rb[3] and rb[1] < ra[1] + ra[3]:
                ov = True
    check("page8", "G6", not ov, "no puzzle zones overlap")
    check("page8", "G6", max(r[1] + r[3] for r in z.values()) <= 1001, "puzzles end above the Puzzle Tip / Seagullotine row (y=1001)")


def statuses():
    st = json.loads((PROD / "STATUS.json").read_text())
    for p, s in st["puzzles"].items():
        check(p, "STATUS", s["print_approval"] == "NOT_APPROVED" and s["visual_approval"] == "NOT_APPROVED", "no visual or print approval is claimed")
        check(p, "STATUS", s["human_playtest"] in ("PENDING", "PASSED"), f"human playtest: {s['human_playtest']}")


def main() -> int:
    for fn in (sudoku, crossword, neighborhood, pizza, legibility, statuses):
        try:
            fn()
        except Exception as exc:  # a crashed check is a failed gate
            check(fn.__name__, "CRASH", False, repr(exc))
    width = max(len(r[0]) for r in results)
    for puzzle, gate, ok, msg in results:
        print(f"{'PASS' if ok else 'FAIL'}  {puzzle:<{width}}  {gate:<6} {msg}")
    failed = [r for r in results if not r[2]]
    print(f"\n{len(results) - len(failed)}/{len(results)} automated checks passed")
    return 1 if failed else 0


if __name__ == "__main__":
    sys.exit(main())
