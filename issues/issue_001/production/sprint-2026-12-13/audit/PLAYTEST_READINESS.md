# Puzzle Dojo playtest readiness (2026-12-13)

HQ "Completion Sprint Continuation", item 5. The kit itself is `../playtest/FACILITATOR_GUIDE.md` and
`../playtest/RESULTS_TEMPLATE.csv` (sprint commit `9292335`). This file records what was checked so the session can run
as soon as testers are found. Nothing about any puzzle was changed.

## Checked today

| Item | Result |
|---|---|
| `puzzle-dojo/original-v1/PLAYTEST_PACK.pdf` | sha256 `9ca01facdbcaa333c1d3e79dc9181ac73f47b307cf056d91a96eb5fd28853107`, 7 pages, US Letter (612 x 792 pt): matches the guide |
| `puzzle-dojo/original-v1/ANSWER_KEYS.pdf` | sha256 `054934b9ca5c0ea6ad24ee1cd374a0c02a65dc7122022bfaac4e49021be88597`, 4 pages, US Letter: matches the guide |
| Pack content vs printed Page 8 | all 29 clues, both cipher lines and all 16 search words match (`CROSSWORD_AND_PUZZLE_PROVENANCE_CHECK.md`) |
| Printed puzzles vs puzzle data | Sudoku givens, search grid and cipher identical; crossword 29 of 29 |
| `tools/validate_puzzle_original.py` | 39/39 (2026-12-13) |
| `tools/validate_puzzle_functional.py` | 67/67 (2026-12-13) |
| `original-v1/STATUS.json` | human playtest PENDING for all four puzzles |

## Do not use

`puzzle-dojo/functional-v1/HUMAN_PLAYTEST_CHECKLIST.md` describes the earlier functional-v1 puzzles: different
crossword clues (14A, 43A, 60A, 19D ERLE, 31D IDLE, 42A ETH/EDH) and the old cipher answer CANAL STREET. It does not
match what Issue 001 prints. The facilitator guide replaces it.

## What only people can do

- Find at least three testers who have not seen the keys, the data or the repository (one rare or non-solver).
- Print the pack and keys as the guide says, and optionally Pages 8 and 9 at 100% on 11 x 17 in once a rendered proof
  exists (the ten-page proof is blocked on the render; the pack does not need it).
- Run the session and fill in a copy of `RESULTS_TEMPLATE.csv`.
- HQ then decides, puzzle by puzzle, whether `human_playtest` moves from PENDING to PASSED or FAILED.
