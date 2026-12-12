# UP-013A return (checkpoint, not an approval)

Recovery: PR #38 head verified as 0ebbaa91ed52d981db138cf53e4db29c58279440 (branch puzzle-dojo/up-011-styled-spread, repo egggggman/underground-press; the directive's spelling 'eggggggman' does not exist, the SHA matches the real repo). All nine UP-012A sources present; no separate UP-012A branch is needed. Generated PDFs were still on disk; they are untracked and regenerable. No history rewritten.

- Revised B: profile `restrained_b2` in press_treatment.py; measurements and caveats in calibration/up-012/CALIBRATION_GATE.md (addendum). Candidate only; Page 2 sample only; not selected.
- Dilation failure reproduced: `python3 tools/repro_dilation_failure.py` runs the regression tests against the module as committed in 076dafe (contains `binary_dilation(protect, iterations=0)`): 4 fail (3 dilation, 1 missing paper_zones parameter). Same tests on the current module: 8/8 pass. Log: calibration/up-012/dilation_reproduction.log.
- Full suite 31 passed; styled validator 38/38.
- Art Desk transfer package: art-desk/transfer/ (six folders, manifest.json with sha256, README) plus untracked zip; built by tools/build_art_transfer.py.
- Editorial verification: art-desk/EDITORIAL_VERIFICATION.md. New finding: Quality Shop is a real Portland business (Stevens Avenue); the 'Shamos family' claim is NOT verified by any source found.

Remaining blockers: editorial selection of the Page 2 treatment; HQ decisions listed in EDITORIAL_VERIFICATION.md; Art Desk execution of the six commissions; human verification of the Shamos claim; human playtests; physical proof and print approval.
