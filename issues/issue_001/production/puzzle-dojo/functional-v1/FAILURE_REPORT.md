# Puzzle Dojo functional recovery - failure report (Issue 001 Prototype v0.1, Pages 8-9)

Authority: HQ P0 "Puzzle Dojo - Functional Recovery". The v0.1 spread is preserved unchanged as evidence
(`issues/issue_001/production/puzzle-dojo/issue_001_pages_8_9.svg` and the original assets). All corrections are in
the separately versioned `functional-v1` set. Nothing here is approved for print.

## Headline

The editor was right: three of the four puzzles had a defect that blocks or misleads a human solver. Sudoku works.
The existing validator (`tools/validate_puzzle_dojo.py`) reports "19 zones, 19 linked assets, 5 immutable puzzle
sources" on the broken spread, because it only checks hashes, zones and Neighborhood Search *data*. It never solves
a puzzle and never reads the printed artwork. Passing validators did not establish solvability, as HQ suspected.

| Puzzle | v0.1 as printed | Root cause category | functional-v1 |
|---|---|---|---|
| Sudoku | **Works.** Exactly one solution. | none | Reused unchanged (same hash). |
| Crossword | Grid solvable; **3 clues do not define their only possible answers**; square numbers print at ~3.2 pt. | Incorrect clues; rendering (legibility) | Three clues corrected (proposed); numbers 6.2 pt, cells 21 pt. |
| Neighborhood Search | Data correct, **printed markers do not sit on their letters**, so the hidden message cannot be read. Letters ~7.2 pt. | Rendering | Regenerated from the data; every letter and ring centred; 8.5 pt letters. |
| Pizza Cipher | Decodes, but **the wheel the instruction depends on is not printed**; instruction ~4.3 pt. | Missing information; instruction; legibility | Wheel, direction, example and Page 9 pointer added; 11 pt instruction. |

## 1. Sudoku - no failure

- Givens read back from the printed glyph data (30 digits) equal `data/sudoku.json` cell for cell.
- Independent backtracking solver: exactly 1 solution; key stored in ANSWER_KEYS.md.
- Printed size is fine (24.9 pt cells).
- Editorial note only: the givens are the well-known published sample grid. Whether a widely circulated puzzle is acceptable
  for an original newspaper is an editorial/originality decision, not a functional one.

## 2. Crossword - "The Bridge Builder"

Evidence method: grid structure sampled from the rendered asset; the printed clue list and square numbers were read back
from the asset's glyph metadata (`data-text`), not retyped; all 74 entries were solved independently and cross-checked.

Findings
1. **Grid and numbering are sound.** 15x15, 180-degree symmetric, connected, no word under 3 letters, 189 white squares,
   37 across + 37 down slots; printed square numbers sit exactly where the recomputed slots start; the clue list covers
   every slot once. (An earlier note of mine that 22-Across lacked a clue was my misreading of a low-resolution crop; the clue is printed.)
2. **Three clues cannot lead to the only answers the grid allows** (incorrect clues; answers forced by crossings):
   | Slot | v0.1 printed clue | Only possible answer | Problem |
   |---|---|---|---|
   | 14-Across | Cold War-era general in a helmet | GORT | Gort is the robot in *The Day the Earth Stood Still*, not a general. |
   | 43-Across | Former House Speaker Cannon's nickname | TRIS | Tris Speaker is a baseball Hall of Famer; the clue describes a different Speaker. |
   | 60-Across | Valentine's Day jump? | LEAP | Valentine's Day (Feb 14) has no jump; the wordplay lands on Leap Day. |
   Proposed replacements (pending editorial approval): 14A "Cold War-era robot in a helmet"; 43A "Baseball Hall of Famer Speaker"; 60A "Frog's jump".
   A solver with these clues can still finish through crossings, which is why the failure was easy to overlook but not acceptable.
3. **Legibility:** square numbers print at 3.3 pt in the asset (about 3.2 pt on the page): not readable at newsprint scale.
   functional-v1: 6.2 pt numbers, 21 pt cells (up from ~19.5 pt).
