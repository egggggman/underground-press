# UP-012A return (checkpoint, not an approval)

No merges, no historical overwrites, no print or publication approval. Page One untouched.

1. **Calibration gate**: `issues/issue_001/production/calibration/up-012/` (CALIBRATION_GATE.md, full_page_comparison.jpg, detail_{paper,typography_body,typography_headline,illustration}.jpg, measurements.json). Recommendation: B restrained with a paper lift and less ink speckle on display type. **Stopped for editorial selection; nothing propagated to Pages 3-10.**
2. **Regression tests**: `tests/test_press_treatment.py` (7 tests: protected pixels identical, treat() not a no-op, protect mask not dilated, plate art treated, deterministic/seed-sensitive, sane non-NaN output, paper-zone tone grade ignores panels) and `tests/test_clue_corrections.py`. Whole suite: 30 passed. Not mutation-tested against the original iterations=0 bug.
3. **Puzzle Dojo refinements**: header-tag pills, darker ink, validator 38/38 (see styled-v1/README.md). Pizza Cipher verified in the printed raster: ciphertext reads PHHW PH EHORZ / WKH JUHHQ ODPS, decodes at shift 3 to MEET ME BELOW / THE GREEN LAMP, wheel A-Z in order at 13.85 degrees.
4. **Historical clue corrections**: recorded as an overlay (`issues/issue_001/assets/puzzle-dojo/functional-v1/data/clue_corrections.json`: GORT, ERLE, EDH, IDLE-optional). The functional-v1 files are left byte-identical because of the no-overwrite rule; HQ can instruct that the fixture be regenerated with the overlay. Original-v1 (the printed crossword) does not contain these entries.
5. **Crossword provenance**: `original-v1/CROSSWORD_PROVENANCE.md`. The three previously unlocated lore entries trace to docs/CANON.md item 8, docs/NEWSROOM_CHARTER.md line 42 and content/classifieds/inventory.json CLS-016. One unused lore entry remains NOT LOCATED (do not use until confirmed).
6. **Art Desk register**: `issues/issue_001/art-desk/ART_DESK_REGISTER.md` (81 slots across Pages 2-10 plus Page One), crops, scan.json, and six commission packets AD-P03-01, P05-01, P06-01, P07-01, P09-01, P10-01.
7. **Page 6 resolved**: lead is Quality Shop (BSP-002); Crust Bucket is a small secondary spotlight (and the Page 9 advertiser). Facts still need human verification before print.
8. **Seagullotine**: the source raster contains CANAL STREET, a Tony's Pizza / 2 CANAL ST. poster and a MANHATTAN SEWER DIVISION plaque, plus a subway-style map and an unconfirmed 'Mystery Chamber' headline. Packet AD-P09-01 corrects the first three and flags the last two for HQ. The correction is commissioned, not made; the approved original is untouched.

## Remaining genuine blockers
- Editorial selection of the Page 2 treatment (A/B/C or B-with-tweaks).
- Art Desk execution of the six packets (no art was generated here).
- HQ decisions: sewer-cap numbering and motif for No. 002, the subway-map and 'Mystery Chamber' flags, whether to regenerate functional-v1 with the clue overlay, Crust Bucket spotlight vs ad conflict, Quality Shop fact verification.
- Human playtests, physical proof, print approval.
- Printed v0.1 Page 8/9 art still shows the old ciphertext (superseded by the styled pages in this repo).
