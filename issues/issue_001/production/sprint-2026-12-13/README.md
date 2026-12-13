# Issue 001 Completion Sprint (HQ directive, 2026-12-13): production return

Everything Production did for the sprint, mapped to HQ's seven return items. Nothing here is visual, press-treatment,
print or publication approval. No art was generated, no approved advertisement or puzzle geometry changed, nothing was
merged, and PRs #38 to #42 stay draft.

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

```
python templates/newspaper-pages/fetch_fonts.py                       # once: fonts (needs fontTools)
#   then check the subsets against RENDER_ENVIRONMENT.md: today's upstream subsets differ from the committed pages'
python templates/newspaper-pages/press_page1_v004.py                  # Front Page v004
python tools/build_sprint_proof.py v003-baseline                      # v003 re-rendered in the same session
python tools/build_sprint_proof.py evidence                           # banner difference evidence
python templates/newspaper-pages/press_pages_art_up020.py --with-baseline
python tools/sprint_2026_12_13_checks.py --json issues/issue_001/production/sprint-2026-12-13/validation.json
python tools/build_sprint_proof.py proof                              # needs Pages 8, 9, 10 rendered too
```
