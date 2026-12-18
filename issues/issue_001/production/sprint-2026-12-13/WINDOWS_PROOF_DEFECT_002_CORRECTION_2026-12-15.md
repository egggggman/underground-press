# Windows Proof Defect 002: historical UP-020 correction (2026-12-15)

Directives (verbatim): `directives/HQ_WINDOWS_PROOF_DEFECT_002_2026-12-15.md` (read-only diagnosis, Nick 03:08Z) and
`directives/HQ_WINDOWS_PROOF_DEFECT_002_CORRECTION_AUTHORIZATION_2026-12-15.md` (bounded implementation, Nick 22:36Z).
Starting checkpoint: PR #47 at `348763bf74611b8040db2d970152e2448fdab7cb` (unchanged). Branch:
`issue-001/up020-historical-pin-2026-12-15`, a new draft PR stacked on PR #47. Review artifacts only: no merge, no
publication, no visual, print or publication approval. The complete newspaper is not accepted.

Defect 001 is closed and not reopened: Front Page v006 passed HQ's focused Windows check at `348763b`
(`directives/HQ_WINDOWS_PROOF_DEFECT_001_RESOLUTION_2026-12-15.md`; recorded in `render_environment.json` as
`windows_focused_v006_2026-12-15`, HQ's figures, not re-measured here).

## A. Diagnosis (summary)

* Runner step 05 (`press_pages_art_up020.py --with-baseline`) rebuilds the four 2026-12-13 UP-020 art candidates and,
  before this correction, wrote them over the committed files.
* Commit `f4cb173` (HQ Decisions 13–23) made the HQ 2026-12-14 editorial layer the default in the shared module
  `templates/newspaper-pages/up018.py`: `CAL`, `COPY_EDITS`, `CAPTION_CREDITS`, `CLS_OVERRIDES`. The 2026-12-13 state
  stayed available as `CAL_UP019` / `COPY_EDITS_UP019` but no builder used it. Rebuilding the historical candidates
  therefore printed the approved 2026-12-14 wording on pages 3, 6 and 7 (exactly the differences HQ listed). Page 5 is
  untouched by those decisions. `--with-baseline` itself was not the cause: it renders the committed masters from disk.
* Reproduced on Linux at `348763b` with no Windows involvement. After the rewrite, `art_html` and the preflight
  checksum check fail, and `art_pixels` would fail (candidate with 2026-12-14 copy against a 2026-12-13 baseline).

## B. Implementation (`templates/newspaper-pages/press_pages_art_up020.py` only)

1. `historical_copy()`: for the duration of a build, sets `up018.CAL`, `COPY_EDITS`, `CAPTION_CREDITS` to their
   2026-12-13 values (`CAL_UP019`, `COPY_EDITS_UP019`, none) and the overridden classifieds back to `inventory.json`;
   restores the current layer afterwards, also on error.
2. `build_historical(page)`: `build(page)` inside `historical_copy()`. `main()` uses it. `build()` itself still reads the
   current layer, because the 2026-12-14 production candidates (`build_candidate_hq20261214.py`) are made from it.
3. Checksum guard in `main()`: all requested pages are built first; each HTML's SHA-256 is compared with the value in
   `render_environment.json` `outputs_sha256`. Any mismatch (or an existing file with no recorded value) prints
   `UP-020 HISTORICAL CHECKSUM MISMATCH - nothing was written:` with the page, both checksums, and exits 2 before any
   file is written or rendered. A file whose bytes already match is not rewritten; writes are byte-exact (no newline
   translation).

Not changed: editorial wording, advertisements, page geometry, typography, art, `ART_BINDINGS.json`, validation
thresholds, `outputs_sha256` (historical checksum expectations), `tools/sprint_2026_12_13_checks.py` (all pixel and HTML
checks), Front Page v006, PR #46, PR #47, both Windows runs' evidence.

Supporting changes: six regression tests in `tests/test_sprint_2026_12_13.py`; documentation (`RENDER_HANDOFF.md`
sections 0 and 4, `windows-render/RENDER_WINDOWS.md`, one comment in `windows-render/render_issue001.ps1`, two records in
`render_environment.json`); the three HQ directives above, verbatim.

## C. Validation (Linux, Python 3.13.18, through `tools/lf_run.py`)

### Four-page checksum comparison (SHA-256 of the HTML)

| Page | Committed = recorded in `render_environment.json` | Rebuild at `348763b` (before) | Rebuild after correction (run 1 = run 2) |
|---|---|---|---|
| 03 | `6a00c76ebba9495af175d6e80fb10a5760166d9a84ba9488c6d10f0a3112b05d` | `810c5d51edb349b21189a424b74ca28c015140cca1bf979f175875fe0e786143` (drift) | `6a00c76e…3112b05d` identical |
| 05 | `0c66beb4f68c03330d139f2d9d3cb30c22c775dc9b7ef50a7d74b884cbe9ff6b` | `0c66beb4…cbe9ff6b` (no drift) | `0c66beb4…cbe9ff6b` identical |
| 06 | `92b477607f99d1eb7eacb4a84f83664f5602e04202cc508660a9a1699cfe1ba8` | `c9cbaffb505b68641b200d8ff7f95b7e66093387c54d819bfe9788e24291d7a8` (drift) | `92b47760…cfe1ba8` identical |
| 07 | `61d2340d9c968016638cf7ad449eade7a1cc607c80fb776f119a55bcfa20a068` | `a739f6fb072d1cdf2d027052dcb880e594dc5dc163dcb05ce6890392bb17365b` (drift) | `61d2340d…cfa20a068` identical |

### HQ's required validation

| # | Requirement | Evidence | Result |
|---|---|---|---|
| 1 | Four historical pages reproduce committed HTML byte for byte | table above; `test_up020_historical_pages_reproduce_committed_bytes_and_recorded_checksums` | PASS |
| 2 | Historical reconstruction does not modify tracked HTML | `press_pages_art_up020.py --html-only`: 4 × "(checksum verified)", file bytes and mtimes unchanged, `git status` clean; `test_up020_main_leaves_tracked_html_untouched_and_is_repeatable` (runs the CLI twice) | PASS |
| 3 | Deliberate checksum mismatch rejected before any overwrite | CLI run below; `test_up020_checksum_mismatch_is_rejected_before_any_overwrite`; `test_up020_guard_catches_the_original_defect` (Defect 002 reintroduced: pages 3, 6, 7 reported, nothing written) | PASS |
| 4 | 2026-12-14 candidates keep all approved editorial changes | `build_candidate_hq20261214.py --html-only` leaves every candidate byte-identical; `candidate_hq20261214` and `candidate_art20261214` checks PASS; `test_dec14_candidates_keep_the_approved_wording` | PASS |
| 5 | Independent pixel comparison requirements unchanged | `tools/sprint_2026_12_13_checks.py` not modified (`art_pixels`, `v004_pixels`, `art20261214_pixels` unchanged; 6 pt slot margin unchanged); pixel checks need renders, so SKIPPED here | unchanged; run on Windows |
| 6 | Front Page v006 unchanged | HTML SHA-256 `66d3d7fe9bf20cf915a82e2dc80ed2048c6b9a8b673901aa2aa3eb5ced796d3f`; `validate_page1_candidate.py --v006` PASS | PASS |
| 7 | Repeated historical builds identical | two in-process builds per page and two CLI runs give the same checksums | PASS |
| 8 | All available regression tests pass | pytest 97 tests: 96 pass, 1 fails (`test_rpr003_portability`, needs Chromium, environment-dependent as before) | PASS except documented Chromium test |

### Checksum-rejection evidence (CLI, scratch worktree, discarded afterwards)

Page 6's recorded checksum in `render_environment.json` was replaced with 64 zeros, then the Windows step 05 command ran:

```
$ python tools/lf_run.py templates/newspaper-pages/press_pages_art_up020.py --with-baseline
UP-020 HISTORICAL CHECKSUM MISMATCH - nothing was written:
   page 6 issue_001_page_6_business_neighborhood_life_art_candidate_up020.html: generated 92b477607f99d1eb7eacb4a84f83664f5602e04202cc508660a9a1699cfe1ba8 != recorded 0000000000000000000000000000000000000000000000000000000000000000
exit=2
```

All four HTML files kept their bytes and modification times; nothing was rendered (`_generated/` not created).

### Other checks at this commit

Sprint checks: bindings, art_html, v004_html, protected, candidate_hq20261214, candidate_art20261214 PASS; v004_pixels,
art_pixels, art20261214_pixels SKIPPED (not rendered). `validate_repo.py` passed. `validate_pages_5_10_content.py`
(masters, `--candidate`, `--candidate-art`) passed. `validate_page1_candidate.py` (default, `--v001`, `--v003`, `--v005`,
`--v006`) valid. `validate_up019`, `validate_editorial_inventory`, `validate_page_4_selection`, `validate_puzzle_dojo`
passed; puzzle functional 67/67; puzzle original 39/39. `render_preflight.py`: 16 HTML checksums match, LF OK, font
subsets 7 match; FAIL only for Chromium and tesseract (not on this computer).

## D. Windows rendering handoff

Fresh clone of branch `issue-001/up020-historical-pin-2026-12-15` at this commit (for example `C:\up-d002`), then the
complete sequence of `windows-render/RENDER_WINDOWS.md` (reuse the installed dependencies). Step 05 must print
"(checksum verified)" for pages 3, 5, 6, 7 and leave their HTML out of `git diff`; a `UP-020 HISTORICAL CHECKSUM
MISMATCH` stops the run with nothing written: send its logs, do not edit files to match. Keep the failed run at
`0f12444` and the focused v006 run at `348763b` untouched.
