# Front Page v006 correction (Windows Proof Defect 001), 2026-12-15

Directives, recorded verbatim: `directives/HQ_WINDOWS_PROOF_DEFECT_001_2026-12-15.md` (Nick 2026-12-15T02:18Z) and
`directives/HQ_FRONT_PAGE_V006_CORRECTION_AUTHORIZATION_2026-12-15.md` (Nick 2026-12-15T02:23Z).
Starting checkpoint: PR #46 at `0f12444c9de11d8e2bb78c91928f15192e61df25`, left unchanged. HQ keeps the failed Windows
run's evidence. This is a separate versioned change on branch `issue-001/front-page-v006-2026-12-15`, stacked on PR #46.
Review candidate only: no visual, press-treatment, print or publication approval, and no merge.

## A. Diagnosis (read-only, before authorization)

**Cause: an editorial copy change (Decision 21). Platform font metrics are not the cause.**

1. **The only change in this zone between v004 and v005 is the word "staffed".** In the committed v004 and v005 HTML,
   the AROUND THE BLOCK box differs by one 8-character insertion: "missing from the **staffed** press drop" (Decision 21).
   The box (358, 780, 200 by 158pt), the fitting range (10.5pt down to the 8pt floor) and the whole stylesheet are
   byte-identical.
2. **The box had almost no headroom before.** The committed v002 and v003 fit reports place AROUND THE BLOCK at 8.09pt
   with fill 1.00. v004 did not change this box, and HQ's Windows run passed v004 with zero overflowing zones.
3. **"staffed" adds one line at the floor.** A line-break estimate with the committed fonts (fontTools advance widths and
   kerning at the 178pt measure) moves the RETURNED item from 5 to 6 lines at 8pt: 11 lines in the box instead of 10.
   - One line at 8pt and line-height 1.3 is 10.4pt.
   - The text area is about 121.8pt tall: 154pt inside the border, minus about 21.2pt of heading and 11pt of padding.
   - 11 lines plus two 4.4pt paragraph gaps come to about 123.2pt. HQ's fill of 1.02 means about 2 to 3pt over.
4. **Platform metrics are unlikely to be the cause.**
   - The page embeds its own font files, so both systems use the same glyph widths.
   - The line height is fixed at 1.3. Bangers sets USE_TYPO_METRICS, and PT Serif's hhea and win metrics are equal.
   - v004 passed on Windows with the same box, CSS and fonts.
5. **Windows v003 drift (context).** HQ's 696,612 changed pixels are 10.1% of the 2112 by 3264 image. That fits a
   difference in how text and grain are smoothed between the two systems, not a layout change.

The line counts are an estimate from the font files, because Chromium can't be downloaded in this cloud environment.
Options weighed:
- **Shorten the copy:** changes approved wording.
- **Enlarge the box:** changes page identity.
- **Lower the 8pt floor:** loosens a limit.
- **Tighten the line height:** changes every line.
- **Remove the empty gap after the last paragraph:** recommended.

## B. Implementation (as HQ authorized)

**Front Page v006** (`templates/newspaper-pages/press_page1_v006.py`) imports v005 and adds exactly one rule:

```css
.box[data-name='AROUND THE BLOCK'] .bd .it:last-child{margin-bottom:0}
```

- **HTML.** `page-1-portland/v006/issue_001_page_1_portland_candidate_v006.html` (sha256 `66d3d7fe9bf20cf915a82e2dc80ed2048c6b9a8b673901aa2aa3eb5ced796d3f`)
  is the v005 HTML with that rule inserted before `</style>` and `v005` changed to `v006` in `<title>`. Nothing else differs.
- **What stays v005's.** Every word, the 8pt minimum, the geometry, the fitting range, the AD-P01-01 art, the ads and the banner.
- **Freed space.** The rule frees 0.55em (4.4pt at 8pt) of empty space below the last line. The expected fit is about 8.2pt with 11 lines.
- **Shared module.** The builder does not leave the shared v002 module re-pointed, so v005 still rebuilds byte-identically in the same process.
- **Preserved.** v001 to v005 (v005 HTML sha `4dcd40fd…` unchanged), the Golden Image (`d424a288…`) and every art and ad file.

References updated to recognize v006:
- **Windows runner.** Step 05a renders v006 instead of v005. New step 05a1 runs the focused check
  `tools/check_page1_v006_fit.py`: 13 fitted zones, 0 overflowing, AROUND THE BLOCK at or above 8pt, and optionally
  `-V005Fit` to confirm no neighbouring zone changed. Step 09a validates `--v006`. The output list includes v006.
- **Ten-page proofs.** Both proofs place v006 (`tools/build_sprint_proof.py`, Page 1 row).
- **Validators and checks.** `tools/validate_page1_candidate.py --v006` checks v005's wording, the rule exactly once,
  and v006 equal to v005 plus the rule. The sprint check `candidate_hq20261214` adds `page_1_v006_rebuilds_identically`
  and `page_1_v006_is_v005_plus_scoped_rule_only`, and checks HQ wording on v006.
- **Checksum record.** `render_environment.json` adds the v006 HTML checksum and a run record.
- **Docs.** `candidate-2026-12-14/README.md`, `RENDER_HANDOFF.md` section 0 and `windows-render/RENDER_WINDOWS.md`.
- **Tests.** Two new tests in `tests/test_sprint_2026_12_13.py`.

## C. Validation run here (non-browser)

| Check | Result |
|---|---|
| `sprint_2026_12_13_checks.py` | bindings, art_html, v004_html, protected, candidate_hq20261214, candidate_art20261214 PASS; pixel checks SKIPPED (not rendered) |
| `validate_page1_candidate.py` | v001, v002, v003, v005, v006 valid; v006 refused when a word or an extra rule is changed (tested by hand) |
| `validate_pages_5_10_content.py` | masters, `--candidate`, `--candidate-art` pass |
| `validate_repo.py`, `validate_up019`, `validate_editorial_inventory`, `validate_page_4_selection`, `validate_puzzle_dojo` | pass |
| `validate_puzzle_functional`, `validate_puzzle_original` | 67/67, 39/39 |
| `art_replacement_intake.py` | 8 art pieces ART APPROVED (unchanged) |
| `pytest` | 90 passed, 1 failed (`test_rpr003_portability`: no Chromium executable) |
| `render_preflight.py` | recorded HTML checksums match; LF; fonts; fails only on Chromium and tesseract (not installed here) |

Not run here: renders, `check_page1_v006_fit.py` on a real render, pixel checks, `validate_puzzle_styled`, ten-page
proofs. They need Chromium and run on the Windows workstation.

## D. Windows rendering handoff (corrected)

Use a fresh, separate clone of branch `issue-001/front-page-v006-2026-12-15` at the commit that adds this file, and
keep the failed run's clone and `run-<time>` folder untouched. Reuse the installed versions (Python 3.13.15,
Playwright 1.66.0 with its Chromium 160.0.8195.19, Tesseract 5.5.3, SciPy 1.18.1); there is no need to reinstall.
Follow `windows-render/RENDER_WINDOWS.md`; pass the failed run's v005 fit report with `-V005Fit` so step 05a1 also
checks neighbouring zones. The runner stops at the first failure, so the full sequence continues only after the focused
v006 check passes. Pass conditions are HQ's Windows acceptance criteria plus `RENDER_HANDOFF.md` section 5.
