# Windows Proof Defects 003 and 004: root causes and corrections (2026-12-15)

Directive: `directives/HQ_WINDOWS_PROOF_DEFECTS_003_004_2026-12-15.md` (HQ, pasted by Nick 2026-12-16T01:41Z).
Evidence run: draft PR #48 at `63baf651f65ecd8c398c5b541a6cd07348f5b66e`, Windows checkout `C:\up-pr48`,
`run-20261215-203013`, stopped at step 08 (`protected` and `art20261214_pixels` FAIL). That checkout and its run folder
stay as they are; the original RED evidence is on the Windows workstation (section C).

Nothing here changes art, copy, layout, press treatment, the authorized regions, the 6 pt margin, the zero-outside rule,
the protected paths or any recorded checksum. Review proofs only; nothing is accepted, merged or published.

## A. Defect 003: historical preview preservation

**Writer.** Runner step 07 ran `templates/puzzle-dojo/styled-v1/compose_press.py --profile stronger --pages 8,9`.
Its `build()` saves the preview with
`fin.resize((1056, 1632), ...).save(OUT / f"{NAMES[page]}{tag}.preview.jpg", quality=88)`, where `OUT` is the
`styled-v1/` folder that holds the masters. So every fresh run rewrites the two committed historical previews:

| File (committed, protected) | SHA-256 (unchanged in the repository) |
|---|---|
| `puzzle-dojo/styled-v1/issue_001_page_8_puzzle_dojo_styled.preview.jpg` | `6696e4fc20829609aa4d0c5e63040d39b31b81543f79f923a3072d39dd184b36` |
| `puzzle-dojo/styled-v1/issue_001_page_9_puzzle_dojo_styled.preview.jpg` | `e482830ee2bba0c6d205bbb1fdd91bdcfc861c07cbda34612f4c0df1e2cc0089` |

A fresh preview can never match these: Page 8 now carries the HQ Decision 23 clue, and Windows Chromium rasterizes
differently. The cloud computer never ran step 07 (no Chromium), which is why this showed only on Windows. HQ's report
names only these two files; the other writers near the protected paths stay outside them or inside HQ-authorized
paths (`build_pack.py` writes the playtest v2 folder; the styled validator rebuilds nothing without `--rebuild`).

**Correction.** New `tools/compose_press_fresh.py`; runner step 07 (and the Linux handoff) call it instead of
`compose_press.py`. It runs the same `compose_press.build`, unchanged, but gives it an output path that resolves
`*.preview.jpg` inside the git-ignored `styled-v1/_generated/` and everything else (the masters it reads) exactly as
before. It records the committed previews' SHA-256 before the build and exits 2 (`HISTORICAL PREVIEW CHANGED`) if any
changed. `compose_press.py` is a protected file and is not modified; the previews stay protected; no exception was added
to the protected-file check.

## B. Defect 004: Page 9 pixel isolation

**Generation order and paths (all in one run, separate processes and folders).**

| Step | Input | Outputs |
|---|---|---|
| 05c candidate | `candidate-2026-12-14/pages/issue_001_page_9_puzzle_dojo_styled_candidate_art20261214.html` | `candidate-2026-12-14/pages/_generated/p9.bg.png` (untreated full page), `..._candidate_art20261214.png` (treated) |
| 07 baseline | `puzzle-dojo/styled-v1/issue_001_page_9_puzzle_dojo_styled.html` | `puzzle-dojo/styled-v1/_generated/p9.bg.png`, `issue_001_page_9_puzzle_dojo_styled.png` (treated) |

Both go through `compose_press.build(9, "stronger")`: profile `stronger`, seed `1990 + 9 = 1999`, the same two
protected ad rectangles and the same paper-tone side strips. The treatment is deterministic: the same input treated
twice gives 0 changed pixels. Order does not matter (different folders, different processes).

**Root cause.** The validator compared the wrong processing stage. `art20261214_pixels` compared the two *treated*
Page 9 images, but `press_treatment.treat()` is whole-page by design:

- it finds "bare paper" with whole-page percentiles of luminance and edge strength, and takes their median;
- it fits a cubic vignette surface to that paper and divides it out of every pixel;
- its random generator first draws `rng.choice(len(bare-paper pixels), 150000)`, so when the panel changes the count
  of bare-paper pixels, every later noise field (mottle, density, grain, warp, flecks) is drawn from a different point
  in the stream.

So changing the panel alone moves pixels over the whole treated page. Reproduced here without Chromium on a full-size
page layer (the committed Page 4 render as a stand-in), changing only the Page 9 panel rectangle:

| Comparison | Changed px | Outside panel + 6 pt |
|---|---|---|
| untreated layers | 840,740 | **0** |
| treated pages (what step 08 compared) | 5,475,277 | 4,571,690 |
| same layer treated twice | 0 | 0 |

These match the Windows figures HQ reported (5,454,145 changed, 4,554,716 outside). Page 10 passed because its
candidate and baseline are compared untreated. The Page 9 source and component checks passing is consistent: the
candidate HTML differs from the master only at the panel.

