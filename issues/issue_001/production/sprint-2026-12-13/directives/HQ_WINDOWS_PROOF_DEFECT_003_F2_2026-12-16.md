<!-- Verbatim HQ directive as pasted by Nick in the project chat, 2026-12-16 17:46Z. HQ reused the number 003. -->
# HQ — WINDOWS PROOF DEFECT 003

**Project:** The Underground Press — Issue 001  
**Disposition:** READ-ONLY DIAGNOSIS AUTHORIZED

Windows rendering at the requested checkpoint `dedfb71e6954be06c86d35e74d0c954078761c52` progressed through Step 10 successfully.

## Successful results

- Preflight PASS.
- All four historical UP-020 HTML checksums verified.
- Front Page v006: 13 zones, zero overflowing, AROUND THE BLOCK 8.28pt.
- Historical puzzle previews unchanged.
- Current production candidate rendered.
- All eight displayed sprint validation categories PASS.
- All three independent pixel comparison categories PASS.
- Editorial content validators PASS.
- Repository validation PASS.

Defect 002 correction demonstrated successfully.

## Remaining failure

Step 11 — validate_puzzle_styled.py

F2 panel-header tags read back by OCR failed.

37/38 checks passed.

Failed tag displayed in the Windows console:

`16 WORDS Â· 1 SECRET`

Tesseract version: 5.5.3.20260724.

Investigate:

- Source Unicode text.
- Tesseract output encoding.
- Python subprocess decoding.
- OCR normalization.
- PowerShell log decoding.
- Actual rendered panel legibility.
- Exact OCR similarity scores and crop results.

Distinguish a genuine visual defect from an encoding or validation defect.

Do not change puzzle content, regenerate artwork, lower the OCR threshold or skip F2.

Return the smallest evidence-backed corrective recommendation.

Preserve the original failed validation and successful pixel comparison evidence.

The complete regression suite and final proof assembly have not executed.

No merges or publication.

COWABUNGA!
