#!/usr/bin/env python3
"""Deterministic Neighborhood Search generator with a reward-based hidden message.

Rule printed on the page (see data record `rule`):
    "Find and circle all 16 words. Then read the letters that are NOT part of any word: in each row, the
     FIRST unused letter (reading left to right) is one letter of the answer. Read the rows top to bottom."

The message is therefore only readable after the words are found; nothing in the grid is pre-marked.
Validation (also repeated independently in tools/validate_puzzle_original.py):
  * each word occurs exactly once in all 8 directions
  * every row has at least one unused cell
  * the first-unused-cell of each row, top to bottom, spells the message
  * reading column 1, or the first cell of each row, does NOT spell the message
"""
import json, sys, os
sys.path.insert(0, os.path.dirname(__file__))
from sudoku_generator import Rng

ROWS, COLS = 12, 15
DIRS = [(0, 1), (0, -1), (1, 0), (-1, 0), (1, 1), (-1, -1), (1, -1), (-1, 1)]
DIRNAME = {(0, 1): "E", (0, -1): "W", (1, 0): "S", (-1, 0): "N", (1, 1): "SE", (-1, -1): "NW", (1, -1): "SW", (-1, 1): "NE"}
WORDS = ["UNDERGROUND", "CASSIOPEIA", "LIGHTHOUSE", "PORTLAND", "QUALITY", "SEAGULL", "HARBOR", "COFFEE", "MYRTLE",
         "TUNNEL", "FERRY", "CRUST", "DONUT", "PIZZA", "ALICE", "FOG"]
MESSAGE = "FOUNDYOURWAY"
FILL = "EEEEEEAAAAIIIOOONNNRRRTTTLLSSUDCHMPGBFYWKV"


def occurrences(grid, word):
    out = []
    for r in range(ROWS):
        for c in range(COLS):
            for d in DIRS:
                cells = [(r + d[0] * i, c + d[1] * i) for i in range(len(word))]
                if all(0 <= a < ROWS and 0 <= b < COLS for a, b in cells) and all(grid[a][b] == ch for (a, b), ch in zip(cells, word)):
                    out.append((r, c, d, cells))
    return out


def first_unused(covered):
    return [next((c for c in range(COLS) if (r, c) not in covered), None) for r in range(ROWS)]


def build(seed):
    rng = Rng(seed)
    for attempt in range(2000):
        grid = [[None] * COLS for _ in range(ROWS)]
        placed = {}
        ok = True
        # anchor: UNDERGROUND runs down column 1 so reading the left edge is a red herring
        order = WORDS[:]
        for w in order:
            done = False
            for _ in range(400):
                if w == "UNDERGROUND":
                    d, r, c = (1, 0), 0, 0
                else:
                    d = DIRS[rng.below(8)]
                    r, c = rng.below(ROWS), rng.below(COLS)
                cells = [(r + d[0] * i, c + d[1] * i) for i in range(len(w))]
                if not all(0 <= a < ROWS and 0 <= b < COLS for a, b in cells):
                    continue
                if any(grid[a][b] not in (None, ch) for (a, b), ch in zip(cells, w)):
                    continue
                for (a, b), ch in zip(cells, w):
                    grid[a][b] = ch
                placed[w] = (r, c, d, cells)
                done = True
                break
            if not done:
                ok = False
                break
        if not ok:
            continue
        covered = {cell for _, _, _, cells in placed.values() for cell in cells}
        fu = first_unused(covered)
        if None in fu:
            continue
        if sum(1 for r in range(ROWS) if (r, 0) in covered) < 8:
            continue
        # fill: message letters at first-unused cells, random elsewhere
        for r in range(ROWS):
            grid[r][fu[r]] = MESSAGE[r]
        for r in range(ROWS):
            for c in range(COLS):
                if grid[r][c] is None:
                    grid[r][c] = FILL[rng.below(len(FILL))]
        if all(len(occurrences(grid, w)) == 1 for w in WORDS):
            return grid, placed, covered, fu
    raise RuntimeError("no grid for seed %d" % seed)


def record(seed):
    grid, placed, covered, fu = build(seed)
    return {
        "seed": seed, "rows": ROWS, "cols": COLS, "message": MESSAGE,
        "rule": "Find and circle all 16 words. Then read the letters that are NOT part of any word: in each row, the first unused letter (reading left to right) is one letter of the answer. Read the rows top to bottom.",
        "grid": ["".join(r) for r in grid], "words": WORDS,
        "placements": {w: {"row": p[0] + 1, "col": p[1] + 1, "dir": DIRNAME[p[2]]} for w, p in placed.items()},
        "message_cells": [[r + 1, fu[r] + 1] for r in range(ROWS)],
        "unused_cell_count": ROWS * COLS - len(covered),
        "premarked_letters": False,
    }


if __name__ == "__main__":
    seed = int(sys.argv[1]) if len(sys.argv) > 1 else 1991
    print(json.dumps(record(seed), indent=1))
