# Issue 001 Production Continuation (HQ, relayed 2026-12-14T03:04Z): consolidated report

**Status: READY for Windows rendering of the 2026-12-14 candidate HTML; BLOCKED on Acceptance 005, Acceptance 004 and
the Chromium renders.** Nothing here is visual, press-treatment, print or publication approval. No art was generated,
nothing was merged, and every PR stays draft.

Starting checkpoints kept: PR #43 `e51571e`, PR #44 `bb997ac`, closure register revision 7, press tests 8/8, pytest
69 pass / 1 Chromium failure. The directive is kept verbatim in
`directives/HQ_ISSUE_001_PRODUCTION_CONTINUATION_2026-12-14.md`.

## A. Decisions 13 to 23: implemented in the production sources

Full table with source paths, the checks HQ asked for first, and the candidate HTML SHA-256 values:
`../candidate-2026-12-14/README.md`. Copy edits are a versioned layer (`../hq-2026-12-14/revisions/`) applied by
`templates/newspaper-pages/up018.py`; the masters, COPY.md and the inventory files are kept as they were.

| # | Where it lands |
|---|---|
| 13 | `design-system/issue-production-v1/page_contract.json` now has `page_one_execution_benchmark_sha256` and `golden_image_sha256`; consumers and a regression test updated; both images and values kept |
| 14 | Front Page v005 (`page-1-portland/v005/`) |
| 15 | Page 3 ledger line, after checking it against the witness records |
| 16 | Page 3, kept under UNCONFIRMED |
| 17 | Page 2 pencil note: LOUDER IS NOT CLEARER. |
| 18 | Page 2 cross-reference: Page 1 |
| 19 | Page 6 caption credit "A reader", after checking LTR-010's provenance |
| 20 | Calendar CAL-002, CAL-011, CAL-020 and the Page 2 listening hour; room bookings and weekdays rechecked, no clashes |
| 21 | "staffed press drop" in public references; "press drop workbench" kept; poll wording unchanged |
| 22 | 7A BEAR kept with its provenance |
| 23 | 25A LAMP clue in `crossword.json`, vocabulary, provenance, styled Page 8 HTML and playtest pack v2; answer, length, crossings and geometry unchanged (test added) |

## B. Acceptance 005 (AD-P09-01 Seagullotine): BLOCKED

No file with SHA-256 `dfc9ad16972dd09e1b6addbcc526e5838985463e705ffffec4d72985e1c78e71` exists in the project's uploads,
the shared project files, the repository (all branches), or the page 09 thread. The only pieces present are the patch
kit (PR #42) and the Art Desk's R1 patch (never committed). No approval record was written and Page 9 is unchanged.
**HQ needs to send the assembled `source_raster.png` or the four R1 to R4 patches**; integration will then follow the
patch-kit verify.

## C. Acceptance 004 (AD-P10-01): text not recovered

No record written. AD-P10-01 v001 (`07321b51…b244`), Collector's File r4 (PR #45), the alpha channel, Sewer Cap
No. 001 and the collector frame are untouched. The live Page 10 copy is unchanged.

## D. Validation (cloud computer)

| Check | Result |
|---|---|
| `tools/validate_repo.py` | passed |
| pytest | 72 passed, 1 failed (`test_rpr003_portability`: needs Chromium) |
| `tests/test_press_treatment.py` (scipy 1.18.1) | 8/8 passed |
| `tools/sprint_2026_12_13_checks.py` | bindings, art_html, v004_html, protected, candidate_hq20261214 PASS; pixel checks need renders |
| `validate_pages_5_10_content.py` | passed (masters) and passed `--candidate` |
| `validate_page1_candidate.py` | v001, v002, v003, v005 valid |
| `validate_up019`, `validate_editorial_inventory`, `validate_page_4_selection`, `validate_puzzle_dojo` | passed |
| `validate_puzzle_functional` / `validate_puzzle_original` | 67/67, 39/39 |

Not run here: every render, `validate_puzzle_styled.py`, the playtest PDFs and the ten-page proof (Chromium blocked by
the environment, accepted by HQ on 2026-12-13).

## E. Windows rendering package

`windows-render/render_issue001.ps1` and `RENDER_WINDOWS.md` add steps 05a (Front Page v005), 05b (candidate pages),
07a (playtest pack v2), 09a and 09b (candidate validators) and 13a (candidate ten-page proof). `RENDER_HANDOFF.md`
section 0 gives the commands, expected outputs and pass conditions; `render_environment.json` records the candidate
HTML SHA-256 values, which the preflight checks. The candidate checkpoint is the PR #43 commit that adds this report.

## F. Remaining blockers

1. Acceptance 005 raster or patches from HQ (Page 9).
2. Acceptance 004 text or a fresh HQ authorization (Page 10).
3. Renders and the ten-page proof on the Windows workstation; watch the longer 25A clue and the Decision 15 line for overflow.
4. Human Puzzle Dojo playtest with pack v2; physical print proof; publication authorization.
