<!-- Verbatim HQ directive as pasted by Nick in the project chat, 2026-12-15T22:36:04Z (message cmsg_01VM9cdqC1f5SVR4SnntcZNU41utE2JgQq9zuecsiV3EhM). -->
# HQ — WINDOWS PROOF DEFECT 002 CORRECTION AUTHORIZATION

**Project:** The Underground Press — Issue 001  
**Department:** Production  
**Disposition:** APPROVED FOR BOUNDED IMPLEMENTATION

HQ accepts the proposed historical UP-020 builder correction.

## Authorized scope

Create a new draft PR stacked on PR #47 at checkpoint `348763bf74611b8040db2d970152e2448fdab7cb`.

Modify `press_pages_art_up020.py` to:

- Reconstruct the December 13 historical artwork candidates using the original editorial copy.
- Isolate historical reconstruction from subsequent editorial changes.
- Verify generated HTML against the authoritative committed checksums before overwriting any existing candidate.
- Stop and report a checksum mismatch without overwriting the historical file.

Supporting regression tests and narrowly scoped documentation updates are authorized.

## Required validation

1. All four historical UP-020 pages reproduce their committed HTML byte-for-byte.
2. Historical reconstruction does not modify tracked HTML.
3. A deliberately introduced checksum mismatch is rejected before any overwrite.
4. December 14 production candidates retain all approved editorial changes.
5. Existing independent pixel comparison requirements remain unchanged.
6. Front Page v006 remains unchanged.
7. Repeated historical builds produce identical HTML checksums.
8. All available regression tests pass, with any environment-dependent failure explicitly documented.

## Preservation requirements

Preserve PR #46, PR #47, both Windows proof runs, the original UP-020 candidates and all accepted artwork.

Do not change editorial wording, advertisements, page geometry, typography, validation thresholds or historical checksum expectations.

## Return to HQ

Provide:

- New draft PR number and exact commit SHA.
- Changed-file inventory.
- Four-page checksum comparison.
- Checksum-rejection test evidence.
- Regression test results.
- Updated Windows rendering handoff.

No Windows security changes. No merges. No publication.

Once HQ verifies the new checkpoint, resume the complete Windows rendering and validation sequence.

COWABUNGA!
