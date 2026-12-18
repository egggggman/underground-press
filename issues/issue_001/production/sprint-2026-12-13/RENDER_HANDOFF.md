# Portable rendering handoff: Issue 001 proofs (2026-12-13)

HQ "Completion Sprint Continuation" asks for a handoff that lets rendering resume in another authorized environment
without repeating finished production work. Everything except the browser render is done; this file says exactly what
is left and how to check it. **Rendering produces review proofs only. It is not visual, print or publication approval,
and nothing here authorizes a merge.** Keep every PR draft.

**Windows workstation:** use `windows-render/RENDER_WINDOWS.md` and `windows-render/render_issue001.ps1` (HQ, 2026-12-14);
they run these same steps with the line-ending and console fixes Windows needs.

Why it stopped here: this cloud computer refuses Playwright's browser download (`render_environment.json`,
`RENDER_ENVIRONMENT.md`); HQ accepted that as an environmental blocker. Do not work around it here.

## 0. Render target: draft PR #48 (HQ Windows Proof Continuation, 2026-12-15)

HQ made draft PR #48 (branch `issue-001/up020-historical-pin-2026-12-15`) the controlling production checkpoint and
superseded the instruction to render PR #46 at `0f12444` (`directives/HQ_WINDOWS_PROOF_CONTINUATION_2026-12-15.md`).
Render the exact checkpoint commit HQ names, in a new, separate clone, as `windows-render/RENDER_WINDOWS.md` sections 3
and 4 say; the runner's `-ExpectCommit` stops at any other commit. Every older "branch to check out" in this file
(sections 0a, 0b, 0c and 1) is history and is not to be rendered. HQ confirmed "COLLECTOR'S DESK" as the Page 10
feature-box title (`directives/HQ_ISSUE_001_WINDOWS_PROOF_AUTHORIZATION_2026-12-15.md`); the candidate already prints
it. A new step 14 (`tools/check_windows_run_integrity.py`, reads only) shows that the final ten-page proof's Page 1 is
Front Page v006 and that no committed HTML changed, including the four 2026-12-13 UP-020 candidates.

## 0i. Windows production validation accepted; proof review next (HQ, 2026-12-18)

HQ accepted the Windows production validation as GREEN at `8cd0d7d` (`C:\up-pr48c`; original run
`run-20261216-195941`, continuation `run-20261217-195120-resume`: continuity, sprint checks 8/8, repository
validation, Puzzle Dojo 38/38, pytest 174 passed, three proofs, integrity PASSED). **No further rendering unless a
material defect requires it.** What is left is proof review, not rendering:

1. Transfer the workstation evidence with the read-only collector (`Issue001_windows_evidence_tool_8cd0d7d.zip`,
   SHA-256 `7c116632…8194`, shared sprint folder). Keep `C:\up-pr48c` and both run folders as they are.
2. Verify the transferred proofs, manifests, checksums, contact sheets and playtest PDFs, then bind the art candidate
   proof to its checksums for HQ visual acceptance (`PRODUCTION_VALIDATION_ACCEPTANCE_2026-12-18.md`).
3. Three tracked files differ from HEAD on the workstation; the traced causes (pytest writes the Seagullotine panel
   SVG in text mode; step 06 rewrites the Page 10 fit report and preview) are in the same file. Nothing was changed
   in response; any restore or code change is HQ's decision.
4. Actual-size prototype and human playtest: `PROTOTYPE_AND_PLAYTEST_INSTRUCTIONS_2026-12-18.md`. The review proof
   PDFs are 11 x 17.625 in (label bar), so they are not the print file.

Visual acceptance, physical print approval and publication remain separate gates. Keep every PR draft.

## 0h. Windows Proof Defect 006: reportlab missing at step 12 (HQ, 2026-12-17)

