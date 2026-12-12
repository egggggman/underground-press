#!/usr/bin/env python3
"""Deterministic original Sudoku generator with a technique-based difficulty assessment.

Everything is derived from an integer seed and a tiny xorshift generator (no `random` module, no
external puzzle), so the same seed always produces the same puzzle on every platform.

    python3 tools/sudoku_generator.py --seed-search medium     # finds the first seed that rates Medium
    python3 tools/sudoku_generator.py --seed 4017              # prints the puzzle record as JSON

Difficulty assessment (documented; also written into every puzzle record)
  A human-style solver applies techniques in this fixed order, always preferring the easiest that works:
    L1 naked single           a cell has one candidate
    L1 hidden single          a digit fits one cell of a row/column/box
    L2 locked candidates      pointing / claiming pair or triple
    L3 naked or hidden pair/triple
    L4 X-wing
  rating = the hardest level the puzzle *requires*:
    Easy    only L1 needed
    Medium  L2 needed, nothing harder
    Hard    L3 needed, nothing harder
    Expert  L4 needed
    Beyond  the solver stalls (a human would have to guess); such puzzles are rejected
  The record also stores the count of steps per technique and the number of givens.
"""
import argparse
import json
import sys

DIGITS = range(1, 10)
UNITS = ([[(r, c) for c in range(9)] for r in range(9)] + [[(r, c) for r in range(9)] for c in range(9)]
         + [[(br + i, bc + j) for i in range(3) for j in range(3)] for br in (0, 3, 6) for bc in (0, 3, 6)])
PEERS = {(r, c): {p for u in UNITS if (r, c) in u for p in u} - {(r, c)} for r in range(9) for c in range(9)}


class Rng:
    """xorshift64*: tiny, portable, deterministic."""

    def __init__(self, seed: int):
        self.s = (seed * 0x9E3779B97F4A7C15 + 0x1234567) & 0xFFFFFFFFFFFFFFFF or 1

    def next(self) -> int:
        x = self.s
        x ^= x >> 12
        x ^= (x << 25) & 0xFFFFFFFFFFFFFFFF
        x ^= x >> 27
        self.s = x
        return (x * 0x2545F4914F6CDD1D) & 0xFFFFFFFFFFFFFFFF

    def below(self, n: int) -> int:
        return (self.next() >> 11) % n

    def shuffle(self, seq: list) -> list:
        for i in range(len(seq) - 1, 0, -1):
            j = self.below(i + 1)
            seq[i], seq[j] = seq[j], seq[i]
        return seq


def consistent(grid) -> bool:
    for u in UNITS:
        vals = [grid[r][c] for r, c in u if grid[r][c]]
        if len(vals) != len(set(vals)):
            return False
    return True


def count_solutions(grid, limit=2):
    if not consistent(grid):
        return 0
    b = [row[:] for row in grid]
    n = 0

    def rec():
        nonlocal n
        if n >= limit:
            return
        best = None
        for r in range(9):
            for c in range(9):
                if b[r][c] == 0:
                    used = {b[pr][pc] for pr, pc in PEERS[(r, c)]}
                    cand = [v for v in DIGITS if v not in used]
                    if not cand:
                        return
                    if best is None or len(cand) < len(best[2]):
                        best = (r, c, cand)
        if best is None:
            n += 1
            return
        r, c, cand = best
        for v in cand:
            b[r][c] = v
            rec()
            b[r][c] = 0
            if n >= limit:
                return

    rec()
    return n


def full_grid(rng: Rng):
    b = [[0] * 9 for _ in range(9)]

    def rec(pos=0):
        if pos == 81:
            return True
        r, c = divmod(pos, 9)
        used = {b[pr][pc] for pr, pc in PEERS[(r, c)]}
        cand = rng.shuffle([v for v in DIGITS if v not in used])
        for v in cand:
            b[r][c] = v
            if rec(pos + 1):
                return True
        b[r][c] = 0
        return False

    assert rec()
    return b


