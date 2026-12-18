# Issue 001: actual-size physical prototype and human puzzle playtest instructions (2026-12-18)

Prepared under HQ "Issue 001 Production Validation Acceptance" (2026-12-18), authorized action 7. These are
instructions only. Printing the prototype, running the playtest, HQ visual acceptance and physical print approval are
separate steps, each with its own decision. No page, artwork, copy or puzzle changes here.

## A. What the prototype is made from

| Fact | Value | Source |
|---|---|---|
| Page size | 11 x 17 in (792 x 1224 pt), no bleed in the layout | `templates/newspaper-pages/press_pages.py` (`@page{size:792pt 1224pt}`) |
| Page renders | 2112 x 3264 px each, which is 192 ppi at actual size | `tools/build_sprint_proof.py` (W, H) |
| Ten pages | the art candidate proof's sources: Front Page v006; candidate 2026-12-14 Pages 2, 3, 5, 6, 7; production Page 4; styled Page 8; art candidates Pages 9 and 10 | `tools/build_sprint_proof.py` `pages_art20261214()` |

The review proof PDFs are not actual size: each sheet is the page plus a 120 px label bar (11 x 17.625 in). Printing
them at 100% on 11 x 17 paper cuts off part of the page; scaling them to fit makes the page about 3.5% too small.

**Print file (prepared after the evidence transfer, not yet made):** one PDF of the same ten page images, no labels,
each page exactly 11 x 17 in, pixels unchanged, assembled from the PNGs bound in the candidate binding. Where the
Windows run also wrote a page PDF at actual size (Page 4 and Front Page v006 already have one), the record will say
which form each page uses. A second version on 12 x 18 in sheets adds trim marks and a 4 in scale bar outside the
page. Assembling these files reuses rendered pages and renders nothing new.

## B. Printing the actual-size prototype

1. Check the print file's SHA-256 against the binding before printing.
2. Print every page at **100% / Actual size**. Never "Fit", "Shrink oversized pages" or "Scale to paper".
3. Choose one of these, in order of preference:
   - **12 x 18 in (or 13 x 19 in) sheets, trimmed:** print the trim-mark version and cut each sheet to 11 x 17 on the
     marks. This is the only way most office printers give a full page to the edge.
   - **Borderless 11 x 17 (Tabloid/Ledger):** only if the printer supports it and its borderless "expansion" can be
     set to none or minimum (expansion enlarges the page).
   - **11 x 17 with the printer's normal margins:** acceptable for a first look. The printer leaves the outer edge
     blank (about 0.2 in on each side, depending on the printer). Note on the review sheet that the edges were not
     printed.
4. Measure the scale bar on the trim-mark version (4 in), or the page width on a trimmed or borderless sheet
   (11 in). If it is off by more than 1/16 in, the print was scaled: reprint.
5. Paper: plain uncoated paper, 20-24 lb bond or similar. This checks size, legibility and layout, not colour; office
   printers will not match press colour.
6. Single-sided, one page per sheet, in page order 1-10.

**Folded mock-up: needs an HQ decision first.** A folded tabloid carries four pages per printed sheet, and Issue 001
has ten pages, which is not a multiple of four. How the ten pages would sit in a folded copy (for example two folded
sheets plus a single leaf) is an editorial and production choice for HQ. Until HQ decides, the prototype is the flat
set, read in order, with Pages 8 and 9 laid side by side as the Puzzle Dojo spread.

## C. What to look at on the printed pages

Record findings on `PROTOTYPE_REVIEW_SHEET.csv` (this folder): one row per finding, with the page, where on the page,
what you saw and how much it matters. Photograph any finding next to a ruler.

- Smallest type on each page: can it be read comfortably at arm's length?
- Headlines, kickers and tabs: do they read at the printed size, and is anything crowded?
- Artwork (Pages 1, 3, 5, 6, 7, 9, 10): any visible pixelation, banding or soft edges at 192 ppi?
- Puzzle Dojo (Pages 8-9): can the crossword and sudoku be filled in with a pencil at this size?
- Page order, page numbers and department names on each page.
- Anything that looks cut off at the edges (note which printing option was used).

A finding is a record for HQ. It does not change a page; any correction is a separate, authorized revision.

## D. Human puzzle playtest

Follow `playtest/FACILITATOR_GUIDE.md` (updated 2026-12-18). In short:

1. Use the v2 pack only: `issues/issue_001/production/puzzle-dojo/playtest-v2-2026-12-14/PLAYTEST_PACK.pdf` (each
   tester) and `ANSWER_KEYS.pdf` (facilitator only), built on the workstation at step 07a. Check both SHA-256s
   against the resume run's `OUTPUT_SHA256.txt` (or the candidate binding, once written) before printing.
2. Print the pack on US Letter, single-sided, at 100%.
3. At least three testers who have not seen the keys or this repository, at least one who rarely solves puzzles.
   Record only initials or nothing.
4. Testers solve on the pack. One or two testers can then look at Pages 8 and 9 from the actual-size print (section
   B) to judge legibility at newspaper size.
5. Enter results in a copy of `playtest/RESULTS_TEMPLATE.csv`; file sheets and the CSV under
   `issues/issue_001/production/puzzle-dojo/original-v1/playtests/<date>/`.

The playtest checks the puzzles. It does not approve clues (HQ), Pages 8-9 visually, print or publication.

## E. Gates that stay separate

| Gate | Who | Status on 2026-12-18 |
|---|---|---|
| Windows production validation | HQ | accepted (GREEN), `8cd0d7d` |
| Visual acceptance of the ten-page candidate | HQ | not started; needs the checksum-bound candidate |
| Actual-size physical prototype | Nick prints, HQ reviews | instructions ready; print file follows the transfer |
| Human puzzle playtest | facilitator and testers | instructions ready; not run |
| Physical print approval | HQ | not started |
| Publication | HQ | not authorized |
