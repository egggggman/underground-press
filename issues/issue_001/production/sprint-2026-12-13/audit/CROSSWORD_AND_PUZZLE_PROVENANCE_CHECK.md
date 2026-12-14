# Crossword clue and answer provenance, and printed-puzzle check (2026-12-13)

HQ "Completion Sprint Continuation", item 3 (and the puzzle half of item 5). **Check only: no clue, answer, grid or
puzzle file was changed.**

## Method

1. Re-derived the 13 x 13 grid's entries from `puzzle-dojo/original-v1/ANSWER_KEYS.md` (standard numbering) and compared
   each with the answer key table.
2. Compared every clue and its letter count with the printed text of Page 8 (`styled-v1/issue_001_page_8_puzzle_dojo_styled.html`, sha256 `c324c054…5483`).
3. For every lore and local entry, searched each canon file that `CROSSWORD_PROVENANCE.md` names for the term.
4. Compared the printed Sudoku givens, Neighborhood Search grid and Pizza Cipher text with
   `issues/issue_001/assets/puzzle-dojo/original-v1/data/*.json`, and re-solved the Neighborhood Search message.
5. Compared the printed clues, ciphertext and word list with `PLAYTEST_PACK.pdf` (sha256 `9ca01fac…3107`).

## Results

| Check | Result |
|---|---|
| Grid entries vs answer key | 29 of 29 match; no extra or missing entry |
| Clues and letter counts printed on Page 8 | 29 of 29 printed exactly |
| Canon files named for lore/local entries contain the term | 11 of 11 (BEAR, EVERYBODY, LAND, COUPON, MYRTLE, LAMP, BELL, STORMDRAIN, NOBODY, TUNNEL, ALICE; all files found) |
| Sudoku givens printed vs data (31 givens, reading order) | identical |
| Neighborhood Search grid printed vs data (12 x 15 = 180 letters) | identical; unused letters spell FOUNDYOURWAY |
| Pizza Cipher printed vs data | identical: PHHW PH EHORZ / WKH JUHHQ ODPS decodes (back 3) to MEET ME BELOW / THE GREEN LAMP |
| Playtest pack vs Page 8 | all 29 clues, both cipher lines and all 16 search words present |
| Answer disclosed elsewhere | no: Front Page v004 no longer prints the cipher destination; no other page prints it |

## Points for HQ (no change made)

- **7-Across BEAR, "Great Lost ___ (restaurant and bar)":** the only real-business reference left in the printed
  puzzles. UP-019 judged it independently supported (`up-019/CROSSWORD_DEPENDENCY_FINDING.md`). Decision 22.
- **25-Across LAMP, "Green one marks a meeting spot in the classifieds":** its basis is the contact line of CLS-016
  ("Meet beneath the green lamp at seven."), and CLS-016 is not printed in Issue 001. The green lamp itself appears on
  Pages 2, 5, 7 and in every poll's drop box, so the clue is solvable, but "in the classifieds" points to a classified
  readers cannot find. Decision 23 (clue wording only; no grid change).
- **Open points already on file** (`original-v1/STATUS.json`): 3-letter clue wording, the freeform (not fully checked)
  grid, the search's first-unused-letter rule, and the cipher destination THE GREEN LAMP. These are what the playtest
  is for; see `PLAYTEST_READINESS.md`.
- **Unused vocabulary** (`tools/data/crossword_vocab.psv`) still holds real-business clues (RANCH, SHAMOS, ITALIAN,
  SANDWICH, QUALITYSHOP) and one NOT LOCATED entry (HANDBILL). None is printed; re-source before any future grid.

Editorial acceptance of the crossword remains PENDING; nothing here is a puzzle approval.
