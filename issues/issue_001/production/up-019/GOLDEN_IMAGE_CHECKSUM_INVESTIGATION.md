# Golden Image checksum discrepancy: investigation (UP-019 sec.11)

**Finding: the two hashes identify two different files, not two versions or encodings of the Golden Image. The Golden Image is intact and was never modified. The contract key is mislabelled.**

| Hash | File it identifies | Evidence |
|---|---|---|
| `d424a2885e763f6b…95f39d9` | `design-system/references/the-underground-press-golden-image.png` (1024 x 1536 RGB, 3,631,711 bytes) | Single commit `85c3246` "Establish visual Golden Image" (egggggman, 2026-08-07); `git show 85c3246:<path> \| sha256sum` and the working file both give this hash; no later commit touched the file. |
| `07d4e8332880a23b…bc43691` | `issues/issue_001/production/page-one/issue_001_page_one_polished_press_v3.png` (1009 x 1559 RGB, 3,322,969 bytes) | `git show 3527af7:<path> \| sha256sum` gives exactly this hash. Added in `3527af7` "Add polished Page One press proof" (egggggman, 2026-08-08) on the `feature/repeatable-newspaper-production` lineage; locked in `bbd66e5` "Lock Issue 001 Page One benchmark". |

## Provenance of each hash
- `d424a288…` is recorded in `design-system/references/visual_benchmarks.json` as `golden_image` ("Publication-wide visual canon") by commit `6424114` "docs: lock visual benchmark identities" (2026-08-10, branch `agent/repository-cleanup`).
- `07d4e833…` is recorded in the same JSON as `issue_001_page_one` ("Exact approved execution benchmark for Issue #1 Page One"). It first entered this branch's tree on 2026-11-05 in `08165ce` (page_contract.json `benchmark_sha256`, also the default in `tools/assemble_issue_proof.py`, introduced in `2b93977`), copied from the Page One execution benchmark, not from the Golden Image.
- The Page One execution benchmark file, `visual_benchmarks.json` (commit `6424114`) and `62715f8` (cleanup, which re-adds the v3 file) live on other branches and are **not ancestors** of this PR branch (checked with `git merge-base --is-ancestor`). So this branch carries the hash but neither the file nor the registry that explains it.

## Consequences
- `page_contract.json` key `benchmark_sha256` is correct for the *Page One execution benchmark* but reads as if it were the Golden Image hash; `tools/assemble_issue_proof.py --page1` (legacy) validates against it and so rejects the Golden Image.
- The Golden Image checksum is now independently pinned by `tools/validate_page1_candidate.py` (`d424a288…`) and every UP-018/UP-019 candidate validation.

## Proposed resolution for HQ (nothing applied; contract and Golden Image untouched)
1. Approve adding, on this branch, a `visual_benchmarks.json` equal to the one in `6424114` (two entries, roles stated), copied unchanged.
2. Approve renaming the contract key to `page_one_execution_benchmark_sha256` and adding `golden_image_sha256: d424a288…`, with `assemble_issue_proof.py` reading the right one for its purpose. Until then the existing key stays.
3. Decide whether the 1009 x 1559 v3 file should be carried onto this branch (it is the exact Page One execution benchmark; it is NOT the Golden Image and must not be used as a substitute).

Reproduce: `git show 85c3246:design-system/references/the-underground-press-golden-image.png | sha256sum`; `git show 3527af7:issues/issue_001/production/page-one/issue_001_page_one_polished_press_v3.png | sha256sum`; `git show 6424114:design-system/references/visual_benchmarks.json`.