# --------------------------------------------------------------------------- difficulty assessment
def assess(grid):
    """Solve with human techniques. Returns (rating, steps_by_technique, solved)."""
    cand = {}
    g = [row[:] for row in grid]
    for r in range(9):
        for c in range(9):
            cand[(r, c)] = {g[r][c]} if g[r][c] else {v for v in DIGITS if v not in {g[p[0]][p[1]] for p in PEERS[(r, c)]}}
    steps = {"naked_single": 0, "hidden_single": 0, "locked_candidates": 0, "naked_subset": 0, "hidden_subset": 0, "x_wing": 0}
    level = {"naked_single": 1, "hidden_single": 1, "locked_candidates": 2, "naked_subset": 3, "hidden_subset": 3, "x_wing": 4}

    def place(cell, v):
        g[cell[0]][cell[1]] = v
        cand[cell] = {v}
        for p in PEERS[cell]:
            if g[p[0]][p[1]] == 0:
                cand[p].discard(v)

    def naked_single():
        for cell, cs in cand.items():
            if g[cell[0]][cell[1]] == 0 and len(cs) == 1:
                place(cell, next(iter(cs)))
                return True
        return False

    def hidden_single():
        for u in UNITS:
            for v in DIGITS:
                if any(g[r][c] == v for r, c in u):
                    continue
                spots = [cell for cell in u if v in cand[cell]]
                if len(spots) == 1:
                    place(spots[0], v)
                    return True
        return False

    def locked():
        for box in UNITS[18:]:
            for v in DIGITS:
                spots = [cell for cell in box if g[cell[0]][cell[1]] == 0 and v in cand[cell]]
                if len(spots) < 2:
                    continue
                for line_idx in (0, 1):
                    if len({s[line_idx] for s in spots}) == 1:
                        key = spots[0][line_idx]
                        line = UNITS[key] if line_idx == 0 else UNITS[9 + key]
                        hit = [cell for cell in line if cell not in box and g[cell[0]][cell[1]] == 0 and v in cand[cell]]
                        if hit:
                            for cell in hit:
                                cand[cell].discard(v)
                            return True
        for line in UNITS[:18]:
            for v in DIGITS:
                spots = [cell for cell in line if g[cell[0]][cell[1]] == 0 and v in cand[cell]]
                if len(spots) < 2:
                    continue
                boxes = {(s[0] // 3, s[1] // 3) for s in spots}
                if len(boxes) == 1:
                    br, bc = next(iter(boxes))
                    box = UNITS[18 + br * 3 + bc]
                    hit = [cell for cell in box if cell not in line and g[cell[0]][cell[1]] == 0 and v in cand[cell]]
                    if hit:
                        for cell in hit:
                            cand[cell].discard(v)
                        return True
        return False

    def subsets(hidden: bool):
        from itertools import combinations
        for u in UNITS:
            free = [cell for cell in u if g[cell[0]][cell[1]] == 0]
            for size in (2, 3):
                if len(free) <= size:
                    continue
                if not hidden:
                    for combo in combinations(free, size):
                        union = set().union(*(cand[c] for c in combo))
                        if len(union) == size:
                            hit = [c for c in free if c not in combo and cand[c] & union]
                            if hit:
                                for c in hit:
                                    cand[c] -= union
                                return True
                else:
                    for dg in combinations(DIGITS, size):
                        spots = [c for c in free if cand[c] & set(dg)]
                        if len(spots) == size and all(any(v in cand[c] for c in spots) for v in dg):
                            hit = [c for c in spots if cand[c] - set(dg)]
                            if hit:
                                for c in hit:
                                    cand[c] &= set(dg)
                                return True
        return False

    def xwing():
        for v in DIGITS:
            for rows in (True, False):
                lines = []
                for i in range(9):
                    cells = [(i, j) if rows else (j, i) for j in range(9)]
                    cs = [j for j, cell in enumerate(cells) if g[cell[0]][cell[1]] == 0 and v in cand[cell]]
                    if len(cs) == 2:
                        lines.append((i, tuple(cs)))
                for a in range(len(lines)):
                    for b in range(a + 1, len(lines)):
                        if lines[a][1] == lines[b][1]:
                            cols = lines[a][1]
                            used = {lines[a][0], lines[b][0]}
                            hit = []
                            for j in cols:
                                for i in range(9):
                                    if i in used:
                                        continue
                                    cell = (i, j) if rows else (j, i)
                                    if g[cell[0]][cell[1]] == 0 and v in cand[cell]:
                                        hit.append(cell)
                            if hit:
                                for cell in hit:
                                    cand[cell].discard(v)
                                return True
        return False

    techniques = [("naked_single", naked_single), ("hidden_single", hidden_single), ("locked_candidates", locked),
                  ("naked_subset", lambda: subsets(False)), ("hidden_subset", lambda: subsets(True)), ("x_wing", xwing)]
    while any(g[r][c] == 0 for r in range(9) for c in range(9)):
        for name, fn in techniques:
            if fn():
                steps[name] += 1
                break
        else:
            return "Beyond", steps, False
        if any(g[cell[0]][cell[1]] == 0 and not cand[cell] for cell in cand):
            return "Beyond", steps, False
    need = max((level[k] for k, n in steps.items() if n), default=1)
    return {1: "Easy", 2: "Medium", 3: "Hard", 4: "Expert"}[need], steps, True


# --------------------------------------------------------------------------- generation
def make(seed: int, target_givens: int = 32):
    rng = Rng(seed)
    sol = full_grid(rng)
    puzzle = [row[:] for row in sol]
    pairs = [(r, c) for r in range(9) for c in range(9) if (r, c) <= (8 - r, 8 - c)]
    rng.shuffle(pairs)
    for r, c in pairs:
        if sum(1 for row in puzzle for v in row if v) <= target_givens:
            break
        keep = [puzzle[r][c], puzzle[8 - r][8 - c]]
        puzzle[r][c] = puzzle[8 - r][8 - c] = 0
        if count_solutions(puzzle, 2) != 1:
            puzzle[r][c], puzzle[8 - r][8 - c] = keep
    return puzzle, sol


def record(seed: int, target_givens: int = 32) -> dict:
    puzzle, sol = make(seed, target_givens)
    rating, steps, solved = assess(puzzle)
    return {"seed": seed, "generator": "tools/sudoku_generator.py (xorshift64*, 180-degree symmetric removal)",
            "givens": ["".join(str(v) if v else "." for v in row) for row in puzzle],
            "solution": ["".join(map(str, row)) for row in sol],
            "clue_count": sum(1 for row in puzzle for v in row if v), "difficulty": rating,
            "human_solvable_without_guessing": solved, "technique_steps": steps}


def main(argv=None) -> int:
    ap = argparse.ArgumentParser()
    ap.add_argument("--seed", type=int)
    ap.add_argument("--seed-search", choices=["easy", "medium", "hard"])
    ap.add_argument("--givens", type=int, default=32)
    a = ap.parse_args(argv)
    if a.seed is not None:
        print(json.dumps(record(a.seed, a.givens), indent=1))
        return 0
    if a.seed_search:
        want = a.seed_search.title()
        for s in range(1, 5000):
            rec = record(s, a.givens)
            if rec["difficulty"] == want and rec["human_solvable_without_guessing"]:
                print(json.dumps(rec, indent=1))
                return 0
        return 1
    ap.print_help()
    return 2


if __name__ == "__main__":
    sys.exit(main())
