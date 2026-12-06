# Puzzle Dojo original-v1 - first original, fully playable test pack (UP-009)

Candidates only. No visual, print or publication approval. Human playtesting is still pending.

| File | Audience | Notes |
|---|---|---|
| `PLAYTEST_PACK.pdf` | testers | 7 pages: instructions, 4 puzzles, 2-page record sheet. No answers, no difficulty label. |
| `ANSWER_KEYS.pdf`, `ANSWER_KEYS.md` | facilitator only | Separate document. |
| `STATUS.json` | repo | per-puzzle status; validator fails if approval is claimed. |

Data: `issues/issue_001/assets/puzzle-dojo/original-v1/data/`. Rebuild everything:
```
python3 tools/validate_puzzle_original.py --verbose
python3 templates/puzzle-dojo/original-v1/build_pack.py
python3 -m pytest tests/test_puzzle_original.py
```
Seeds: Sudoku 57, Neighborhood Search 1991, Crossword 1991 (`tools/data/crossword_vocab.psv` holds every answer and its original clue).

## Running a playtest
1. Print `PLAYTEST_PACK.pdf` single-sided, US Letter, 100% scale. Give a pencil. No phone or web.
2. The tester records start/stop time, completion, difficulty, legibility, enjoyment and anything ambiguous per puzzle.
3. Check answers only afterwards against `ANSWER_KEYS.pdf`.
4. Aim for 3+ testers, at least one who rarely solves puzzles. File results in `playtests/` (any format) and update `STATUS.json` only with real outcomes.
Sheets are at playtest scale; cells and type meet the G6 minimums. The Page 8 newsprint layout is a separate step after editorial acceptance.
