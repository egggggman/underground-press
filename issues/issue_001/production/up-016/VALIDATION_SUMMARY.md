# UP-016 validation summary

Run on the working tree built on top of `3a48cfb` (UP-015B). Logs in `validation/`.

| Suite | Result |
|---|---|
| `tests/` (pytest: press treatment incl. B2, dilation regression, clue corrections, puzzle original/functional, board, tooling) | 31 passed |
| `tools/validate_puzzle_original.py` | 39/39 |
| `tools/validate_puzzle_functional.py` | 67/67 |
| `tools/validate_puzzle_styled.py` (OCR-verified solving ink, header tags, legibility gates) | 38/38 |
| `tools/validate_puzzle_dojo.py` | passed: 19 zones, 19 linked assets, 5 immutable puzzle sources |
| `tools/validate_pages_5_10_content.py` | passed: 68 inventory uses across 5 pages (updated to honour the versioned BSP-002 revision) |
| `tools/validate_page_4_selection.py` | passed |
| `tools/validate_editorial_inventory.py` | passed, no errors |
| `tools/validate_repo.py` | passed (it had failed on a machine-specific absolute path in `art-desk/scan.json` introduced at UP-012A; paths are now repo-relative and `art_register_scan.py` writes relative paths) |
| `tools/verify_ads_integration.py` (new) | all 12 `img` ad placements on Pages 5, 6, 7, 10 are byte-identical to approved masters; the three Page 9 slot rasters (crust-bucket, tonys-donuts, deez-bait-coupon) are byte-identical to approved masters; see `ads_verification.md` |
| Puzzle Dojo protection | Pages 8-9 files are byte-identical to the UP-015 baseline (hash comparison in `CHANGE_REPORT.md`); validators above confirm solving ink and geometry |

Not run / not applicable: physical print proof, human playtests (pending), Figma-refinement acceptance checks (handoff not received).
