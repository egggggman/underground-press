# Puzzle Dojo human playtest: facilitator guide (Issue 001)

Prepared for the HQ Completion Sprint (2026-12-13), section E; updated 2026-12-18 (where the v2 PDFs' checksums are; actual-size newsprint check) and 2026-12-14 for the v2 pack (HQ Decision 23:
25A LAMP clue now "Green ___ community room, listed in the City Beat calendar"; answer, letter count, crossings and grid
unchanged). Use only the v2 pack; the original-v1 PDFs (`9ca01fac…3107`, `054934b9…8597`) carry the old 25A clue and are
kept as the v1 record. This guide runs the playtest; it does not change any
puzzle. Puzzle geometry, clues, givens and answers are exactly those in
`issues/issue_001/assets/puzzle-dojo/original-v1/data/` (validator: 39/39 checks pass, 2026-12-13 and again 2026-12-14 after Decision 23), which are also the
puzzles printed on the styled Pages 8-9 (`templates/puzzle-dojo/styled-v1/build_html.py` reads the same data).

## What to print

| File | Who gets it | How |
|---|---|---|
| `issues/issue_001/production/puzzle-dojo/playtest-v2-2026-12-14/PLAYTEST_PACK.pdf` (built on the Windows workstation, step 07a of `run-20261216-195941`; its SHA-256 is in the continuation run `run-20261217-195120-resume`'s OUTPUT_SHA256.txt, because the first run stopped before writing checksums) | each tester | US Letter, single-sided, 100% scale. Instructions, the four puzzles and a two-page record sheet. No answers, no difficulty labels. |
| `issues/issue_001/production/puzzle-dojo/playtest-v2-2026-12-14/ANSWER_KEYS.pdf` (same step; the Markdown key `ANSWER_KEYS.md` is already in that folder) | facilitator only | Keep it away from testers until they hand in. |
| `RESULTS_TEMPLATE.csv` (this folder) | facilitator | One row per tester per puzzle. |
| Optional newsprint check: Pages 8 and 9 from the actual-size print file (`../PROTOTYPE_AND_PLAYTEST_INSTRUCTIONS_2026-12-18.md`, section B), at 100% | one or two testers, after the pack | Only to judge legibility at the printed size; solving happens on the pack. Not the review proof PDF: its sheets carry a label bar and are 11 x 17.625 in, so they do not print at actual size on 11 x 17. |

## Who

- At least three testers; at least one who rarely or never solves puzzles.
- Nobody who has seen the answer keys, the data files or this repository.
- Record only a first name or initials, or nothing. Don't record ages or contact details.

## Session

1. Give each tester the pack, a pencil and no phone. Read out nothing beyond the pack's own instructions: whether the
   rules are clear without help is part of what we test.
2. Testers do the four puzzles in any order, writing start and stop times, and fill the record sheet.
3. Stop a puzzle at 30 minutes if it isn't finished; mark it "partly" and note where they stopped.
4. After hand-in, check answers against the v2 `ANSWER_KEYS.pdf`, then ask the questions below.
5. Enter one row per tester per puzzle in `RESULTS_TEMPLATE.csv` (copy it, don't overwrite it).

## Questions to ask after hand-in (these are the open points on file)

| Puzzle | Question | Open point it answers |
|---|---|---|
| Crossword | Which clues felt unfair or had two readings? Were the 3-letter clues guessable? | clue wording review, especially 3-letter entries (`original-v1/STATUS.json`) |
| Crossword | Did the unchecked squares (freeform grid) cause trouble? | is a freeform (not fully checked) grid acceptable? |
| Sudoku | Did it feel like the stated level? Where did you get stuck? | difficulty assessment "Medium" (locked candidates, 31 givens) |
| Neighborhood Search | Did you understand the "first unused letter in each row" rule without help? | rule clarity |
| Pizza Cipher | Did the answer read as a sensible place in the paper's world? | destination THE GREEN LAMP (HQ may choose another canon-safe destination) |
| All | Could you read the print comfortably? Anything too small or too faint? | legibility at playtest scale (G6 minimums) |

## Filing results

- Put completed sheets (scans or photos) and the filled CSV in
  `issues/issue_001/production/puzzle-dojo/original-v1/playtests/<date>/`.
- Update `original-v1/STATUS.json` `human_playtest` only with real outcomes (for example
  `DONE 2026-12-15: 3 testers, see playtests/2026-12-15/`). The validator refuses an approval claim; editorial
  acceptance stays HQ's.
- If testers find a broken clue or an unsolvable step, record it as a finding. Changing a puzzle is a separate,
  HQ-approved revision; geometry is frozen.

## What this does not cover

Editorial acceptance of clues (HQ), visual approval of Pages 8-9, print approval and publication.