The full Windows render of `6a8e9fa` (`C:\up-pr48c`, run `run-20261216-195941`) passed steps 00-11 and stopped at
step 12: `tests/test_tooling.py` loads `scripts/build_component_library.py`, which imports reportlab, and the Windows
install line had no reportlab (149 passed, 1 failed). The Windows packages are now one file,
`windows-render/requirements-windows.txt` (the earlier six pins plus reportlab 5.0.1 and charset-normalizer 3.5.1,
the versions of the development environment). `tools/render_preflight.py` fails when any of them is missing, at another
version or not importable. A scan of every tracked Python file finds no other third-party import that a runner step or
a test reaches (`tests/test_windows_dependency_spec.py`). The failed run can be continued at step 12 without repeating
the rendering steps: `render_issue001.ps1 -ResumeRun` (RENDER_WINDOWS.md section 4a, `tools/check_resume_continuity.py`,
`tests/test_windows_resume.py`). The resume runs at the Defect 006 commit, which changes no input of the rendering steps
(checked by step R0 against the commit the run rendered); it re-runs the checks 08-11 on the existing outputs, step 08's
`validation.json` must come out byte-identical, and steps 12, 13, 13a, 13b and 14 all run. No check, threshold, test,
page, artwork or puzzle changed.

## 0g. F2 correction accepted; render in `C:\up-pr48c` (HQ, 2026-12-16)

The run at `dedfb71` (`C:\up-pr48b`, kept as evidence with both F2 probes) passed steps 00 to 10 and stopped at step 11
on the F2 header-tag OCR check (37/38). HQ accepted the label-interior correction after the focused Windows probe went
5/5 (`directives/HQ_F2_CORRECTION_ACCEPTANCE_2026-12-16.md`). The RED and GREEN Windows evidence is in
`issues/issue_001/windows-evidence/`, outside the production tree: at `4866783` the RED probe text sat under
`production/` and its OCR edit lists (nested Python lists, which open with two square brackets) would have failed step 10's placeholder rule. The files
and `tools/validate_repo.py` are unchanged; only the folder moved (`tests/test_windows_evidence_gate.py`). Render the
controlling checkpoint HQ names in a new clone, `C:\up-pr48c`, as `windows-render/RENDER_WINDOWS.md` section 3 says.

## 0f. Fail-closed Windows gate (HQ methodology acceptance, 2026-12-16)

HQ accepted the Defect 003 and 004 approach and asked that a missing comparison input can never give an accepted run
(`directives/HQ_DEFECTS_003_004_METHODOLOGY_ACCEPTANCE_2026-12-16.md`). At `7917bde` it could, because a missing
Page 9 or Page 10 input was skipped. Step 08 now passes `--require-art20261214`, so any missing input fails, and step 14
checks that `validation.json` holds a complete passing result (Page 9 untreated comparison, both treated Page 9
reconstructions, Page 10 comparison). Details: `WINDOWS_PROOF_DEFECTS_003_004_2026-12-15.md` section F.

## 0e. Windows Proof Defects 003 and 004 (2026-12-15)

The PR #48 run at `63baf65` (`run-20261215-203013`, `C:\up-pr48`, kept as evidence) stopped at step 08 on two defects
(`WINDOWS_PROOF_DEFECTS_003_004_2026-12-15.md`). Defect 003: step 07's `compose_press.py` writes its preview JPEG next
to the masters, over the two committed historical previews; step 07 now runs `tools/compose_press_fresh.py`, which runs
it unchanged with previews sent to `_generated/` and stops if a committed preview changed. Defect 004: the press
treatment is whole-page (paper grading, vignette fit and noise seeded from the whole page), so the treated Page 9
baseline and candidate differ everywhere although only the panel changed; `art20261214_pixels` now compares the two
untreated full-page layers (`p9.bg.png`) with the same panel, 6 pt margin and zero-outside rule, and also requires each
treated Page 9 to be reproduced exactly from its own layer with the master's press parameters. Render the new checkpoint
in a new clone, `C:\up-pr48b`.

## 0d. Defect 002 historical UP-020 correction (2026-12-15)

The Windows run at `0f12444` also rewrote three tracked 2026-12-13 UP-020 candidates (pages 03, 06, 07) in step 05:
the shared builders now apply the HQ 2026-12-14 editorial layer by default, so rebuilding the historical candidates
picked up approved Decisions wording (`WINDOWS_PROOF_DEFECT_002_CORRECTION_2026-12-15.md`). HQ authorized the correction:
`press_pages_art_up020.py` now builds those candidates with the 2026-12-13 copy and checks each HTML against
`render_environment.json` before writing; a mismatch stops step 05 with nothing written. It is a separate versioned
change on branch `issue-001/up020-historical-pin-2026-12-15` (stacked on the Front Page v006 branch). Check out the
commit that adds `WINDOWS_PROOF_DEFECT_002_CORRECTION_2026-12-15.md` or later, in a fresh clone; keep both earlier
Windows runs (the failed run at `0f12444` and the focused v006 pass at `348763b`) untouched.

