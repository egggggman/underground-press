# Puzzle Dojo playtest pack v2 (2026-12-14)

The v1 pack in `../original-v1/` with one change: crossword 25A LAMP reads "Green ___ community room, listed in the City
Beat calendar" (HQ Decision 23, 2026-12-14). Answer, letter count, crossings and grid are unchanged
(`tools/validate_puzzle_original.py`: 39/39). 7A BEAR is kept with its existing provenance (HQ Decision 22).

| File | Status |
|---|---|
| `ANSWER_KEYS.md` | built here 2026-12-14 (`build_pack.py --md-only`), sha256 `d31b1c781eccbbb1d66189309a944e908decff9dcf3f1a7cc6a94876c1f5ff25` |
| `PLAYTEST_PACK.pdf`, `ANSWER_KEYS.pdf` | not built here: they need Playwright Chromium (blocked in the cloud environment). Built on the Windows workstation by `render_issue001.ps1` step 07a. |

Rebuild:

    python templates/puzzle-dojo/original-v1/build_pack.py --out issues/issue_001/production/puzzle-dojo/playtest-v2-2026-12-14

The facilitator guide is `../../sprint-2026-12-13/playtest/FACILITATOR_GUIDE.md`. Not a puzzle or publication approval;
the human playtest is still to be run.
