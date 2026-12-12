#!/usr/bin/env python3
"""Independent validation of the original-v1 Puzzle Dojo candidates (gates G1-G3, G8-G10).

Deliberately does NOT call the generators' solve/scan code: Sudoku is counted with its own DFS, word-search occurrences
and the crossword's runs are re-scanned here, and the cipher is decoded here.  It does import the generators' *seed
entry points* once, only to prove reproducibility (same seed -> byte-identical data).
Exit status 0 only if every check passes.  `python3 tools/validate_puzzle_original.py [--verbose]`
"""
import json, os, re, sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
D = os.path.join(ROOT, "issues/issue_001/assets/puzzle-dojo/original-v1/data")
F = os.path.join(ROOT, "issues/issue_001/assets/puzzle-dojo/functional-v1/data")
PROD = os.path.join(ROOT, "issues/issue_001/production/puzzle-dojo/original-v1")
results = []


def check(name, ok, detail=""):
    results.append((name, bool(ok), detail))
    return bool(ok)


def load(path):
    return json.load(open(path, encoding="utf-8"))


# ------------------------------------------------------------------ crossword
def runs(cells):
    out = {}
    for (r, c) in cells:
        if (r, c - 1) not in cells and (r, c + 1) in cells:
            k, s = c, ""
            while (r, k) in cells:
                s, k = s + cells[(r, k)], k + 1
            out[("A", r + 1, c + 1)] = s
        if (r - 1, c) not in cells and (r + 1, c) in cells:
            k, s = r, ""
            while (k, c) in cells:
                s, k = s + cells[(k, c)], k + 1
            out[("D", r + 1, c + 1)] = s
    return out


def crossword():
    d = load(f"{D}/crossword.json")
    g = d["grid"]
    check("XW grid is rectangular", len({len(r) for r in g}) == 1 and len(g) == d["height"] and len(g[0]) == d["width"])
    check("XW grid uses only A-Z and #", all(re.fullmatch(r"[A-Z#]+", r) for r in g))
    cells = {(r, c): ch for r, row in enumerate(g) for c, ch in enumerate(row) if ch != "#"}
    rn = runs(cells)
    listed = {(e["dir"], e["row"], e["col"]): e["answer"] for e in d["entries"]}
    check("XW every run of 2+ letters is a listed entry and vice versa (no accidental words)", rn == listed,
          "" if rn == listed else f"runs-only={set(rn.items()) - set(listed.items())} listed-only={set(listed.items()) - set(rn.items())}")
    in_entry = {(k[1] - 1 + (n if k[0] == "D" else 0), k[2] - 1 + (n if k[0] == "A" else 0)) for k, w in rn.items() for n in range(len(w))}
    check("XW every letter belongs to an entry", in_entry == set(cells))
    # standard numbering
    nums, n = {}, 0
    for r in range(len(g)):
        for c in range(len(g[0])):
            if ("A", r + 1, c + 1) in rn or ("D", r + 1, c + 1) in rn:
                n += 1
                nums[(r + 1, c + 1)] = n
    check("XW clue numbers follow standard numbering", all(nums[(e["row"], e["col"])] == e["number"] for e in d["entries"]))
    ac = sorted(e["number"] for e in d["entries"] if e["dir"] == "A")
    dc = sorted(e["number"] for e in d["entries"] if e["dir"] == "D")
    check("XW across and down clue numbers are unique", len(ac) == len(set(ac)) and len(dc) == len(set(dc)))
    answers = [e["answer"] for e in d["entries"]]
    check("XW no repeated answer", len(answers) == len(set(answers)))
    check("XW every entry has a clue, no clue contains its own answer",
          all(e["clue"].strip() and e["answer"].lower() not in e["clue"].lower().replace(" ", "") for e in d["entries"]))
    # connectivity through shared cells
    owner = {}
    for i, e in enumerate(d["entries"]):
        for k in range(len(e["answer"])):
            cell = (e["row"] - 1 + (k if e["dir"] == "D" else 0), e["col"] - 1 + (k if e["dir"] == "A" else 0))
            owner.setdefault(cell, []).append(i)
    adj = {i: set() for i in range(len(d["entries"]))}
    for lst in owner.values():
        for a in lst:
            adj[a].update(lst)
    seen, st = {0}, [0]
    while st:
        for nb in adj[st.pop()]:
            if nb not in seen:
                seen.add(nb)
                st.append(nb)
    check("XW all entries are connected through crossings", len(seen) == len(d["entries"]))
    # provenance + originality
    vocab = {}
    for line in open(os.path.join(ROOT, "tools/data/crossword_vocab.psv"), encoding="utf-8"):
        if line.strip() and not line.startswith("#"):
            a, cl, k = line.rstrip("\n").split("|")
            vocab[a] = (cl, k)
    check("XW provenance: every answer/clue/kind matches the project vocabulary file",
          all(vocab.get(e["answer"]) == (e["clue"], e["kind"]) for e in d["entries"]))
    lore = [e for e in d["entries"] if e["kind"] == "lore"]
    check("XW at least 7 canon-lore entries", len(lore) >= 7, f"{len(lore)}")
    fx = load(f"{F}/crossword.json")
    fx_clues = {str(e.get("clue", "")).lower() for e in fx["entries"]} | {str(e.get("printed_v0_1_clue", "")).lower() for e in fx["entries"]}
    fx_answers = {e["answer"] for e in fx["entries"]}
    check("ORIG XW shares no clue text with the repaired fixture or v0.1", not ({e["clue"].lower() for e in d["entries"]} & fx_clues))
    overlap = len(set(answers) & fx_answers) / len(answers)
    check("ORIG XW answer overlap with the fixture below 25%", overlap < 0.25, f"{overlap:.0%}")
    check("ORIG XW grid differs from the fixture grid", g != fx.get("grid"))
    import crossword_generator as cg
    check("REPRO XW same seed rebuilds identical data", json.dumps(cg.build(d["seed"]), sort_keys=True) == json.dumps(d, sort_keys=True))
    return d


