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
