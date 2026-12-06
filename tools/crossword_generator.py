#!/usr/bin/env python3
"""Deterministic original-crossword builder (seeded; no published grid or external puzzle is consulted).

Vocabulary: tools/data/crossword_vocab.psv - every answer has an original clue written for this project.
  kind=lore    canon facts (world/WORLD_BIBLE.md, world/businesses/FLAGSHIP_BUSINESSES.md, docs/CANON.md)
  kind=local   generic Maine / harbor flavor, no precise real-world claims
  kind=general common knowledge / dictionary senses

Construction: a seeded "grow" algorithm. A lore anchor word is placed, then crossing entries are added one at a time
(each must cross at least one existing letter, never touch another entry side by side, and never reuse an answer).
Many seeded restarts are scored (entry count, lore count, compactness) and the best is kept, then trimmed to its bounding
box.  The finished grid is re-scanned: every maximal run of two or more letters must be exactly one listed entry, so no
accidental extra words exist.  This is a freeform (not fully checked) American-style grid; unchecked cells are normal.
"""
import json, os, sys
sys.path.insert(0, os.path.dirname(__file__))
from sudoku_generator import Rng

W = H = 13
HERE = os.path.dirname(os.path.abspath(__file__))
MIN_ENTRIES, MIN_LORE = 26, 7


def load_vocab():
    v = {}
    for line in open(os.path.join(HERE, "data", "crossword_vocab.psv"), encoding="utf-8"):
        if not line.strip() or line.startswith("#"):
            continue
        a, clue, kind = line.rstrip("\n").split("|")
        v[a] = (clue, kind)
    return v


def try_place(grid, dirs, word, r, c, d):
    """Return crossing count if `word` can be laid starting at (r,c) in direction d ('A' or 'D'), else None."""
    dr, dc = (0, 1) if d == "A" else (1, 0)
    pr, pc = r - dr, c - dc
    er, ec = r + dr * len(word), c + dc * len(word)
    if not (0 <= r and 0 <= c and r + dr * (len(word) - 1) < H and c + dc * (len(word) - 1) < W):
        return None
    if (pr, pc) in grid or (er, ec) in grid:
        return None
    cross = 0
    for i, ch in enumerate(word):
        cell = (r + dr * i, c + dc * i)
        if cell in grid:
            if grid[cell] != ch or d in dirs[cell]:
                return None
            cross += 1
        else:
            s1 = (cell[0] + dc, cell[1] + dr)   # perpendicular neighbours
            s2 = (cell[0] - dc, cell[1] - dr)
            if s1 in grid or s2 in grid:
                return None
    return cross


def grow(vocab, rng):
    words = list(vocab)
    lore = [w for w in words if vocab[w][1] == "lore"]
    grid, dirs, placed = {}, {}, []
    anchors = [w for w in lore if 8 <= len(w) <= 11]
    a = anchors[rng.below(len(anchors))]
    r0, c0 = 6, (W - len(a)) // 2
    for i, ch in enumerate(a):
        grid[(r0, c0 + i)] = ch
        dirs[(r0, c0 + i)] = {"A"}
    placed.append((a, r0, c0, "A"))
    used = {a}
    fails = 0
    while fails < 250:
        w = words[rng.below(len(words))] if rng.below(5) < 2 else lore[rng.below(len(lore))]
        if w in used:
            fails += 1
            continue
        options = []
        for (cr, cc), ch in list(grid.items()):
            for i, wc in enumerate(w):
                if wc != ch:
                    continue
                for d in ("A", "D"):
                    if d in dirs[(cr, cc)]:
                        continue
                    r, c = (cr, cc - i) if d == "A" else (cr - i, cc)
                    x = try_place(grid, dirs, w, r, c, d)
                    if x:
                        options.append((x, r, c, d))
        if not options:
            fails += 1
            continue
        best = max(o[0] for o in options)
        pool = [o for o in options if o[0] == best] if rng.below(2) else options
        x, r, c, d = pool[rng.below(len(pool))]
        dr, dc = (0, 1) if d == "A" else (1, 0)
        for i, ch in enumerate(w):
            cell = (r + dr * i, c + dc * i)
            grid[cell] = ch
            dirs.setdefault(cell, set()).add(d)
        placed.append((w, r, c, d))
        used.add(w)
        fails = 0
    return grid, placed


def scan_runs(cells):
    """All maximal runs of >=2 letters in a {(r,c):ch} grid -> {(dir,r,c): word}"""
    out = {}
    for (r, c), ch in cells.items():
        if (r, c - 1) not in cells and (r, c + 1) in cells:
            k, s = c, ""
            while (r, k) in cells:
                s += cells[(r, k)]
                k += 1
            out[("A", r, c)] = s
        if (r - 1, c) not in cells and (r + 1, c) in cells:
            k, s = r, ""
            while (k, c) in cells:
                s += cells[(k, c)]
                k += 1
            out[("D", r, c)] = s
    return out


def build(seed, restarts=500):
    vocab = load_vocab()
    rng = Rng(seed)
    best = None
    for _ in range(restarts):
        grid, placed = grow(vocab, rng)
        nl = sum(1 for p in placed if vocab[p[0]][1] == "lore")
        rows = [r for r, _ in grid]
        cols = [c for _, c in grid]
        h, w = max(rows) - min(rows) + 1, max(cols) - min(cols) + 1
        score = len(placed) * 3 + nl * 2 + 100 * len(grid) / (h * w) - (h * w) / 8
        if len(placed) >= MIN_ENTRIES and nl >= MIN_LORE and (best is None or score > best[0]):
            best = (score, grid, placed)
    if best is None:
        raise RuntimeError("no crossword for seed %d" % seed)
    _, grid, placed = best
    r0, c0 = min(r for r, _ in grid), min(c for _, c in grid)
    cells = {(r - r0, c - c0): ch for (r, c), ch in grid.items()}
    h, w = max(r for r, _ in cells) + 1, max(c for _, c in cells) + 1
    runs = scan_runs(cells)
    numbered, n = {}, 0
    for r in range(h):
        for c in range(w):
            if any(k in runs for k in (("A", r, c), ("D", r, c))):
                n += 1
                numbered[(r, c)] = n
    entries = []
    for (d, r, c), word in runs.items():
        entries.append({"number": numbered[(r, c)], "dir": d, "row": r + 1, "col": c + 1, "answer": word,
                        "clue": vocab[word][0], "kind": vocab[word][1]})
    entries.sort(key=lambda e: (e["dir"], e["number"]))
    return {"seed": seed, "width": w, "height": h,
            "grid": ["".join(cells.get((r, c), "#") for c in range(w)) for r in range(h)], "entries": entries}


if __name__ == "__main__":
    print(json.dumps(build(int(sys.argv[1]) if len(sys.argv) > 1 else 1991), indent=1))