```
# 3.3 (unchanged command; now historical and checksum-guarded)
python3 tools/lf_run.py templates/newspaper-pages/press_pages_art_up020.py --with-baseline
```

Pass: step 05 prints `(checksum verified)` for pages 3, 5, 6 and 7; the four UP-020 HTML files are absent from
`git diff` after the run (their fit.json and preview.jpg are new render outputs beside them); `art_html` and
`art_pixels` pass in step 08; then the full sequence as in sections 0c, 0b and 0a. Front Page v006 (section 0c) is
unchanged and already passed HQ's focused Windows check at `348763b`.

## 0c. Front Page v006 correction (2026-12-15; focused Windows check passed at `348763b`)

The Windows run at `0f12444c9de11d8e2bb78c91928f15192e61df25` passed steps 00 to 05 and stopped at 05a: Front Page v005
overflowed AROUND THE BLOCK at the 8pt floor (fill 1.02). Diagnosis: Decision 21's "staffed" adds one line at the
floor (`FRONT_PAGE_V006_CORRECTION_2026-12-15.md`). HQ authorized Front Page v006: v005 plus one scoped rule,
`.box[data-name='AROUND THE BLOCK'] .bd .it:last-child{margin-bottom:0}`. It is a separate versioned change on branch
`issue-001/front-page-v006-2026-12-15` (stacked on the art-integration branch). Check out the commit that adds
`FRONT_PAGE_V006_CORRECTION_2026-12-15.md` or later, in a fresh clone; keep the failed run's clone and logs.

```
# 3.3a (replaces press_page1_v005.py)
python3 templates/newspaper-pages/press_page1_v006.py                    # Front Page v006 HTML/PNG/PDF
python3 tools/check_page1_v006_fit.py [--v005-fit <failed v005 fit.json>]   # 13 zones, 0 over, AROUND THE BLOCK >= 8pt
# 3.5a (replaces --v005)
python3 tools/validate_page1_candidate.py --v006
```

Expected: `page-1-portland/v006/issue_001_page_1_portland_candidate_v006.{png,pdf,preview.jpg,fit.json}` (tracked).
Both ten-page proofs (`proof-hq20261214`, `proof-art20261214`) now place Front Page v006. Pass (HQ Windows acceptance
criteria): 13 fitted zones; zero overflowing zones; AROUND THE BLOCK at or above 8pt; `--v006` passes (approved wording
unchanged, v006 is v005 plus the rule only); protected art and ads unchanged (`protected`, `bindings` sprint checks);
with `--v005-fit`, every other zone fitted as in v005; then every later step as in sections 0b and 0a.

## 0b. Art integration (production candidate 2026-12-14; its Front Page is now v006)

