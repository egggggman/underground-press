# UP-015 Figma handoff: The Underground Press, Issue 001

Source-material transfer only. **Nothing here redesigns the newspaper, replaces artwork, changes a puzzle, approves a print or authorises publication.** Source commit `edc079f6a3288116a85e951ca4bc7041d9abcd7d` (branch puzzle-dojo/up-011-styled-spread, PR #38 draft).

## Status vocabulary (column `status` in MANIFEST.csv)
- **APPROVED_MASTER**: locked or approved masters. Golden Image (Page One) and the approved advertisement masters. Never edit, regenerate, recolor or silently replace.
- **CURRENT_PROTOTYPE**: Issue 001 pages 2-10, styled Puzzle Dojo pages, proofs, functional puzzle packs. Prototypes, none approved for print or publication.
- **PROVISIONAL_CANDIDATE**: B2 press treatment and its comparison material. Preferred but not visually accepted (D-013).
- **DRAFT_COMMISSION**: the six Art Desk commission packets. Briefs only.
- **REFERENCE_RECORD**: governance, specifications, source code, records.
- **MISSING**: see MISSING_DEPENDENCIES.md (also lists unavailable items).

## Directories
01_Golden_Image: locked Page One, dimensions, provenance.
02_Existing_Issue_001: UP-012A 10-page proof PDF, ten page PNGs, contact sheet, HTML masters, page assignments, hierarchy, dimensions and margins.
03_Press_Calibration: Golden vs A/B/B2/C comparisons (full page, paper, typography, illustration), measurements, treatment specifications. **B2 is provisional.**
04_Editable_Page2: HTML master, vector PDF, PDF-derived SVG, inline SVG assets, fog illustration, fonts + typography spec, copy, exact element placement (JSON/CSV), CSS.
05_Art_Desk: register, six commission packets, existing art crops, placement specs, UP-014 integration requirements.
06_Advertisements: approved masters, records, placement specs, classified and coupon designs, approval/provenance records.
07_Puzzle_Dojo: styled Pages 8-9, functional originals, protected solving-region specification, explicit no-functional-change rules, validators.
08_Governance: UP-014 return report, DECISIONS (D-013), editorial real-world policy, canon/charter/style, integration requirements, tokens.

Integrity: `MANIFEST.csv`/`MANIFEST.json` (path, status, bytes, SHA-256, source path, last-touch commit, generator) and `SHA256SUMS.txt` (verify with `sha256sum -c SHA256SUMS.txt`). Source commit references: `SOURCE_COMMITS.md`.

## Standing HQ rules that apply to Figma work
Page One is the locked Golden Image. Never silently replace approved art. Never mark pages print-ready or approve final print. Never invent content. Puzzle mechanics frozen. Real-world business references follow docs/EDITORIAL_REAL_WORLD_POLICY.md (Quality Shop BSP-002: generic sandwich counter only; Shamos-family claim withheld).
