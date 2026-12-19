# Windows rendering package: Issue 001 production candidate (2026-12-15, PR #48)

**Render target: draft PR #48, branch `issue-001/up020-historical-pin-2026-12-15`, at the controlling checkpoint commit
HQ names** (HQ Windows Proof Continuation, 2026-12-15, `../directives/HQ_WINDOWS_PROOF_CONTINUATION_2026-12-15.md`).
It supersedes the earlier instruction to render PR #46 at `0f12444`, and every older checkout instruction in this
folder and in `../RENDER_HANDOFF.md` (branch `issue-001/completion-sprint-2026-12-13`, folder `C:\up`). PR #48
carries the production candidate 2026-12-14 with the art integration (HQ Decisions 13–23, Art Acceptances 004 and 005,
Collector's File r4 with the HQ-confirmed feature-box title "COLLECTOR'S DESK"), Front Page v006 and the historical
UP-020 correction (`../../candidate-2026-12-14/README.md`, `../WINDOWS_PROOF_DEFECT_002_CORRECTION_2026-12-15.md`).
A file cannot name the commit that adds it, so the exact 40-character commit comes from HQ's message or the closure
register; section 3 checks it out by that commit, in a **new, separate clone** (`C:\up-pr48c`), and the runner stops if
`HEAD` is any other commit. Keep both earlier Windows runs untouched as evidence: the clone and `run-<time>` folder of
the failed run at `0f12444` (Defects 001 and 002), and the focused v006 run at `348763b` (`C:\up-v006`, which passed).
Do not render in either of those folders, nor in `C:\up-pr48` (the run at `63baf65` that stopped at step 08 on
Defects 003 and 004, `run-20261215-203013`), nor in `C:\up-pr48b` (the run at `dedfb71` that stopped at step 11 on
the F2 header-tag OCR check, with the F2 probes run there): keep them as evidence and render the new checkpoint in a new
clone.

**Folders since 2026-12-19** (`docs/WORKSTATION_STORAGE.md`): the paths in the paragraph above are where those runs
happened. All but `C:\up-pr48c` are now in `C:\projects\underground-press\archive`. `C:\up-pr48c` holds the accepted
run; do not render in it or move it. Any future authorized render uses a new clone under
`C:\projects\underground-press\active`, which the commands below call `$Clone`. No further render is authorized now.

Defect 002: step 05 rebuilds the four 2026-12-13 UP-020 art candidates (pages 03, 05, 06, 07). It now builds them with
the editorial copy of 2026-12-13 and checks each HTML against the SHA-256 recorded in `render_environment.json` before
writing anything. A clean run leaves those four files byte-identical (they never appear in `git diff`). If step 05
reports `UP-020 HISTORICAL CHECKSUM MISMATCH`, it has written nothing: stop and send its logs (section 7).

Front Page v006 replaces v005 in step 05a; it passed HQ's focused Windows check at `348763b` (13 fitted zones, 0
overflowing, AROUND THE BLOCK 8.28pt). Step 05a1 repeats that check; `-V005Fit <path>` (the failed run's
`issue_001_page_1_portland_candidate_v005.fit.json`) also confirms that no neighbouring zone changed. The runner stops
at the first failure. Steps 05a to 13b render and check the candidate; the earlier steps still produce the v004, UP-020
and styled Page 9 baselines the sprint checks compare against. The dependencies installed for the earlier runs can be
reused (copy or keep the same `.venv` versions; do not reinstall Chromium or tesseract).

HQ "Production Execution Continuation" (2026-12-14) asks for the exact portable rendering package for an isolated
Windows workstation. This folder is that package. It runs the same steps as `../RENDER_HANDOFF.md` (which stays the
reference for what each step makes and what must be true), with Windows commands and the two fixes Windows needs.
**Rendering produces review proofs only. It is not visual, print or publication approval, and nothing here authorizes a
merge.** Keep every PR draft. The Chromium blocker on the Claude cloud computer stays as recorded in
`../RENDER_ENVIRONMENT.md`; nothing here works around it.

Not tried on Windows yet: no Windows machine is available to Production. The Python helpers were tested on Linux
(`tests/test_lf_run_and_preflight.py`, including a simulation of Windows line endings). Report any step that fails.

## 1. Files