HQ's Artwork Handoff Recovered relay (2026-12-14T23:08Z) supplied the Page 9 and Page 10 art and Acceptances 004
and 005. They are integrated as a separate versioned change on branch `issue-001/art-integration-2026-12-14`
(stacked on PR #43): `../candidate-2026-12-14/README.md` section "Art integration". Check out the commit that adds
`ART_INTEGRATION_REPORT_2026-12-14.md` or later:
`git log -1 --format=%H -- issues/issue_001/production/sprint-2026-12-13/ART_INTEGRATION_REPORT_2026-12-14.md`.

```
# 3.3b (after 3.3a)
python3 templates/newspaper-pages/build_candidate_art20261214.py         # Pages 9 and 10: accepted art + Collector's File r4
# 3.5b (after 3.5a)
python3 tools/validate_pages_5_10_content.py --candidate-art
# 3.6b (after 3.6a)
python3 tools/build_sprint_proof.py proof-art20261214
```

Expected: `candidate-2026-12-14/pages/_generated/*_candidate_art20261214.{png,pdf}` plus the Page 9 press layers (not
tracked); `candidate-2026-12-14/pages/*_candidate_art20261214.{fit.json,preview.jpg}` (tracked);
`candidate-2026-12-14/proof-art20261214/_generated/issue_001_ten_page_proof_candidate_art_2026_12_14.pdf` (not tracked)
with its contact sheet and `PROOF_MANIFEST.json` (tracked). The HTML must not change (SHA-256 in
`render_environment.json`; the sprint check `candidate_art20261214` rebuilds it). Pass: Page 10 has zero overflowing
zones (watch the Collector's File, now four paragraphs, and the Collector's Desk feature); the sprint check
`art20261214_pixels` passes (Page 9 changes only inside the Seagullotine panel against the styled Page 9 rendered in step
07; Page 10 only inside the frame, Collector's File and feature box against the step 05b render); `--candidate-art`
passes. Look at actual size: Page 9 R1 lettering contrast, cumulative texture and patch boundaries; Page 10 cap
transparency in the PDF, text fit and the cap's appearance at actual size (HQ's review conditions).

## 0a. Previous target: production candidate 2026-12-14 (before the art integration)

HQ's Production Continuation (2026-12-14) applied Decisions 13–23 in the sources. The candidate is described in
`../candidate-2026-12-14/README.md` (pages, sources, HTML SHA-256, checks). Check out the PR #43 commit that adds that
README or later: `git log -1 --format=%H -- issues/issue_001/production/candidate-2026-12-14/README.md`.

```
# 3.3a Candidate 2026-12-14 (after 3.3)
python3 templates/newspaper-pages/press_page1_v006.py                    # Front Page v006 (v005 superseded, see section 0)
python3 templates/newspaper-pages/build_candidate_hq20261214.py          # Pages 2, 3, 5, 6, 7, 10
# 3.4a (after 3.4; 3.4 re-renders Page 8 from its Decision 23 HTML)
python3 templates/puzzle-dojo/original-v1/build_pack.py --out issues/issue_001/production/puzzle-dojo/playtest-v2-2026-12-14
# 3.5a (after 3.5)
python3 tools/validate_page1_candidate.py --v006
python3 tools/validate_pages_5_10_content.py --candidate
# 3.6a (after 3.6)
python3 tools/build_sprint_proof.py proof-hq20261214
```

Expected: `page-1-portland/v006/issue_001_page_1_portland_candidate_v006.{png,pdf,preview.jpg,fit.json}` (tracked);
`candidate-2026-12-14/pages/_generated/*.{png,pdf}` (not tracked) and `candidate-2026-12-14/pages/*.{fit.json,preview.jpg}`
(tracked); `puzzle-dojo/playtest-v2-2026-12-14/{PLAYTEST_PACK,ANSWER_KEYS}.pdf` (tracked);
`candidate-2026-12-14/proof/_generated/issue_001_ten_page_proof_candidate_2026_12_14.pdf` (not tracked) with its contact
sheet and `PROOF_MANIFEST.json` (tracked). The candidate HTML must not change: its SHA-256 values are in
`render_environment.json` `outputs_sha256` and the sprint check `candidate_hq20261214` rebuilds it. Pass: every
candidate render has zero overflowing zones (the longer Decision 23 clue and the Decision 15 ledger line are the ones to
watch), and both validators pass. The proof labels Page 9 (Acceptance 005 raster not received) and Page 10
(Acceptance 004 text not recovered) as not integrated.

## 1. Repository checkpoint

| What | Value |
|---|---|
| Repository | `egggggman/underground-press` (five g's) |
| Branch to check out | **Superseded (section 0):** render draft PR #48 at the controlling checkpoint commit. History: this row first named `issue-001/completion-sprint-2026-12-13` (draft PR #43) |
| It contains | #41 `091bbcb` (Page 03 v003 R1), #38 `38df529` (Pages 05, 06, 07, 03 intakes) and everything below them |
| Not on this branch (render separately if wanted) | #42 Page 09 patch kit (no corrected art yet), #45 Page 10 No. 002 intake (not approved, not wired) |
| Clean tree | `git status --porcelain` must print nothing before you start, and must still print nothing for tracked files after the build except the outputs listed in section 4 |

## 2. Environment

| Tool | Version used for every committed file | Notes |
|---|---|---|
| Python | 3.13.18 | The repo's tools run on plain `python3`; no requirements file. A venv with `--system-site-packages` is fine. |
| Playwright (Python) | 1.66.0 | `pip install playwright==1.66.0` |
| Chromium | Playwright build v1259 (Chrome for Testing 160.0.8195.19) | `python -m playwright install chromium` (official source only; add `--with-deps` on Debian/Ubuntu) |
| fontTools | 4.69.1 | only `fetch_fonts.py` needs it; not needed if you restore fonts as in step 3.1 |
| Pillow | 13.0.0 | |
| numpy | 2.5.3 | |
| scipy | 1.18.1 | needed for Pages 8 and 9 (`compose_press.py`), `validate_puzzle_styled` and `tests/test_press_treatment.py`; installed here 2026-12-14, press-treatment tests 8/8 pass |
| tesseract | command-line `tesseract` on PATH | needed only for `validate_puzzle_styled` |
| pytest | 9.1.1 | |
| reportlab | 5.0.1 | needed by `scripts/build_component_library.py`, which `tests/test_tooling.py` loads (step 12); Windows Proof Defect 006 |
| charset-normalizer | 3.5.1 | reportlab dependency. On Windows install everything with `pip install -r windows-render/requirements-windows.txt` |

Record the versions you actually used: `python -c "from importlib.metadata import version as v; print({p: v(p) for p in ['playwright','fonttools','pillow','numpy','scipy','pytest','reportlab','charset-normalizer']})"` and `python -m playwright --version`.

## 3. Commands, in order (from the repository root)

```
# 3.1 Fonts: use the subsets embedded in the committed pages (do NOT run fetch_fonts.py for these proofs)
python3 tools/restore_committed_font_subsets.py          # must print OK for all 7 and exit 0

# 3.2 Front Page v004 and its difference evidence
python3 templates/newspaper-pages/press_page1_v004.py
python3 tools/build_sprint_proof.py v003-baseline        # re-renders committed v003 in the same environment
python3 tools/build_sprint_proof.py evidence             # banner crops and banner_difference.json

# 3.3 Pages 03, 05, 06, 07 art-integration candidates plus fresh authoritative baselines
python3 templates/newspaper-pages/press_pages_art_up020.py --with-baseline

# 3.4 Pages the ten-page proof also needs (2 and 4 are committed PNGs already)
python3 templates/newspaper-pages/build_pages_5_10.py 10              # Page 10 only; its HTML rebuilds byte-identical (checked 2026-12-13)
python3 tools/compose_press_fresh.py --profile stronger --pages 8,9   # needs scipy; compose_press.py with previews kept out of the committed files (Defect 003)

# 3.5 Checks
python3 tools/sprint_2026_12_13_checks.py --json issues/issue_001/production/sprint-2026-12-13/validation.json
python3 tools/validate_page1_candidate.py --v003
python3 tools/validate_repo.py
python3 tools/validate_puzzle_styled.py                 # no --rebuild: it would rewrite the committed Page 8 HTML
python3 -m pytest -q

# 3.6 Ten-page proof (refuses to build if any page render is missing)
python3 tools/build_sprint_proof.py proof
```

If `build_pages_5_10.py` with no argument or `validate_puzzle_styled.py --rebuild` is run by mistake, check
`git status`: they rewrite committed HTML. With the restored fonts the rewrite should be byte-identical; if it is not,
discard it with `git checkout -- <file>` and report the difference rather than committing it.

## 4. Expected outputs

| Step | File | Tracked? |
|---|---|---|
| 3.2 | `page-1-portland/v004/issue_001_page_1_portland_candidate_v004.{png,pdf,fit.json,preview.jpg}` | yes (as v003) |
| 3.2 | `sprint-2026-12-13/front-page-v004/_generated/fresh_v003_same_environment.png` | no |
| 3.2 | `sprint-2026-12-13/front-page-v004/banner_evidence_v003_v004.png`, `banner_difference.json` | yes |
| 3.3 | `sprint-2026-12-13/pages/_generated/<page>_art_candidate_up020.{png,pdf}` and `<page>_fresh_authoritative.{png,pdf}` for Pages 3, 5, 6, 7 | no |
| 3.3 | `sprint-2026-12-13/pages/<page>_art_candidate_up020.fit.json` | yes |
| 3.3 | `sprint-2026-12-13/pages/<page>_art_candidate_up020.html`: checked against `render_environment.json` before any write and left byte-identical (Defect 002 correction); a mismatch stops step 05 | yes |
| 3.4 | `pages-5-10/_generated/issue_001_page_10_back_page.{png,pdf}` | no |
| 3.4 | `pages-5-10/issue_001_page_10_back_page.{html,preview.jpg,fit.json}` rewritten; the HTML must stay byte-identical | yes |
| 3.4 | `puzzle-dojo/styled-v1/_generated/issue_001_page_{8,9}_puzzle_dojo_styled.{png,preview.jpg}` and `p{8,9}.bg.png` | no |
| 3.4 | `puzzle-dojo/styled-v1/issue_001_page_{8,9}_puzzle_dojo_styled.preview.jpg`: committed historical previews, never written by a fresh render (Defect 003) | yes, unchanged |
| 3.5 | `sprint-2026-12-13/validation.json` | yes |
| 3.6 | `sprint-2026-12-13/proof/_generated/issue_001_ten_page_proof_sprint_2026_12_13.pdf` | no |
| 3.6 | `sprint-2026-12-13/proof/issue_001_ten_page_proof_sprint_2026_12_13_contact_sheet.jpg`, `PROOF_MANIFEST.json` | yes |

Paths are under `issues/issue_001/production/`. The proof labels every page above its sheet: Page 1 CANDIDATE v004;
Pages 3, 5, 6, 7 ART INTEGRATION CANDIDATE; Page 9 Seagullotine correction pending; Page 10 placeholder (No. 002 art
outstanding). Page pixels are not altered.

## 5. What must be true (validation procedure)

| Check | Pass condition |
|---|---|
| Fonts | `restore_committed_font_subsets.py` exits 0 (7 SHA-256 values, recorded in `render_environment.json`) |
| HTML unchanged | SHA-256 of the sprint and 2026-12-14 candidate HTML files still equals `render_environment.json` `outputs_sha256` (v004 `3cdc5ad8…a19f`, P3 `6a00c76e…05d`, P5 `0c66beb4…ff6b`, P6 `92b47760…1ba8`, P7 `61d2340d…a068`; candidate files listed in section 0's README) |
| Front Page v004 pixels | `v004_pixels` PASS: same size as fresh v003, and every changed pixel inside the banner strip (14, 1104, 764 x 52 pt = px 37, 2944 to 2075, 3083 at 2112 px wide, 4 px tolerance) |
| Environment drift | the same report gives fresh v003 vs committed v003 (`d7434ec5…76c5`). Record the count; a non-zero count means this machine renders differently and pixel comparisons must use the fresh baseline, never the committed PNG |
| Art pixels | `art_pixels` PASS: for Pages 3, 5, 6, 7, changes vs the fresh authoritative page are only inside the art slot plus its frame (6 px) |
| Bindings and protected assets | `bindings`, `art_html`, `v004_html`, `protected` PASS (they already pass here) |
| Page 1 Golden Image guard | `validate_page1_candidate.py` passes (Golden Image `d424a288…f39d9` untouched) |
| Puzzles | `validate_puzzle_styled.py` passes; it OCRs the press-treated Pages 8 and 9 |
| Tests | pytest all pass, including `test_rpr003_portability` and `test_press_treatment` |
| Committed page PNGs used as-is | Page 2 `c031035a…3f1c`, Page 4 `8ff55d8a…d239` |

## 6. What not to redo

Art intake, checksum verification and approval records for Pages 01, 03, 05, 06, 07; Front Page v004 HTML; the five
candidate HTML files; ART_BINDINGS; the playtest kit; the audits in `audit/`; the closure register. All are committed
and verified. Re-rendering does not need any of them rebuilt.

## 7. Returning the result

Commit only the tracked outputs listed in section 4 to the sprint branch (draft PR #43), plus a short note of the
versions used and the environment-drift count. Large `_generated` files stay out of git (they are git-ignored); share
the ten-page proof PDF with HQ directly. Then update the closure register (items 1, 2, 3, 11).
