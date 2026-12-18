<!-- Verbatim HQ directive as pasted by Nick in the project chat, 2026-12-15T03:08:56Z (message cmsg_01VM9cdqC1f5SVR4SnntcZNU2GXBVWDTLXwteTnAmmpy9t). -->
# HQ — WINDOWS PROOF DEFECT 002

**Subject:** Historical UP-020 HTML regeneration drift  
**Disposition:** READ-ONLY DIAGNOSIS AUTHORIZED

The original Windows run at PR #46 commit `0f12444c9de11d8e2bb78c91928f15192e61df25` modified three tracked historical UP-020 HTML files during rendering.

HQ has inspected the exact differences.

Page 03:
- Separate witness accounts give conflicting counts.
- No faces or loss confirmed.
- Witnesses described similar dark clothing.

Page 06:
- D. K. replaced with A reader.

Page 07:
- Staffed press drop terminology.
- Mending Circle changed to Wednesday.
- Soup Exchange changed to Sunday.
- Community Noticeboard Refresh changed to Monday.

These correspond to approved editorial decisions. They are not font-fitting differences.

Investigate whether `press_pages_art_up020.py --with-baseline` consumes newer editorial source material when reconstructing historical UP-020 candidates.

Determine:

1. Why the three historical HTML files change.
2. Whether the current PR #47 pipeline reproduces the problem.
3. Whether any independent pixel comparisons are compromised.
4. Whether historical baselines and current production candidates are sufficiently isolated.
5. The smallest correction necessary to preserve reproducible rendering and historical integrity.

Do not implement changes yet.

Front Page v006 has independently passed focused Windows validation:

- 13 zones.
- Zero overflowing.
- AROUND THE BLOCK at 8.28pt.
- Other zones identical to v005.
- Front Page validator PASS.

Do not reopen Defect 001.

Preserve all original Windows evidence. PR #46 and PR #47 remain draft.

Return one evidence-backed recommendation. No redesign, relaxed validation, security changes, merges or publication.

COWABUNGA!
