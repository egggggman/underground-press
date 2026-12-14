# Issue 001 production checkpoint reconciliation (2026-12-14)

Directive: HQ "Production Checkpoint Reconciliation", relayed by Nick 2026-12-14T02:55Z
(`directives/HQ_PRODUCTION_CHECKPOINT_RECONCILIATION.md`).

## 1. Items HQ asked to recover

| Item | Where Production searched | Result |
|---|---|---|
| HQ Art Acceptance 004 | whole channel history (Dec 12 20:16Z to Dec 14 02:55Z), the Page 03, 05-07, 09, 10 and closure-register threads, every branch of the repository, the shared project folder and all 38 uploads | **Not found.** No text and no checksum on record. No approval record written. |
| HQ Art Acceptance 005 | same | **Not found.** No approval record written. |
| Collector's File r4 | HQ "Portland Harbor No. 002 Editorial Disposition" (relayed 2026-12-14T01:51Z) | **Found, staged only.** The wording is staged as draft r4 on PR #45 (`art-desk/ad-p10-01-v001-intake` at 203cf70, `.../intake-2026-12-13/AD-P10-01_final_review_r4.md`). That directive says to preserve the live Page 10 text "until the versioned correction is authorized" and that "formal art acceptance remains pending". No such authorization is on record, so the live Page 10 copy is unchanged and the cap-002 art (07321b51...) is not placed. |
| Decisions 13-23 | same | **No HQ rulings found.** These decisions were opened by Production in closure register revisions 1 and 5 as questions for HQ; no ruling text on any of them has been relayed. No copy was changed. |

If HQ granted Acceptances 004/005 or ruled on Decisions 13-23 in another conversation, Production
needs the text itself (checksums for art, exact wording for copy) to implement them.

## 2. What is in the production sources (checkpoint PR #43 head)

| Page | Accepted art | Source file | In candidate HTML | Check |
|---|---|---|---|---|
| 01 | AD-P01-01 v001 (earlier approval) | `issues/issue_001/art-desk/replacements/AD-P01-01/v001/art.png` | `production/page-1-portland/v004/issue_001_page_1_portland_candidate_v004.html` | 528db3762ead == approval.json |
| 03 | AD-P03-01 v003 R1, Acceptance 003 | `.../AD-P03-01/v003/art.png` | `sprint-2026-12-13/pages/issue_001_page_3_neighborhood_watch_art_candidate_up020.html` | 96f438c5... declared == file == ART_BINDINGS |
| 05 | AD-P05-01 v001, Acceptance 002 | `.../AD-P05-01/v001/art.png` | `.../issue_001_page_5_arts_music_entertainment_art_candidate_up020.html` | f2657a9b... |
| 06 | AD-P06-01 v001, Acceptance 002 | `.../AD-P06-01/v001/art.png` | `.../issue_001_page_6_business_neighborhood_life_art_candidate_up020.html` | 967f1ec2... |
| 07 | AD-P07-01 v001, Acceptance 002 | `.../AD-P07-01/v001/art.png` | `.../issue_001_page_7_community_classifieds_art_candidate_up020.html` | 4c40cad4... |

Front Page v004 banner reads "THREE MARKS ARE NOT THREE PEOPLE." and no longer contains the cipher answer.
Editorial rulings on record (ER-01 to ER-09, ER-11 to ER-13, ER-15, ER-16, UP18-A1 to A7) are implemented and
pass `validate_editorial_inventory` and `validate_up019`; ER-14 still needs HQ naming approval.
Approval records were not duplicated.

## 3. Validation after scipy

- scipy 1.18.1 installed in the isolated cloud environment (PyPI).
- `tests/test_press_treatment.py`: 8 passed.
- Full pytest: 69 passed, 1 failed (`test_rpr003_portability`, no Chromium).
- `validate_puzzle_styled` and `compose_press` (Pages 8-9): still need Chromium; `validate_puzzle_styled` also needs tesseract. Both run on the Windows workstation.
- All other validators unchanged from the 2026-12-14 implementation report.

## 4. Windows package

scipy is now pinned to 1.18.1 in `windows-render/RENDER_WINDOWS.md` and `RENDER_HANDOFF.md`. Nothing else changed.
