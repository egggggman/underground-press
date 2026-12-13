# Golden Image checksum-label reconciliation (2026-12-13)

HQ "Completion Sprint Continuation", item 4; closure register item 4. **Re-verification and reconciliation plan only:
no image, checksum, contract key or tool was changed.**

## Re-verified today

| Asset | Role | SHA-256 | Where checked | Result |
|---|---|---|---|---|
| `design-system/references/the-underground-press-golden-image.png` (1024 x 1536) | GOLDEN IMAGE: publication-wide visual canon | `d424a2885e763f6bd42e84603004b039931b9576df667eeb720bd996b95f39d9` | sprint branch `48cfed1`; `agent/repository-cleanup` `3e2bebd`; `feature/repeatable-newspaper-production` `ddd069d` | identical on all three; only commit touching it is `85c3246` |
| `issues/issue_001/production/page-one/issue_001_page_one_polished_press_v3.png` (1009 x 1559) | PAGE ONE EXECUTION BENCHMARK; never a substitute for the Golden Image | `07d4e8332880a23b947d49ea4ea813ae558f4ada220529d63e5d37cd5bc43691` | `agent/repository-cleanup` `3e2bebd`; `feature/repeatable-newspaper-production` `ddd069d` | identical on both; the file is not on the Issue 001 PR stack |

`design-system/references/visual_benchmarks.json` on `agent/repository-cleanup` still states both roles exactly as
`closure/VISUAL_ASSET_LABELS.json` records them.

## Every place either checksum appears on the sprint branch (`48cfed1`)

| Location | Hash | Label correct? |
|---|---|---|
| `design-system/issue-production-v1/page_contract.json` key `benchmark_sha256` | `07d4e833…` | **No**: holds the execution benchmark but reads as the Golden Image |
| `tools/assemble_issue_proof.py` (reads that key; falls back to the same hash) | `07d4e833…` | **No**: inherits the mislabel; legacy `--page1` path rejects the Golden Image |
| `tools/validate_page1_candidate.py` `GOLD_SHA` | `d424a288…` | yes |
| `tools/sprint_2026_12_13_checks.py` `GOLD_SHA` | `d424a288…` | yes |
| `issues/issue_001/figma-handoff/MANIFEST.csv` (two rows, `APPROVED_MASTER`) | `d424a288…` | yes (both rows are byte copies of the Golden Image) |
| `issues/issue_001/figma-archive/recovered/images.csv` | `d424a288…` | yes |
| production records (UP-018 register, UP-019 investigation, v004 notes) | both | yes, each names its role |

No production HTML embeds either hash. Result: exactly one mislabelled key (and the one tool that reads it). Every
other occurrence is labelled correctly.

## Reconciliation for HQ to choose (Decision 13, unchanged from UP-019; nothing applied)

1. Copy `visual_benchmarks.json` unchanged from `6424114` onto the Issue 001 stack, so the stack carries the registry
   that explains both hashes.
2. Rename `page_contract.json` `benchmark_sha256` to `page_one_execution_benchmark_sha256`, add
   `golden_image_sha256: d424a288…`, and make `assemble_issue_proof.py` read the key for its purpose. A test would pin
   both values.
3. Decide whether the v3 execution-benchmark PNG should be carried onto the stack (only as a benchmark).

Until HQ decides, the key stays as it is and `tools/validate_page1_candidate.py` remains the authoritative Golden Image
check.
