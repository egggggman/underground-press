# Puzzle acceptance gates

Every Underground Press puzzle must clear all gates before it can be called functional. Statuses are tracked **separately**:
functional validation, human playtest, visual approval, print approval. One never implies another.

| Gate | Requirement | Enforced by |
|---|---|---|
| G1 Source-data validation | Puzzle exists as machine-readable data (grid, givens, entries, placements, cipher text, key). Structure rules hold (e.g. crossword symmetry, connectivity, minimum entry length; word-search bounds). | `tools/validate_puzzle_functional.py` |
| G2 Independent solution verification | A solver written separately from the generator solves it: Sudoku has exactly one solution; every crossword answer crosses consistently; every word-search word occurs exactly once; ciphers decode through the same geometry printed on the page. | validator |
| G3 Answer-key verification | The stored key equals the solver's result and honours every given. Keys live in `ANSWER_KEYS.md`, generated from data, never printed early. | validator + `build_answer_keys.py` |
| G4 Printed-content fidelity | The artwork that will print is read back (text/glyph positions) and compared to the data: same letters, digits, clues, numbers and marker positions. A hash match alone is not fidelity. | validator |
| G5 Instruction completeness | Everything a solver needs is printed on or pointed to from the puzzle itself (direction, wheel/alphabet, example, rules). | validator checks required strings; human confirms |
| G6 Physical legibility | Type and cell sizes at the *placed* scale meet minimums. Current thresholds (proposed, measured for 11 x 17 newsprint): crossword/sudoku cells >= 20 pt, crossword numbers >= 5.5 pt, clue text >= 7.5 pt, word-search cell >= 11.5 pt and letters >= 8 pt, cipher text >= 14 pt, instruction >= 9 pt. Layouts that fail are rejected, not silently shrunk. | validator |
| G8 Provenance | Every recurring-feature puzzle records where it came from: generator + seed, vocabulary file, per-entry source kind (canon / local flavor / common knowledge), and for canon-dependent content the canon file or approved inventory it relies on. Nothing is based on an unidentified published puzzle. A destination, name or fact that canon does not support is replaced, not shipped. | `tools/validate_puzzle_original.py` |
| G9 Originality | The candidate must differ from every earlier grid/clue set in the repo (fixtures, v0.1): no shared clue text, low answer overlap, different grid/givens/placements. Fixtures stay as regression evidence and are never published as the feature. | validator |
| G10 Difficulty assessment | A documented, reproducible rating (Sudoku: hardest required technique and technique counts, human-solvable without guessing; crossword/word-search/cipher: entry/word counts, rule complexity, expected solve time recorded after playtest). Rating is a prediction until playtested. | generator record + validator |
| G7 Human playtest | A person solves it on paper from the printed proof. | `HUMAN_PLAYTEST_CHECKLIST.md`, `STATUS.json` |

Rules
- Reproducibility: generators are seeded (`tools/sudoku_generator.py`, `neighborhood_search_generator.py`, `crossword_generator.py`); the validator rebuilds each puzzle from its seed and requires byte-identical data.
- Reward-based hidden messages: a word-search message may never be premarked or readable from grid edges; it must require finding the words first (`NS` checks).
- Existing validators that check hashes or zones do **not** establish solvability (v0.1 passed them while three puzzles were defective).
- New puzzles ship with data + key + validator coverage before artwork is composed.
- `STATUS.json` carries `functional_validation`, `human_playtest`, `visual_approval`, `print_approval` per puzzle; the validator fails if print or visual approval is claimed there.
- Regression checks (REG) keep the v0.1 defects reproducible so the gates stay sensitive.