| File | What it does |
|---|---|
| `render_issue001.ps1` | Runs every step in order, stops at the first failure, writes one log per step, records versions and SHA-256 of every output. Installs, downloads, commits and pushes nothing. |
| `../../../../../tools/render_preflight.py` | Reads the machine and the checkout and says PASS or FAIL per check (Python 3.13, every package of `requirements-windows.txt` at its exact version, Chromium present, tesseract, clean checkout, LF line endings, recorded HTML checksums, font subsets). Changes nothing. |
| `requirements-windows.txt` | The exact Python packages for every step, 00 to 14 (Windows Proof Defect 006: reportlab 5.0.1 and charset-normalizer 3.5.1 were missing from the earlier install line, so step 12 failed). Section 3 installs it; the preflight fails if any package in it is missing or at another version. |
| `../../../../../tools/check_resume_continuity.py` | Guards a run continued at step 12 (section 4a): same commit, the failed run reached step 12 and no output changed since, step 08 reproduces its `validation.json` byte for byte, and no step 01-11 output changes during the resume. Writes only into the new resume folder. |
| `../../../../../tools/lf_run.py` | Runs a repository script so the text files it writes keep LF line endings (see section 5). |

## 2. Versions

| Tool | Version | Source |
|---|---|---|
| Windows | 10 or 11, 64-bit | |
| Git for Windows | any current release | git-scm.com |
| Python | 3.13, 64-bit (the cloud computer used 3.13.18; if python.org has no Windows installer for that exact release, use the newest 3.13.x installer and record it) | python.org |
| Playwright (Python) | **1.66.0** exactly | PyPI |
| Chromium | Playwright build v1259 (Chrome for Testing 160.0.8195.19), installed by `playwright install chromium` | Playwright's own download, nothing else |
| Pillow | 13.0.0 | PyPI |
| numpy | 2.5.3 | PyPI |
| pytest | 9.1.1 | PyPI |
| fontTools | 4.69.1 (optional; only `fetch_fonts.py` uses it, and these proofs do not) | PyPI |
| scipy | 1.18.1 (installed and tested on the cloud computer 2026-12-14 under Nick's authorization; press-treatment tests 8/8 pass) | PyPI |
| reportlab | **5.0.1** exactly (step 12: `tests/test_tooling.py` loads `scripts/build_component_library.py`, which imports it; Windows Proof Defect 006) | PyPI |
| charset-normalizer | **3.5.1** exactly (a reportlab dependency; pip would otherwise pick a newer one) | PyPI |
| tesseract | 5.x command line, on PATH; record the version | the Windows build that the tesseract-ocr project's documentation points to |

The script records what was actually used (`pip-freeze.txt`, `python-version.txt`, `playwright-version.txt`,
`tesseract-version.txt`).

## 3. Setup (PowerShell, once)

Use a short folder without spaces. The checkout **must** keep LF line endings (section 5).

Replace `<COMMIT>` with the controlling checkpoint commit, all 40 characters. The `$Clone` folder must not exist yet.

```powershell
$Commit = "<COMMIT>"
$Clone = "C:\projects\underground-press\active\render-$($Commit.Substring(0,7))"
git clone --config core.autocrlf=false https://github.com/egggggman/underground-press.git $Clone
cd $Clone
git fetch origin issue-001/up020-historical-pin-2026-12-15
git checkout --detach $Commit
git rev-parse HEAD                                   # must print $Commit exactly
git merge-base --is-ancestor $Commit origin/issue-001/up020-historical-pin-2026-12-15; $LASTEXITCODE   # must print 0 (the commit is on PR #48's branch)
git status --porcelain                               # must print nothing

py -3.13 -m venv .venv
.venv\Scripts\python.exe -m pip install --upgrade pip
.venv\Scripts\python.exe -m pip install -r issues\issue_001\production\sprint-2026-12-13\windows-render\requirements-windows.txt
.venv\Scripts\python.exe -m playwright install chromium
```

The repository is private, so the clone needs a GitHub account that can read it. Install tesseract and add its folder
to PATH, then open a new PowerShell window. `.venv` is git-ignored.

## 4. Run

```powershell
cd $Clone
.venv\Scripts\python.exe tools\render_preflight.py
powershell -NoProfile -ExecutionPolicy Bypass -File issues\issue_001\production\sprint-2026-12-13\windows-render\render_issue001.ps1 -ExpectCommit $Commit -V005Fit C:\projects\underground-press\archive\up-proof-001\issues\issue_001\production\page-1-portland\v005\issue_001_page_1_portland_candidate_v005.fit.json
```

`-ExpectCommit` stops the run before any step if `HEAD` is not the controlling checkpoint, and step 14 checks it again.
`-V005Fit` reads, never writes, the fit report the failed v005 run wrote in its own clone (archived as
`up-proof-001`; leave the option out if the file is not there).

The preflight must end with `preflight PASSED`. The `-ExecutionPolicy Bypass` applies to this one run only; it does not
change the machine's policy. Steps, in order (same as `RENDER_HANDOFF.md` section 3):

| Step | Command (run through `tools\lf_run.py`) |
|---|---|
| 00 | `tools\render_preflight.py` |
| 01 | `tools\restore_committed_font_subsets.py` (never `fetch_fonts.py` for these proofs) |
| 02 | `templates\newspaper-pages\press_page1_v004.py` |
| 03 | `tools\build_sprint_proof.py v003-baseline` |
| 04 | `tools\build_sprint_proof.py evidence` |
| 05 | `templates\newspaper-pages\press_pages_art_up020.py --with-baseline` (2026-12-13 copy; checksum-verified before any write; mismatch = stop, nothing written) |
| 05a | `templates\newspaper-pages\press_page1_v006.py` (Front Page v006 = v005 + the HQ-authorized AROUND THE BLOCK spacing rule) |
| 05a1 | `tools\check_page1_v006_fit.py [--v005-fit <failed v005 fit.json>]` (focused v006 acceptance; not through `lf_run.py`) |
| 05b | `templates\newspaper-pages\build_candidate_hq20261214.py` (Pages 2, 3, 5, 6, 7, 10 of the 2026-12-14 candidate) |
| 05c | `templates\newspaper-pages\build_candidate_art20261214.py` (Pages 9 and 10 with the accepted art and Collector's File r4) |
| 06 | `templates\newspaper-pages\build_pages_5_10.py 10` (Page 10 only) |
| 07 | `tools\compose_press_fresh.py --profile stronger --pages 8,9` (runs `styled-v1\compose_press.py` unchanged, with its previews sent to `styled-v1\_generated\`; the committed historical previews are never written, and the step stops if one changed: Defect 003. Page 8 now carries the Decision 23 clue) |
| 07a | `templates\puzzle-dojo\original-v1\build_pack.py --out issues/issue_001/production/puzzle-dojo/playtest-v2-2026-12-14` (playtest pack v2 PDFs) |
| 08 | `tools\sprint_2026_12_13_checks.py --require-art20261214 --json ...\validation.json` (a missing Page 9 or Page 10 comparison input fails, never skips) |
| 09 | `tools\validate_page1_candidate.py --v003` |
| 09a | `tools\validate_page1_candidate.py --v006` |
| 09b | `tools\validate_pages_5_10_content.py --candidate` |
| 09c | `tools\validate_pages_5_10_content.py --candidate-art` |
| 10 | `tools\validate_repo.py` |
| 11 | `tools\validate_puzzle_styled.py` (never `--rebuild`; F2 reads each header tag inside its cream label, threshold 0.900 unchanged: HQ F2 Correction Acceptance, 2026-12-16) |
| 12 | `python -m pytest -q` (includes `test_press_treatment` and `test_rpr003_portability`) |
| 13 | `tools\build_sprint_proof.py proof` |
| 13a | `tools\build_sprint_proof.py proof-hq20261214` (ten-page proof of the 2026-12-14 candidate before the art integration) |
| 13b | `tools\build_sprint_proof.py proof-art20261214` (ten-page proof of the current candidate: all ten pages with accepted art) |
| 14 | `tools\check_windows_run_integrity.py --expect-commit <COMMIT> --json ...\integrity.json` (reads only; after the checksums are written): the final proof's Page 1 is Front Page v006 (its `PROOF_MANIFEST.json` names the v006 PNG with that PNG's SHA-256, and the v006 HTML matches its recorded SHA-256); `git diff` lists no tracked HTML; the four 2026-12-13 UP-020 HTML files match `render_environment.json`; `validation.json` holds a complete passing `art20261214_pixels` (Page 9 untreated comparison, both treated Page 9 reconstructions, Page 10 comparison, no missing input); `HEAD` is the expected commit |

Logs, versions, `checkout.txt` (the commit and branch rendered), `integrity.json` and `OUTPUT_SHA256.txt` go to `windows-render\generated\run-<time>\` (git-ignored). To repeat a run after
fixing a failure, run the script again; add `-SkipPreflight` only if the preflight already passed on this machine.
A run that passed steps 00-11 and stopped at step 12 can instead be continued (section 4a).

## 4a. Continue a run that stopped at step 12 (Windows Proof Defect 006, 2026-12-17)

Only for a run that passed steps 00-11 and failed at step 12. Check out, in the same clone, the commit that carries the
resume (`$Commit` below; it may be the commit the run rendered, or a later commit on PR #48 that changes only the
resume tooling, its tests and documents, which step R0 checks). The checkout keeps every rendered output and the
tracked outputs the run changed. Install the packages into the same `.venv` (installing touches no file in the checkout), then:

```powershell
$Clone = "<the clone that holds the failed run>"
$Evidence = "C:\projects\underground-press\evidence"
cd $Clone
$Commit = "<COMMIT>"
git status --porcelain > "$Evidence\$(Split-Path $Clone -Leaf)-status-before-resume.txt"   # outside the clone; the tracked outputs the run changed
git fetch origin issue-001/up020-historical-pin-2026-12-15
git checkout --detach $Commit
git rev-parse HEAD                                   # must print $Commit exactly
git status --porcelain                               # must list the same files as that snapshot
.venv\Scripts\python.exe -m pip install -r issues\issue_001\production\sprint-2026-12-13\windows-render\requirements-windows.txt
.venv\Scripts\python.exe tools\render_preflight.py --resume
powershell -NoProfile -ExecutionPolicy Bypass -File issues\issue_001\production\sprint-2026-12-13\windows-render\render_issue001.ps1 -ExpectCommit $Commit -ResumeRun issues\issue_001\production\sprint-2026-12-13\windows-render\generated\run-<time>
```

The resume writes a new `run-<time>-resume` folder and never writes into the failed run's folder or its outputs. In order:

| Step | What it does |
|---|---|
| R0 | `check_resume_continuity.py before`: `HEAD` is `-ExpectCommit`; it is the commit in the failed run's `checkout.txt`, or a descendant that changes only the resume tooling, its tests and documents (`RESUME_SAFE_FILES`), so every input of steps 01-07a is the one the run used; the failed run logged steps 01-11 and step 12 (the runner stops at the first failure, so a step 12 log means 01-11 exited 0); it has no `OUTPUT_SHA256.txt`, `integrity.json` or step 13-14 log; no rendered output is newer than the failed run's last log. Records the failed run's files (`RUN_EVIDENCE_SHA256.txt`) and every output (`OUTPUTS_BEFORE_RESUME.sha256`) |
| R00 | `render_preflight.py --resume`: every package in `requirements-windows.txt`, Chromium, tesseract, LF HTML, recorded HTML checksums, no tracked HTML changed (in place of the clean-checkout check, since steps 05-07 legitimately change tracked outputs), font subsets present (step 01 restored them) |
| 01-07a | not run; their outputs are used as they are |
| 08 | the sprint checks again, against the existing outputs, written to the resume folder's `validation.json` |
| R08 | that `validation.json` must be byte-identical to the failed run's `sprint-2026-12-13\validation.json`, and every check in it must pass |
| 09-11 | the page, copy, repository and Puzzle Dojo checks again (they read only) |
| 12, 13, 13a, 13b | pytest and the three ten-page proofs |
| R13 | `check_resume_continuity.py after`: every output recorded in R0 is unchanged except inside the three proof folders, and no new file appears outside them |
| 14 | the integrity check, unchanged |

Send back the failed run's folder and the resume folder together; section 6 applies to the resume folder.

## 5. What Windows changes, and how the package handles it

| Difference | Effect | Handling |
|---|---|---|
| Line endings in git | `core.autocrlf=true` would turn the committed HTML into CRLF, so every recorded HTML checksum fails | Clone with `core.autocrlf=false`; the preflight fails if HTML has CRLF |
| Line endings when Python writes | Windows text mode writes CRLF, so rebuilt HTML and JSON would differ byte for byte from the committed files | Every build step runs through `tools\lf_run.py`, which makes text writes LF; it changes nothing on Linux |
| Text rasterizing | Chromium on Windows may draw the same fonts with slightly different pixels than on Linux | Expected. `v004_pixels` and `art_pixels` compare against fresh baselines rendered in the same run, never against committed Linux PNGs. Record the environment-drift count the report gives for fresh v003 vs committed v003 (`d7434ec5…76c5`) |
| OCR | a different tesseract build can read some characters differently | If `11_puzzle_styled` fails, keep its log and report which reads failed; do not change puzzles |
| Proof label font | the label strip above each page uses Arial Bold on Windows (DejaVu Sans Bold on Linux) | Labels only; page pixels are untouched |
| Console encoding | non-ASCII output could fail in the Windows console | The script sets `PYTHONUTF8=1` |

## 6. After the run

Pass conditions are those of `RENDER_HANDOFF.md` section 5. Then:

0. Step 14 must end with `integrity PASSED`.
1. `git-status-after.txt` must list only the tracked outputs in `RENDER_HANDOFF.md` section 4. If an HTML file appears
   in `git diff`, stop: discard it with `git checkout -- <file>` and report the difference instead of sending it.
2. Make one patch of the tracked outputs: `git diff --binary --output="C:\projects\underground-press\evidence\render-<commit>.patch"`.
3. Send back to Production: that patch, the whole `run-<time>` folder, and the three ten-page proof PDFs
   (`candidate-2026-12-14\proof-art20261214\_generated\issue_001_ten_page_proof_candidate_art_2026_12_14.pdf`, the
   current candidate; `candidate-2026-12-14\proof\_generated\issue_001_ten_page_proof_candidate_2026_12_14.pdf`; and
   `sprint-2026-12-13\proof\_generated\issue_001_ten_page_proof_sprint_2026_12_13.pdf`), plus the two playtest v2
   PDFs in `puzzle-dojo\playtest-v2-2026-12-14\`.
4. Production checks the patch and logs, commits the outputs to draft PR #48 with the recorded
   versions and drift count, and updates the closure register (items 1, 2, 3, 11). Do not push, merge or publish from the workstation.

## 7. Stop and report (do not work around)

- `playwright install chromium` fails: report the exact message. Do not download a browser from anywhere else.
- Preflight FAIL on line endings or HTML checksums: re-clone with `core.autocrlf=false`; do not edit files to match.
- Any step fails: send its `.out.log` and `.err.log`.
- The runner says `HEAD is ..., not the controlling checkpoint`: nothing ran. Check out the exact commit (section 3);
  do not pass a different `-ExpectCommit` to make it go.
- Step 07 `HISTORICAL PREVIEW CHANGED`: send `07_pages8_9_press.err.log`; do not restore or edit the previews to pass.
- Step 08 `art20261214_pixels` FAIL: send `validation.json`. Page 9 is compared before press treatment (Defect 004); a
  `treated_reproduces_from_layer: false` row means a treated Page 9 was not made from its own layer.
- Step 08 `art20261214_pixels` FAIL with `missing_inputs`: a comparison image was not rendered. Send `validation.json` and
  the step 05c and 07 logs; do not copy images in or rerun without the flag.
- Step 14 `integrity FAILED`: send `integrity.json` and `14_integrity.out.log`; do not edit files to make it pass.
- Preflight `FAIL package ...`: install `requirements-windows.txt` (section 3) into `.venv`; do not install other versions.
- A resume step `R0`, `R08` or `R13` fails: send the resume folder and the failed run's folder; do not edit outputs or
  logs to make it pass. Keep both folders and the clone; a full render then needs a fresh clone (section 3, a new
  folder name), because the preflight requires a clean checkout.
- Step 05 `UP-020 HISTORICAL CHECKSUM MISMATCH`: nothing was written. Do not edit the HTML or `render_environment.json`
  to match; send `05_art_pages.err.log`.

Not redone (already committed and verified): art intake, checksums and approval records for Pages 01, 03, 05, 06, 07;
Front Page v004 HTML; the five candidate HTML files; ART_BINDINGS; audits; playtest kit; closure register.
