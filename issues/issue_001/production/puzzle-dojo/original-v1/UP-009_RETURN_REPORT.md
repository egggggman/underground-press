# UP-009 return report - Puzzle Dojo original-v1

No publication approval. No merges. PR #36 and its 66+ checks are untouched; PR #18, #27 and the Issue #1 locks are unchanged; Page One untouched.

## Delivered
1. **Original candidates** (data in `assets/puzzle-dojo/original-v1/data/`): 13x13 freeform crossword (29 entries, 10 canon), Medium Sudoku (31 givens, seed 57), 12x15 Neighborhood Search with reward-based message, Pizza Cipher with a canon-supported destination.
2. **Independent verification**: `tools/validate_puzzle_original.py` - 38 checks with its own Sudoku counter, 8-direction word scanner, run scanner and cipher decoder; 9 mutation tests prove it fails on broken data.
3. **Separate answer keys**: `ANSWER_KEYS.pdf/.md`.
4. **Spoiler-free playtest pack**: `PLAYTEST_PACK.pdf` (records completion, time, difficulty, ambiguity, legibility, enjoyment).
5. **Updated gates**: G8 provenance, G9 originality, G10 difficulty (docs/PUZZLE_ACCEPTANCE_GATES.md, D-012 proposed).
6. **UP-007 checkpoint**: branch `visual/up-007-press-treatment-checkpoint` (commit 076dafe).

## Corrected-clue and flagged-entry verification (repaired fixture, not the originals)
| Entry | Finding | Recommendation |
|---|---|---|
| 14A GORT | Gort is the robot of *The Day the Earth Stood Still* (1951); weapon fires from beneath a visor. "Helmet" is loosely supported. | Approve entry; prefer "Robot with a visor in a 1951 film". |
| 43A TRIS | Tristram E. "Tris" Speaker, Baseball Hall of Fame 1937. | Approve as is. |
| 60A LEAP | Plain definition. | Approve. |
| 19D ERLE | "Singer and actress ___ Jolson" is wrong: Erle Galbraith was an X-ray technician and occasional actress, Al Jolson's fourth wife; Jolson was the singer. | Reword, e.g. "Al Jolson's fourth wife ___ Galbraith". |
| 42A EDH | Eth is also spelled edh (valid). Thorn and eth are different letters used interchangeably in Old English. "Resembling a thorn" is loose. | Reword, e.g. "Old English letter for 'th', also spelled eth". |
| 31D IDLE | Acceptable but loose. | Optional: "Not busy". |
Sources: en.wikipedia.org/wiki/Gort_(The_Day_the_Earth_Stood_Still); variety.com/2004/scene/people-news/erle-jolson-krasna-1117898338; sabr.org Tris Speaker bio and baseball-reference.com/bullpen/Tris_Speaker; en.wikipedia.org/wiki/Eth.

## Canon check: Canal Street
Absent from docs/CANON.md, DECISIONS.md and world/. Appears only as a legacy NYC placeholder in `design-system/tokens/sample_content.json` and Page 9 art. Replaced by THE GREEN LAMP, an existing approved classified ("Meet beneath the green lamp at seven", content/classifieds/inventory.json). Cipher and key regenerated (shift 3); Page 9 Cipher Corner text (S -> P, K -> H) still matches. **Note:** the printed Page 8/9 art still shows the old ciphertext; swapping it is a separate approved-art decision.

## Difficulty assessments (predictions until playtested)
- Sudoku: Medium - 45 naked singles, 5 hidden singles, 3 locked-candidate steps, nothing harder.
- Crossword: 29 entries, many 3-4 letter; expect 10-20 min; freeform grid has unchecked cells (easier to enter, fewer crossings to help).
- Neighborhood Search: 16 words, 8 directions, 76 unused cells; the extra rule is the risk - playtest it.
- Cipher: Caesar shift 3 with wheel and worked example; ~2 min.

## Puzzle Grinder (PR #18) reuse review
Reusable concepts only: validate-neighborhood placement counting, 14 pt minimum-cell geometry, hash checks. Not imported, not merged. Its Neighborhood message mechanic is premarked-letter based and is not compatible with HQ's reward rule.

## Remaining editorial decisions
1. Accept freeform (not fully checked) crossword, or invest in a larger vocabulary for a fully checked grid?
2. Approve/replace the three repaired-fixture rewordings above (ERLE, EDH, GORT).
3. Approve THE GREEN LAMP as the cipher destination (or choose another).
4. Approve the first-unused-letter-per-row rule after playtest.
5. Page 8 layout and swap of printed art for original-v1 (needs approvals; not done).
6. Who runs the playtests; sign-off criteria.