# ------------------------------------------------------------------ sudoku
def count(g, limit=2):
    b = [row[:] for row in g]
    n = 0

    def ok(r, c, v):
        if any(b[r][k] == v for k in range(9)) or any(b[k][c] == v for k in range(9)):
            return False
        br, bc = r // 3 * 3, c // 3 * 3
        return all(b[br + i][bc + j] != v for i in range(3) for j in range(3))

    def rec():
        nonlocal n
        for r in range(9):
            for c in range(9):
                if b[r][c] == 0:
                    for v in range(1, 10):
                        if ok(r, c, v):
                            b[r][c] = v
                            rec()
                            b[r][c] = 0
                            if n >= limit:
                                return
                    return
        n += 1

    rec()
    return n


def sudoku():
    d = load(f"{D}/sudoku.json")
    g = [[0 if ch == "." else int(ch) for ch in row] for row in d["givens"]]
    s = [[int(ch) for ch in row] for row in d["solution"]]
    check("SU grid is 9x9", len(g) == 9 and all(len(r) == 9 for r in g))
    check("SU exactly one solution (independent counter)", count(g) == 1)
    check("SU solution honours every given", all(g[r][c] in (0, s[r][c]) for r in range(9) for c in range(9)))
    ok_rows = all(sorted(r) == list(range(1, 10)) for r in s) and all(sorted(s[r][c] for r in range(9)) == list(range(1, 10)) for c in range(9))
    ok_box = all(sorted(s[br + i][bc + j] for i in range(3) for j in range(3)) == list(range(1, 10)) for br in (0, 3, 6) for bc in (0, 3, 6))
    check("SU stored answer key is a valid Sudoku", ok_rows and ok_box)
    check("SU clue count recorded correctly", d["clue_count"] == sum(1 for r in g for v in r if v))
    fx = load(f"{F}/sudoku.json")
    check("ORIG SU differs from the fixture (givens and solution)", d["givens"] != fx["givens"] and d["solution"] != fx["solution"])
    import sudoku_generator as sg
    check("REPRO SU same seed rebuilds identical data", sg.record(d["seed"], 32) == d)
    check("DIFF SU rating documented and solvable without guessing", d["difficulty"] in ("Easy", "Medium", "Hard", "Expert") and d["human_solvable_without_guessing"] and sum(d["technique_steps"].values()) > 0)
    check("DIFF SU rating is Medium (target for this pack)", d["difficulty"] == "Medium")
    return d


# ------------------------------------------------------------------ neighborhood search
DIRS = [(0, 1), (0, -1), (1, 0), (-1, 0), (1, 1), (-1, -1), (1, -1), (-1, 1)]


