# Issue 001 Completion Sprint (HQ directive, 2026-12-13): production return

Everything Production did for the sprint, mapped to HQ's seven return items. Nothing here is visual, press-treatment,
print or publication approval. No art was generated, no approved advertisement or puzzle geometry changed, nothing was
merged, and PRs #38 to #42 stay draft.

**Latest: `CONTINUATION_REPORT_2026-12-14.md`** (HQ Decisions 13–23, candidate 2026-12-14).

## 1. Repository checkpoint (2026-12-13, read from GitHub)

| PR | Branch | Head | State | Newer work since last report |
|---|---|---|---|---|
| #38 | `puzzle-dojo/up-011-styled-spread` | `38df529` | draft | none |
| #39 | `art-desk/ad-p09-01-correction-package` | `43dbf10` | draft | none |
| #40 | `issue-001/closure-register` | `bdb11b0` | draft | none |
| #41 | `art-desk/ad-p03-01-v003-correction-package` | `091bbcb` | draft | none |
| #42 | `art-desk/ad-p09-01-patch-kit` | `d4ccc89` | draft | none (R1 patch passed assembly, uncommitted) |

The sprint work sits on new draft branches stacked on these, so nothing needs merging:
- `issue-001/completion-sprint-2026-12-13` (this folder, Front Page v004, art candidates, tools, tests), based on PR #41;
- `issue-001/closure-register-sprint-2026-12-13` (closure register update), based on PR #40.

## 2. Art approval and integration register

`ART_INTEGRATION_REGISTER.md` (revision 2), `ART_BINDINGS.json`, `directives/`. HQ Acceptance 002 and 003 were relayed
on 2026-12-13 and are kept verbatim in `directives/HQ_ART_ACCEPTANCE_002_003.md`. All four checksums matched, the
art-only `approval.json` records are written beside the art, and the bindings read `ACCEPTED_ON_FILE`. The unsigned
`approval-drafts/` and revision 1 of the register (`history/`) are kept.

## 3. Individual page proofs

Built by `templates/newspaper-pages/press_pages_art_up020.py` into `pages/` (HTML, fit report, preview; full-size PNG and
PDF in `pages/_generated/`, git-ignored like `pages-5-10/_generated/`).

## 4. Front Page v004 proof and difference evidence

`templates/newspaper-pages/press_page1_v004.py` -> `issues/issue_001/production/page-1-portland/v004/` (see
`V004_NOTES.md`). Difference evidence from `tools/build_sprint_proof.py evidence`: `front-page-v004/banner_evidence_v003_v004.png`
and `front-page-v004/banner_difference.json`.

## 5. Closure register

On `issue-001/closure-register-sprint-2026-12-13`: `issues/issue_001/production/closure/` (the 2026-12-12 version is kept
under `closure/history/2026-12-12/`).

## 6. Validation

`python tools/sprint_2026_12_13_checks.py --json validation.json` and `python -m pytest tests/test_sprint_2026_12_13.py`.
Source-level checks (bindings, slot-only HTML change, banner-only HTML change, protected assets) run anywhere. Pixel
checks run once pages are rendered (Playwright + Chromium + fonts). Rendering is blocked here: see
`RENDER_ENVIRONMENT.md`.

## 7. Playtest and editorial review

`playtest/FACILITATOR_GUIDE.md`, `playtest/RESULTS_TEMPLATE.csv`, `EDITORIAL_REVIEW_CHECKLIST.md`. Ten-page proof:
`tools/build_sprint_proof.py proof` -> `proof/` (labels sit above each page: candidate, art accepted, placeholder).

## Rebuild

Follow `RENDER_HANDOFF.md`: it gives the exact commands, versions, checkpoints, expected outputs and pass conditions.
Restore the committed font subsets with `tools/restore_committed_font_subsets.py` rather than running `fetch_fonts.py`,
whose subsets no longer match the committed pages.


## 8. Continuation (HQ, 2026-12-13T23:13Z): work that needs no browser

HQ accepted the Chromium block (`directives/HQ_COMPLETION_SPRINT_CONTINUATION.md`). Done without rendering, nothing in
copy, ads, puzzles or art changed:

- `audit/EDITORIAL_AND_CONSISTENCY_AUDIT.md`: final editorial, Portland canon, business, calendar, classified and poll audit.
- `audit/CROSSWORD_AND_PUZZLE_PROVENANCE_CHECK.md`: clue, answer and printed-puzzle provenance.
- `audit/GOLDEN_IMAGE_LABEL_RECONCILIATION.md`: checksum labels re-verified on the current branches.
- `audit/PLAYTEST_READINESS.md`: playtest pack and keys checked against the printed puzzles.
- `audit/BRANCH_RECONCILIATION_PLAN.md`: the PR stack, overlaps and a proposed merge order (planning only).
- `RENDER_HANDOFF.md` and `tools/restore_committed_font_subsets.py` (with tests): resume rendering elsewhere.

Decisions for HQ continue the closure register's list (revision 5).

## 9. Production execution continuation (HQ, 2026-12-14T02:33Z)

`directives/HQ_PRODUCTION_EXECUTION_CONTINUATION.md`. The checkout works. Every editorial and art change HQ has ruled
on was already in place, so no copy, ads, puzzles or art changed; unruled decisions stay open in the closure register.
All non-browser validators were re-run (`render_environment.json`, key `run_2026-12-14T02:50Z`). Press-treatment tests
needed scipy until 2026-12-14; scipy 1.18.1 is now installed and the press-treatment tests pass (8/8). Windows rendering package: `windows-render/RENDER_WINDOWS.md`,
`windows-render/render_issue001.ps1`, `tools/lf_run.py`, `tools/render_preflight.py`. Consolidated report:
`IMPLEMENTATION_REPORT_2026-12-14.md`.
