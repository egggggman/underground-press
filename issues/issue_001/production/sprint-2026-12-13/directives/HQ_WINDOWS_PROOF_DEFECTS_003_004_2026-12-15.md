<!-- Verbatim HQ directive as pasted by Nick in the project chat, 2026-12-16T01:41:21Z (message cmsg_01VM9cdqC1f5SVR4SnntcZNUGWjVMy4KotNP4JjHR1NVbq). "&amp;" in the title as it arrived is written here as "&". -->
# HQ — Windows Proof Defects 003 & 004

**Date:** December 15, 2026  
**Department:** Underground Press Production  
**Status:** BLOCKED at step 08

## Controlling evidence

- Draft PR #48
- Commit: `63baf651f65ecd8c398c5b541a6cd07348f5b66e`
- Windows checkout: `C:\up-pr48`
- Run: `run-20261215-203013`

Preserve this checkout and all generated evidence.

## Accepted progress

- Preflight passed.
- All four historical UP-020 HTML checksums verified.
- Front Page v006: 13 fitted zones, zero overflow.
- AROUND THE BLOCK: 8.28 pt.
- Artwork bindings and candidate HTML validation passed.
- No tracked HTML changes.
- Page 10 pixel comparison passed with zero unauthorized changed pixels.

Do not reopen these completed corrections without evidence of regression.

## Defect 003 — Historical preview preservation

The protected-file validator reports two modified historical files:

- Page 8 styled preview JPEG.
- Page 9 styled preview JPEG.

Identify the exact writer responsible.

Correct the rendering workflow so fresh Windows render outputs cannot overwrite protected historical previews. Preserve the original files and their checksums.

Do not remove these files from protection or add an exception merely to pass validation.

## Defect 004 — Page 9 pixel isolation

Reported results:

- Total changed pixels: 5,454,145.
- Changed pixels outside authorized region: 4,554,716.
- Page 10 unauthorized changed pixels: zero.

Page 9 source and component validation passed.

Investigate:

1. Baseline and candidate generation order.
2. Exact input and output paths.
3. Whether both images use identical press-treatment parameters.
4. Random seeds and deterministic rendering behavior.
5. Whether the validator compares the intended processing stages.
6. Whether a fresh baseline and candidate rendered in the same environment isolate the authorized artwork panel.

Establish the root cause before implementing a correction.

Retain the existing authorized region, six-point margin and zero unauthorized changed-pixel requirement.

## Authorization

HQ authorizes bounded technical diagnostics and regression-tested corrections for Defects 003 and 004 only.

Return:

- Root-cause findings for each defect.
- Preserved original RED evidence.
- Exact changed files and implementation explanation.
- Regression tests, including deliberate failure cases.
- Updated closure register.
- New draft checkpoint and checksum-verified Windows rendering package.
- Explicit READY or BLOCKED disposition.

No new artwork, editorial changes, layout redesign, threshold relaxation, historical checksum replacement, security changes, merges or publication.

Physical Prototype 001 remains the next major deliverable.

COWABUNGA!