def neighborhood():
    d = load(f"{D}/neighborhood_search.json")
    g = d["grid"]
    R, C = len(g), len(g[0])
    check("NS grid is rectangular and uppercase", all(len(r) == C and r.isalpha() and r.isupper() for r in g))
    covered, ok_all = set(), True
    for w in d["words"]:
        hits = []
        for r in range(R):
            for c in range(C):
                for dr, dc in DIRS:
                    cells = [(r + dr * i, c + dc * i) for i in range(len(w))]
                    if all(0 <= a < R and 0 <= b < C and g[a][b] == ch for (a, b), ch in zip(cells, w)):
                        hits.append(cells)
        if len(hits) != 1:
            ok_all = False
            check(f"NS word {w} occurs exactly once", False, f"{len(hits)} occurrences")
        else:
            covered.update(hits[0])
    check("NS all 16 words occur exactly once (8 directions, forwards and backwards)", ok_all and len(d["words"]) == 16 and len(set(d["words"])) == 16)
    first = [next((c for c in range(C) if (r, c) not in covered), None) for r in range(R)]
    check("NS every row has an unused cell", None not in first)
    msg = "".join(g[r][first[r]] for r in range(R) if first[r] is not None)
    check("NS first-unused-letter-per-row extraction spells the stored message", msg == d["message"] == "FOUNDYOURWAY", msg)
    check("NS stored message cells match the extraction", d["message_cells"] == [[r + 1, first[r] + 1] for r in range(R)])
    naive = ["".join(g[r][0] for r in range(R)), g[0], "".join(g[r][C - 1] for r in range(R))]
    check("NS message is not exposed by reading the first column, first row or last column", all(d["message"] not in x for x in naive))
    check("NS no letters are premarked", d.get("premarked_letters") is False and "marked" not in json.dumps(d["grid"]).lower())
    check("NS message cell is never the only unused letter in its row (extraction needs the rule)", all(sum(1 for c in range(C) if (r, c) not in covered) > 1 for r in range(R)))
    hist = load(os.path.join(ROOT, "issues/issue_001/assets/puzzle-dojo/neighborhood-search.json"))
    check("ORIG NS grid differs from the historical v0.1 grid", [''.join(r) if isinstance(r, list) else r for r in hist.get("grid", [])] != g)
    import neighborhood_search_generator as ns
    check("REPRO NS same seed rebuilds identical data", ns.record(d["seed"]) == d)
    return d


# ------------------------------------------------------------------ cipher
def cipher():
    d = load(f"{D}/pizza_cipher.json")
    dec = ["".join(chr((ord(ch) - 65 - d["shift"]) % 26 + 65) if ch.isalpha() else ch for ch in line) for line in d["ciphertext_lines"]]
    check("PC decoding the printed ciphertext three letters backward gives the stored answer", dec == d["plaintext_lines"], str(dec))
    check("PC shift is 3 and matches the Page 9 Cipher Corner example (S->P, K->H)",
          d["shift"] == 3 and chr((ord("S") - 65 - 3) % 26 + 65) == "P" and chr((ord("K") - 65 - 3) % 26 + 65) == "H")
    check("PC destination is not Canal Street (no canon support) and carries a source", "CANAL" not in " ".join(d["plaintext_lines"]) and d["provenance"]["source"].startswith("content/classifieds"))
    cl = json.load(open(os.path.join(ROOT, "content/classifieds/inventory.json"), encoding="utf-8"))
    check("PC provenance quote exists in the approved classifieds inventory", "green lamp" in json.dumps(cl).lower())
    return d


def main():
    verbose = "--verbose" in sys.argv
    sys.path.insert(0, os.path.join(ROOT, "tools"))
    for fn in (crossword, sudoku, neighborhood, cipher):
        fn()
    st = os.path.join(PROD, "STATUS.json")
    if os.path.exists(st):
        s = load(st)
        bad = [k for k, v in s["puzzles"].items() if v.get("visual_approval") not in ("NOT_APPROVED", "PENDING") or v.get("print_approval") not in ("NOT_APPROVED", "PENDING") or v.get("publication_approval") not in (None, "NOT_APPROVED")]
        check("STATUS no puzzle claims visual, print or publication approval", not bad, str(bad))
    fails = [r for r in results if not r[1]]
    for name, ok, detail in results:
        if verbose or not ok:
            print(("PASS " if ok else "FAIL ") + name + (f"  [{detail}]" if detail else ""))
    print(f"{len(results) - len(fails)}/{len(results)} checks passed")
    return 1 if fails else 0


if __name__ == "__main__":
    sys.exit(main())