4. **Watch items (not changed):** 42-Across: both ETH and EDH are valid spellings of the letter, but the grid requires EDH
   (32-Down ROAD); a solver who writes ETH will see ROAT. 19-Down ERLE (Erle Galbraith Jolson) is obscure; 31-Down IDLE is a loose fit for "free of obligations".
   These need human playtest attention (see HUMAN_PLAYTEST_CHECKLIST.md).
5. **Provenance:** the crossword text reads like a professionally constructed puzzle. I could not confirm or rule out that it
   reproduces a published puzzle. Editorial should confirm originality/rights before print. The source asset also carries
   a hidden "Brain Bender" and other page text outside its crop (extraction artifact).
6. **Source data:** there was no machine-readable source; v0.1 exists only as glyph-path vector art extracted from a PDF.
   `data/crossword.json` now holds the grid, entries and the exact v0.1 clue each correction replaces.

## 3. Neighborhood Search

- Data: all 16 words occur exactly once, at the recorded placements; the 12 marked cells spell FOUNDYOURWAY; no marked cell is part of a word. Correct.
- **Failure (rendering):** the SVG prints each row as one spaced string at x=22. A monospace letter plus space advances ~18 pt
  but the grid and the marker dots use a 20 pt pitch. By column 15 the letters have drifted 28 pt (more than a cell) from the
  box and dots. Reproduced in `tools/validate_puzzle_functional.py` (REG check) and visible in the render. A solver following the dots reads the wrong letters.
- **Legibility:** letters print at ~7.2 pt, cells ~9.7 pt. functional-v1: 8.5 pt letters, 11.7 pt cells (page space is the limit).
- Design observation for HQ (not a defect): the 12 message cells are circled from the start, so FOUNDYOURWAY can be read
  without finding any word. That is how v0.1 was specified; kept, flagged in STATUS.json.
- FOUNDYOURWAY semantics and all thematic content preserved.

## 4. Pizza Cipher

- Text decodes with a shift of 3: PHHW PH EHORZ / FDQDO VWUHHW = MEET ME BELOW / CANAL STREET.
- **Failure (missing information + instruction):** the puzzle says "three slices counterclockwise" but prints no wheel, so
  "slices" and "counterclockwise" have no referent. The only help is Page 9 Cipher Corner ("three slices backward", S -> P),
  which Page 8 never mentions and which uses different wording.
- **Legibility:** instruction 7 pt in the asset (4.3 pt placed); cipher text ~6.8 pt placed.
- functional-v1: unchanged instruction sentence, plus an A-Z wheel (clockwise), the example S -> P, "More help: Cipher Corner, page 9."
  Verified geometrically (the validator decodes through the wheel's actual letter positions). Wheel and wording are additions: editorial to confirm.
- Content note: "Canal Street" is a real New York street name; confirm it is intended for Portland, Maine.

## 5. Page 8 layout (rendering/layout)

v0.1 left ~290 x 368 pt empty to the right of the crossword while squeezing three puzzles into 230 pt rows. functional-v1
moves Sudoku into that space and gives Neighborhood Search and Pizza Cipher the freed height. Banner, footer, Puzzle Tip
and Seagullotine quote are linked unchanged. Page 9 is untouched (its Cipher Corner agrees with the new wheel).

## 6. Puzzle Grinder (draft PR #18) review

State: draft, `mergeable_state: dirty`, 16 files, 1,814 additions. Not merged, not expanded.
- It validates immutable hashes, geometry and the Neighborhood Search *data* (placements, marked cells). That duplicates what the
  v0.1 validator already did, so it too would have passed the broken puzzles: it never reads the printed letters against marker positions, never solves, and never checks clues.
- Its useful ideas: a single geometry contract with minimum cell sizes (14 pt) and "reject instead of silently shrinking".
  Applied to the placed size, its 14 pt minimum would have rejected the v0.1 Neighborhood Search (9.7 pt cells); that principle is adopted in gate G6 (with measured thresholds for this page).
- Its Neighborhood Search data check is the same as G2/G3 here; I re-implemented it independently rather than import unmerged code.
- Recommendation: keep #18 draft. If it is revived, add solving, printed-content read-back and human playtest status to its gate; do not treat its pass as solvability.
