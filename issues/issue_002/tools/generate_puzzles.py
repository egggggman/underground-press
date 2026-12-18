"""Issue-specific adapter around the pinned, shared seeded generators.

Reads source data from --source (or the repository root); writes ONLY a fresh
explicit output folder. No generator, vocabulary, previous keys, or masters
are rewritten. The independent validator checks outputs before integration.
"""
from pathlib import Path
import argparse
import json
import sys

ISSUE = Path(__file__).resolve().parents[1]
DEFAULT_ROOT = ISSUE.parents[1]
BASE = "issues/issue_001/assets/puzzle-dojo"


def read(path):
    return json.loads(path.read_text(encoding="utf-8"))


def generate(source, config):
    # Existing generators, imported without modifying tracked sources.
    sys.dont_write_bytecode = True
    sys.path.insert(0, str(source / "tools"))
    import crossword_generator as xw
    import sudoku_generator as su
    import neighborhood_search_generator as ns

    prior = [read(source / BASE / v / "data/crossword.json") for v in
             ("original-v1", "functional-v1")]
    old_answers = {e["answer"].upper() for data in prior for e in data["entries"]}
    old_clues = {e["clue"].strip().casefold() for data in prior for e in data["entries"]}
    # Keep generic words only from shared pool; introduce issue-dependent clues
    # with explicit current-page references. No real-business ownership claims.
    vocab = {a: (clue, kind) for a, (clue, kind) in xw.load_vocab().items()
             if kind in ("general", "local") and a not in old_answers
             and clue.strip().casefold() not in old_clues
             and a not in {"PORTLAND","AUGUSTA","BANGOR","ACADIA","CASCO"}}
    lore = {a:(clue, "lore") for a,clue,_ in config["new_lore"]
            if a not in old_answers and clue.strip().casefold() not in old_clues}
    vocab.update(lore)
    original_load = xw.load_vocab
    try:
        xw.load_vocab = lambda: vocab
        cross = xw.build(config["crossword_seed"], config["crossword_restarts"])
    finally:
        xw.load_vocab = original_load
    lore_pages = {a: int(page) for a,_,page in config["new_lore"]}
    for e in cross["entries"]:
        e["provenance"] = (f"Issue 002 draft Page {lore_pages[e['answer']]}" if e["kind"] == "lore"
                           else "tools/data/crossword_vocab.psv")
    cross["generator"] = "tools/crossword_generator.py"
    cross["restarts"] = config["crossword_restarts"]
    sudoku = su.record(config["sudoku_seed"], config["sudoku_target_givens"])
    previous_words, previous_message = ns.WORDS, ns.MESSAGE
    try:
        ns.WORDS = config["search_words"]
        ns.MESSAGE = config["search_message"]
        search = ns.record(config["search_seed"])
    finally:
        ns.WORDS, ns.MESSAGE = previous_words, previous_message
    search["generator"] = "tools/neighborhood_search_generator.py"
    shift = config["cipher_shift"]
    enc = lambda s: "".join(chr((ord(c)-65+shift)%26+65) if "A"<=c<="Z" else c for c in s)
    cipher = {"title":"Pizza Cipher","shift":shift,"plaintext_lines":config["cipher_plaintext"],
              "ciphertext_lines":[enc(s) for s in config["cipher_plaintext"]],
              "wheel":{"order":"A-Z clockwise, A at top","decode":"move each letter 3 slices counterclockwise",
                       "example":{"coded":"S","plain":"P"}},
              "direction":"Move each coded letter three letters backward. Keep spaces.",
              "provenance":"New original Issue 002 Puzzle Bench courtesy message."}
    return {"crossword":cross,"sudoku":sudoku,"neighborhood_search":search,"pizza_cipher":cipher}


def main():
    parser=argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--source",type=Path,default=DEFAULT_ROOT)
    parser.add_argument("--out",type=Path,required=True)
    args=parser.parse_args()
    source=args.source.resolve()
    out=args.out.resolve()
    if out.exists() or source==out or source in out.parents:
        raise SystemExit("STOP: use a new output folder outside the source checkout")
    results=generate(source,read(ISSUE/"assets/puzzle-dojo/puzzle_config.json"))
    out.mkdir(parents=True)
    for name,record in results.items():
        (out/(name+".json")).write_bytes((json.dumps(record,ensure_ascii=False,indent=2)+"\n").encode())
    print("Generated four original Issue 002 draft puzzle records in",out)

if __name__=="__main__":
    main()
