# Production dependency and branch reconciliation plan (2026-12-13)

HQ "Completion Sprint Continuation", item 6. **Planning only.** No branch was merged, rebased, retargeted or pushed for
this plan, and no PR changed state. All Issue 001 PRs stay draft. Read from GitHub and `git` at 2026-12-13T23:40Z.

## The stack as it stands

```
main  ed58b0b
└─ #25  puzzle-dojo-golden-skin            7cb57ce   ready-for-review   (1 commit behind main: CI fix #28)
   └─ #27  ads/approved-art-import          0323b26   ready-for-review   (has main merged in)
      └─ #33  pages/issue-001-pages-2-3     a418eab   ready-for-review
         └─ #34  pages/issue-001-page-4     88f925a   ready-for-review
            └─ #35  pages/issue-001-pages-5-10   2b93977   ready-for-review
               └─ #38  puzzle-dojo/up-011-styled-spread   38df529   DRAFT
                  │     (merges in #36 functional-recovery-v1, #37 up-009-originality and
                  │      visual/up-007-press-treatment-checkpoint, which has no PR)
                  ├─ #39  art-desk/ad-p09-01-correction-package   43dbf10  DRAFT  (2 behind #38)
                  │  └─ #42  art-desk/ad-p09-01-patch-kit         d4ccc89  DRAFT
                  ├─ #40  issue-001/closure-register               bdb11b0  DRAFT  (2 behind #38)
                  │  └─ #44  issue-001/closure-register-sprint-…   (this revision) DRAFT
                  ├─ #41  art-desk/ad-p03-01-v003-correction-package 091bbcb DRAFT
                  │  └─ #43  issue-001/completion-sprint-2026-12-13 (this revision) DRAFT
                  └─ #45  art-desk/ad-p10-01-v001-intake          6879bbe  DRAFT  (opened 23:21Z by another session)
```

"2 behind #38" means the branch was cut before the Page 05/06/07 intake (`03ead0d`) and the Page 03 v002 intake
(`38df529`). Nothing in it depends on those commits.

## Overlap between the leaves

| Pair | Files changed by both since #38 | Expected conflict |
|---|---|---|
| #43 and #42 | none | none |
| #43 and #44 | none | none |
| #42 and #44 | none | none |
| #45 and #43 | `issues/issue_001/art-desk/replacements/STATUS.md` | none: git merges it cleanly, and the file is generated |

Local trial (never pushed): #43, #42, #44 and #45 merged into one throwaway tree without conflict. In that tree
`tools/art_replacement_intake.py` regenerated `STATUS.md` byte-identical to the merged file,
`tools/validate_repo.py` passed and pytest gave 66 passed, 1 skipped (scipy), with the Chromium test deselected.

## Dependencies that are not branches

| Need | Blocks | Where |
|---|---|---|
| Chromium for Playwright 1.66.0 (build v1259) | every PNG/PDF proof, pixel checks, ten-page proof, `test_rpr003_portability` | `../RENDER_HANDOFF.md` |
| The committed font subsets (not today's upstream fonts) | byte-identical rebuilds and fair pixel comparisons | `tools/restore_committed_font_subsets.py` |
| scipy | press treatment of Pages 8 and 9 (`compose_press.py`), `test_press_treatment`, `validate_puzzle_styled` | not authorized here; listed in the handoff |
| tesseract (command-line) | `validate_puzzle_styled` raster read-back | handoff |
| Art Desk: Page 09 R2 to R4 patches; HQ judgement on R1 and on Page 10 No. 002 (#45) | items 1 and 11 | Art Desk, HQ |

## Proposed order, when HQ authorizes merging (not authorized now)

1. HQ decides whether the ready-for-review base PRs (#25, #27, #33, #34, #35) are reviewed and merged in order, or
   whether Issue 001 lands as one squash of the whole stack. The plan below works for either.
2. Bring #25 up to `main` first (it lacks only the CI path-filter commit from #28).
3. Merge upward one PR at a time: #25, #27, #33, #34, #35, then #38. After each merge, retarget the next PR's base to
   `main` rather than merging branches into each other, so each PR's diff stays what reviewers saw.
4. Then the four leaves off #38, in this order, because later ones add to what earlier ones record: #41 → #43 (art
   integration and Front Page v004), #39 → #42 (Page 09 kit), #45 (Page 10 intake), #40 → #44 (closure register last,
   so its final revision can cite the merged commits).
5. After each merge: run `tools/art_replacement_intake.py` (it regenerates `STATUS.md`), `tools/validate_repo.py`
   and pytest; with Chromium available, also the sprint checks and the render steps in `../RENDER_HANDOFF.md`.
6. Leave `agent/repository-cleanup` (#15) and `feature/repeatable-newspaper-production` (#14) out of this stack;
   only `visual_benchmarks.json` from `6424114` is proposed for copying (Golden Image reconciliation, decision 13).

None of these steps is a merge request. Merging, retargeting and closing PRs need HQ's word.
