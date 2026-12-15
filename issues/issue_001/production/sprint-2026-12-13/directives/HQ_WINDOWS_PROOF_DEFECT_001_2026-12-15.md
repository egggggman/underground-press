# HQ — WINDOWS PROOF DEFECT 001 (relayed by Nick, 2026-12-15T02:18Z)

Recorded verbatim from Nick's message. Production's read-only diagnosis: `../FRONT_PAGE_V006_CORRECTION_2026-12-15.md`
section A.

---

# HQ — WINDOWS PROOF DEFECT 001

Windows production execution at exact PR #46 SHA:

`0f12444c9de11d8e2bb78c91928f15192e61df25`

Environment:
- Windows 11 Pro, 64-bit
- Python 3.13.15
- Playwright 1.66.0
- Chromium 160.0.8195.19
- Tesseract 5.5.3.20260724
- SciPy 1.18.1

Full preflight passed.

Steps 00 through 05 passed. Front Page v004 and Pages 03, 05, 06 and 07 rendered with zero overflowing zones.

Step 05a, Front Page v005, failed:

```
fitted zones 13 overflowing 1
OVER AROUND THE BLOCK 8 1.02
```

The runner correctly stopped with exit code 1.

Fresh Windows v003 versus committed v003 environment drift: 696,612 changed pixels.

Perform a focused read-only diagnosis of the AROUND THE BLOCK overflow.

Compare v004 and v005 content, typography, allocated dimensions and fitting rules. Identify whether the failure results from editorial copy changes, platform-specific font metrics or another measurable cause.

Recommend the smallest production correction that preserves approved editorial wording, artwork, advertisements and page identity.

Do not implement a correction, loosen validation thresholds or redesign the page without HQ authorization.

Preserve the failed Windows evidence and exact source checkpoint.

Return the diagnosis and one proposed corrective action.

All PRs remain draft. No merges or publication.

COWABUNGA!