**Correction** (`tools/sprint_2026_12_13_checks.py`). For Page 9, `art20261214_pixels` now compares the two untreated
full-page layers that `compose_press` renders in each run (`p9.bg.png`), with the same authorized region
`(22, 676, 476, 248) pt`, the same 6 pt margin and the same zero-outside rule. A new part of the same check,
`check_page9_treatment_reproduces`, re-applies the press treatment to each layer with the master's parameters and
requires the treated baseline and candidate to equal it pixel for pixel, so both treated pages are shown to come from
those layers by the same deterministic process. Page 10 is unchanged.

## C. RED evidence

On the Windows workstation, as HQ directs: `C:\up-pr48` (the two rewritten previews in its working tree) and
`windows-render\generated\run-20261215-203013\` (`08_sprint_checks.out.log` / `.err.log`, and the sprint
`validation.json` the step wrote). The runner stops at the first failure, so that run has no `OUTPUT_SHA256.txt` or
`git-status-after.txt`. Reproduced here as regression tests (section D).

## D. Regression tests (`tests/test_sprint_2026_12_13.py`)

- committed previews keep their SHA-256; the wrapper sends only `*.preview.jpg` to `_generated`;
- wrapper run (Chromium render replaced by a fixed layer): committed preview unchanged, fresh preview in `_generated`;
- deliberate failure: `compose_press.build` alone rewrites the preview, and the guard reports it; the wrapper exits 2;
- runner step 07 calls the wrapper;
- Defect 004 reproduced: panel-only change, untreated outside = 0, treated outside > 1,000,000, same input = 0;
- Page 9 press parameters in the check match `compose_press.build`;
- pixel check: panel-only change passes; deliberate failures for a change outside the panel, a change just beyond the
  6 pt margin, and a treated page not made from its layer.

## E. Windows

Render the new controlling checkpoint in a new clone, `C:\up-pr48b` (`windows-render/RENDER_WINDOWS.md`). Expected:
step 07 prints `historical previews unchanged`; step 08 `protected` and `art20261214_pixels` PASS; step 14
`integrity PASSED`.

## F. Fail-closed Windows gate (HQ methodology acceptance, 2026-12-16)

HQ accepted the Defect 003 correction and the Defect 004 method in principle, and asked for proof that the Windows run
cannot be accepted with a missing comparison input (`directives/HQ_DEFECTS_003_004_METHODOLOGY_ACCEPTANCE_2026-12-16.md`).

**Finding at `7917bde`: it could.** `art20261214_pixels` skipped any Page 9 or Page 10 pair whose files were missing and
reported PASS when at least one pair ran, or SKIPPED (exit 0) when none did. Step 08 fails only on exit code 1, and
step 14 did not look at the pixel check. Probe (`evidence/GATE_PROBE_7917bde_RED.txt`): each of the six inputs missing,
all Page 9 inputs missing, all PASS; all six missing, SKIPPED. Nothing later in the runner catches it.

**Correction (narrow; no threshold, region or margin change):**

1. `tools/sprint_2026_12_13_checks.py`: with `--require-art20261214`, a missing Page 9 untreated layer, a missing treated
   Page 9 image (so its exact reconstruction cannot run), or a missing Page 10 image is a FAIL row with
   `missing_inputs`, never a skip. Without the flag (Linux, no Chromium) behaviour is unchanged.
2. `windows-render/render_issue001.ps1`: step 08 passes `--require-art20261214`.
3. `tools/check_windows_run_integrity.py` (step 14, reads only): new row `art20261214_pixels_complete` fails unless
   step 08's `validation.json` reports `art20261214_pixels` passed with a passing Page 9 untreated comparison, passing
   exact reconstructions of both treated Page 9 images, a passing Page 10 comparison, and no missing input. A missing,
   skipped, partial or failed result fails, so a run without the flag cannot pass either.

After the correction the same probe fails every missing-input case (`evidence/GATE_PROBE_FAIL_CLOSED_GREEN.txt`).

| HQ confirmation | Where it is enforced |
|---|---|
| Both Page 9 untreated images mandatory | step 08 with the flag; step 14 requires the Page 9 untreated row |
| Both treated images and exact reconstruction mandatory | step 08 with the flag; step 14 requires baseline and candidate reconstruction rows, true |
| Page 10 comparison mandatory | step 08 with the flag; step 14 requires the Page 10 row |
| Missing inputs cannot produce an accepted run | step 08 exits 1 on any missing input; step 14 fails on a missing, skipped or partial result |
| Original RED evidence preserved | on the Windows workstation, untouched (section C); nothing here edits or replaces it |
| Protected preview checksums unchanged | committed previews still `6696e4fc…4b36` (Page 8) and `e482830e…0089` (Page 9); step 07 guard and step 08 `protected` |

Regression tests (14 new, `tests/test_sprint_2026_12_13.py`): all six inputs pass; each single missing input fails (6);
no Page 9, no Page 10, nothing rendered fail (3); the 7917bde skip behaviour without the flag (kept for local runs);
`main` exits 1 with the flag and 0 without; runner step 08 carries the flag; the step 14 row passes a complete result and
fails a missing report, a skipped result, a failed result, no Page 10, no Page 9 untreated row, no baseline
reconstruction, a candidate not reconstructed, and a missing-input row.

