# Issue 001: Windows run evidence

Output captured on the Windows workstation and committed unchanged. Each folder has a `MANIFEST.sha256` with the
SHA-256 of the zip it came from and of every file in it. These files are records of a run, not production content,
so they sit outside `issues/issue_001/production/`.

- `f2_dedfb71_red/`: the F2 diagnostic probe on the dedfb71 render (step 11 F2 failed 37/38, RED). Committed on
  2026-12-16 under `production/sprint-2026-12-13/evidence/f2_dedfb71_windows/` and moved here unchanged on 2026-12-17.
- `f2_focus_4866783_green/`: the F2 focus probe of the label-interior correction on the same dedfb71 render: current
  F2 4/5, proposed F2 5/5, all five best scores 1.000, all 30 proposed crops at or above 0.900, git status unchanged
  (GREEN). HQ accepted the correction on 2026-12-16
  (`../production/sprint-2026-12-13/directives/HQ_F2_CORRECTION_ACCEPTANCE_2026-12-16.md`).

Why the move: `tools/validate_repo.py` (runner step 10) rejects any text under `issues/*/production/` that matches its
unresolved-placeholder pattern `[[...]]`. The RED probe's `f2_diagnosis.txt` prints OCR edit lists such as
`[['insert', '', 'T']]`, so at `4866783` step 10 would fail. The validator is unchanged; the evidence bytes are
unchanged (both manifests verify); only the folder moved. `tests/test_windows_evidence_gate.py` keeps it that way.
