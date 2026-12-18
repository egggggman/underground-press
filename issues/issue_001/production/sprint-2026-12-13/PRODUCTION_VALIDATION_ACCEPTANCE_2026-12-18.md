# Issue 001: Windows production validation accepted (HQ, 2026-12-18)

HQ "Issue 001 Production Validation Acceptance" (verbatim with Nick's log in
`directives/HQ_PRODUCTION_VALIDATION_ACCEPTANCE_2026-12-18.md`) records the Windows production validation as GREEN.

| Item | Value |
|---|---|
| Accepted checkpoint | `8cd0d7d2ce598b0e627cd324f3fed12dbe659bdc` (draft PR #48) |
| Workstation clone | `C:\up-pr48c` |
| Original run (stopped at step 12, Defect 006) | `windows-render/generated/run-20261216-195941` (rendered at `6a8e9fa`) |
| Continuation | `windows-render/generated/run-20261217-195120-resume` |
| Results | continuity before, validation byte-identical, after: PASS; sprint checks 8/8; repository validation PASS; Puzzle Dojo 38/38; pytest 174 passed; three ten-page proofs built; step 14 integrity PASSED |

This is production validation only. It is not visual acceptance, print approval or publication, and nothing is
merged. The rest of this file covers HQ's seven authorized actions.

## 1-2. Evidence transfer and preservation

The evidence exists only on the workstation. `Issue001_windows_evidence_tool_8cd0d7d.zip`
(SHA-256 `7c116632c4d392a105fd3e28f957a94d0d73b83cc2c0185e937a228c3cbf8194`, in the shared sprint folder, not in
the repository) holds a read-only collector and its EXECUTE.txt. The collector refuses to run unless HEAD is
`8cd0d7d` and both run folders exist. It writes zip parts outside the clone: git state, the audit of every tracked
file that differs from HEAD, both run folders whole, and every untracked or ignored output under `issues/` and
`templates/`, with a SHA-256 manifest. It renders nothing, checks nothing out and deletes nothing. `C:\up-pr48c` and
both run folders stay as they are until visual acceptance and print approval are recorded.

## 4. Tracked files that differ from HEAD on the workstation (traced from the code; to confirm against the transfer)

Nick's console shows three tracked files modified in `C:\up-pr48c`, already before the resume.

| File | What writes it | Why it differs on Windows | Effect on the proofs |
|---|---|---|---|
| `templates/newspaper-pages/components-art20261214/seagullotine-panel.ap005.svg` (HEAD `09302e44…0837`, 4,771,294 bytes) | `build_candidate_art20261214.page9_html()` writes it every time it builds Page 9. Three callers: step 05c and step 08 (`check_candidate_art20261214` calls `A.build("9")`), both under `tools/lf_run.py`, and pytest at step 12 (`tests/test_sprint_2026_12_13.py::test_art_candidate_2026_12_14_pages_9_and_10`), which runs without `lf_run.py`. | `panel.write_text(svg)` uses text mode, so on Windows the file's one trailing line feed becomes CR LF when pytest writes it. Expected Windows file: 4,771,295 bytes, one carriage return at byte 4,771,293, SHA-256 `94ef8ec97beef8cc04e8a0de9b146dd4f9edc650286b375bc86bfca568b8c07a`; the embedded raster still decodes to `dfc9ad16…8e71`. The earlier Windows runs at `63baf65` and `dedfb71` stopped at steps 08 and 11, before pytest, which fits the SVG change first appearing in `run-20261216-195941`. | None expected: Page 9 was rendered at step 05c from the LF file; step 08 compares the file in text mode (CR LF reads as LF); steps 13-13b assemble existing PNGs and never read the SVG. |
| `issues/issue_001/production/pages-5-10/issue_001_page_10_back_page.fit.json` and `.preview.jpg` | step 06 (`build_pages_5_10.py 10`), which renders the Page 10 master with the workstation's Chromium and rewrites its tracked fit report and JPEG preview (reported since 2026-12-16, register rev 15) | Windows font rasterization changes the measured fit numbers and the preview pixels; the HTML master is unchanged (step 14 `no_tracked_html_changed`). | The ten-page sprint proof (step 13) uses this run's full-size Page 10 PNG, which is the intended Windows render. The tracked pair are side outputs. |

The collector's `meta/tracked-modified-audit.json` gives, for each file, both SHA-256s, carriage returns, whether the
change is line endings only, the first differing byte, the decoded SVG raster checksum, the parsed JSON differences
and the preview pixel difference. The audit is final only when that file confirms the expectations above.

Not done, for HQ to decide: whether to restore the three files on the workstation after the transfer
(`git restore`), and whether to stop the test from writing a tracked file (for example by writing the panel with
`newline="\n"`). Either is a change after the accepted checkpoint, so neither is made here.

## 3, 6. Proof verification and the checksum-bound candidate (after the transfer)

Checks to run on the transferred files, with results recorded here and in the closure register:

1. Every packaged file matches `meta/MANIFEST.sha256`; each zip part matches `ZIPS.sha256.txt`.
2. Every file named in the resume run's `OUTPUT_SHA256.txt` is present and matches.
3. Each of the three `PROOF_MANIFEST.json` files: `pdf_sha256` matches its PDF; each page's `sha256` matches its
   source PNG and `OUTPUT_SHA256.txt`; ten pages in order 1-10.
4. Each proof PDF: ten pages, each 2112 x 3384 px at 192 ppi (11 x 17.625 in: the page plus its 120 px label bar).
5. Each contact sheet: ten tiles in page order.
6. The art candidate proof (`proof-art20261214`): Page 1 is Front Page v006; Pages 9 and 10 are the art candidates.
7. Playtest pack v2: `PLAYTEST_PACK.pdf` and `ANSWER_KEYS.pdf` present, US Letter, with the Decision 23 clue for 25A.

The checksum-bound candidate for HQ visual acceptance is the art candidate proof
`issue_001_ten_page_proof_candidate_art_2026_12_14.pdf`, bound to its manifest, its ten source PNG checksums, the
resume run's `OUTPUT_SHA256.txt` and commit `8cd0d7d`. The binding is written only after checks 1-7 pass.

## 7. Actual-size prototype and human playtest

`PROTOTYPE_AND_PLAYTEST_INSTRUCTIONS_2026-12-18.md` (this folder) and the updated
`playtest/FACILITATOR_GUIDE.md`. Preparing instructions is authorized; printing the prototype, running the playtest,
visual acceptance and print approval are separate steps.
