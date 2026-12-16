# F2 Diagnostic Disposition: response (2026-12-16)

Directive: `directives/HQ_F2_DIAGNOSTIC_DISPOSITION_2026-12-16.md`. Controlling checkpoint of the failed run: `dedfb71`.
Evidence used: the Windows F2 probe output (`issues/issue_001/windows-evidence/f2_dedfb71_red/` (moved there unchanged on 2026-12-17), unzipped unchanged, MANIFEST.sha256) and the
committed, approved Linux Page 8 styled preview. No rendering, no OCR and no change to the Windows checkout happened here.

## 1. Root-cause determination

**The lettering is sound. The glyphs touch the label's bottom border but are not clipped. F2 fails because its crop is
the text element's box, which reaches past the label into the dark panel; the validator turns that strip into a solid
black bar fused to the baselines, and tesseract misreads glyphs next to it.**

Measured on the Windows raster (2.667 px per pt), all five labels, relative to the tag's element box top `y`:

| Feature | Position | Note |
|---|---|---|
| Label top border | y - 1.4 pt | 12 pt label from y - 1.4 to y + 10.6 |
| Cream above the capitals | about 2.6 to 3.0 pt | |
| Capitals | y + 2.4 to y + 9.9 pt (20 px = 7.5 pt) | Bebas Neue cap height at 10.5 pt is 7.35 pt: full height present |
| Cream below the baseline | 0 px | glyph bottoms sit on the border's inner edge |
| Label bottom border | y + 9.9 to y + 10.6 pt | |
| Element box bottom (F2 crop bottom) | y + 13.5 pt | 2.9 pt of dark panel below the border |

- **Clipped?** No. Flat-bottomed glyphs (1, W, R, D, T, E, ...) end exactly at the border. Round glyphs (O, S, 6, C, G)
  overshoot by 10 font units = 0.1 pt = 0.28 px, which the label's `overflow:hidden` can hide; that is below one pixel.
- **Touching?** Yes, on every label: about 3 pt of cream above the capitals and none below.
- **Platform regression?** No. The approved Linux render (`styled-v1/issue_001_page_8_puzzle_dojo_styled.preview.jpg`,
  1.333 px per pt) shows the same placement: 3 cream rows, 10 ink rows, then the border, on all five labels.
- **Why it sits low:** `.bx .hd small` is a 12 pt border-box label with a 1 pt border, 2 pt bottom padding and
  `line-height:12pt`, so its content box is 8 pt tall while the line box (Bebas 10.5 pt in a Bangers 16 pt strut) is
  taller. The line overflows into the bottom padding and the baseline lands on the padding edge. This is how styled-v1
  was built and approved (UP-016C); nothing in the Windows run moved it.
- **Why the OCR crop goes wrong:** F2 crops each tag's element box (`data-pz="hdr-tag"`, 13.5 pt tall on Windows). Its
  bottom 9 or 10 of 36 rows (about 28% at crop 0) are the label border and the dark panel. After greyscale and
  autocontrast that strip is a solid black bar touching every glyph bottom (see the comparison sheets). Thin isolated
  glyphs merge into it: the lone "1" is dropped in every crop, "16" becomes S/AS/bb/Ab/oS, and the first letter of other
  labels is degraded (the crossword's T is dropped although it is visibly present).
- **Why Linux passed 38/38 at UP-016C and Windows did not (inference, not verified here):** the facts give the element
  box as 13.5 pt = 18 px, which matches DirectWrite's use of Bebas Neue's usWin metrics (950 + 350 units: 13 + 5 px at
  14 px). On Linux Chromium uses hhea (900 + 300: 13 + 4 px = 12.75 pt). So the Windows box is about 0.4 pt lower at
  both ends: less cream above the capitals and about 1.1 pt more dark bar below them. Chromium cannot run here, so this
  stays an inference from the font tables and the facts.

Encoding (from the read-only diagnosis, unchanged): `Â·` is the runner's PowerShell reading the UTF-8 log as ANSI; F2
strips every character outside A-Z and 0-9 before scoring, so the middle dot never affects the score.

## 2. Correction (OCR preprocessing only; no visual change)

Because no visual defect is established, no spacing correction is proposed and no historical output changes. HQ may
still judge the zero bottom clearance worth a versioned typographic change for print; that would change approved
Page 8 and 9 output, so it is left for an explicit HQ decision.

`tools/validate_puzzle_styled.py`:

- New `f2_label_interior(c)`: on the native-scale greyscale crop, rows that are at least 60% dark (grey < 90) **and**
  contiguous with the crop's top or bottom edge are painted paper-white. A run longer than 40% of the crop, or one that
  would reach past the middle, leaves the crop unchanged.
- New `F2_CROPS` (the same six crops, unchanged) and `f2_crop(...)`: crop, label-interior step, then the existing
  upscale, autocontrast (cutoff 2) and 25 px white border.
- F2 now calls `f2_crop` for each of the six crops. The 0.9 SequenceMatcher threshold, the I/1 L/1 G/6 O/0 S/5 folds,
  the normalisation, tesseract `--psm 7` and the best-of-six rule are unchanged; no character substitution is added.
- The check's name now says "label-interior crops".

Measured on all 30 Windows F2 inputs (5 labels x 6 crops): 7 to 10 bottom rows painted per crop, all at least 0.805
dark; every kept row is byte-identical and the darkest kept row is 0.517 dark; no top rows painted. See
`evidence/f2_label_interior/f2_label_interior_comparison.json`.

## 3. Comparisons (actual size and magnified)

`evidence/f2_label_interior/F2_comparison_actual_size.png` and `F2_comparison_magnified_4x.png`: per label, the
rendered label from the Windows run, the current F2 input (crop 0) and the label-interior F2 input (crop 0). The
per-label crop 0 images are beside them. The current inputs are rebuilt from the Windows 1:1 crops and are
byte-identical to the 30 inputs the Windows probe saved, so the proposed inputs are exactly what Windows F2 will see.

## 4. Focused F2 results for all five labels

| Label | Current F2 on Windows (dedfb71) | Proposed |
|---|---|---|
| THE UNDERGROUND CROSSWORD | PASS 0.978 (T dropped in every crop) | pending the focused Windows run |
| ACROSS · DOWN | PASS 1.000 | pending |
| ONE SOLUTION · NO GUESSING | PASS 0.952 | pending |
| 16 WORDS · 1 SECRET | **FAIL 0.846** | pending |
| CAESAR · SHIFT 3 | PASS 0.917 | pending |

Tesseract is not available in this environment, so the proposed scores need one focused, read-only run on the Windows
workstation: `f2-ocr/focus_f2_label_interior.py` (package `Issue001_F2_focus_probe_<commit>.zip`). It reads the existing
dedfb71 raster in `C:\up-pr48b`, never renders or writes inside the clone, OCRs current and proposed inputs for all five
labels and all six crops with F2's own scoring, and records `git status` before and after inside its output folder.
GREEN means the proposed F2 passes 5 of 5 and the clone's status is unchanged.

Recorded for HQ: the unchanged 0.9 rule tolerates up to two dropped characters in this 14-character tag
(`16 WORDS SECRET` 0.963, `6 WORDS SECRET` 0.923); the Windows read `SWORDS SECRET` (three errors) scores 0.846.

## 5. Regression evidence

- `tests/test_f2_label_interior.py`, 17 tests: RED evidence preserved byte for byte (45 files); the 30 current inputs
  rebuild byte-identical to Windows; the label-interior step paints only border and panel rows and removes the dark bar
  from every input; clean, all-dark, over-limit and heavy-lettering cases are left alone; threshold, folds and crops
  unchanged; the six Windows misreads and a W/VV read still fail at 0.9.
- Deliberate failures (`evidence/F2_LABEL_INTERIOR_MUTATIONS.txt`): the dedfb71 validator fails 8 tests; a 0.45 dark
  limit, no 40% edge limit, a 0.85 threshold, an extra W fold, a seventh crop and an F2 that bypasses the step each fail
  at least one test; the proposed validator passes 17 of 17.
- Full suite: 141 passed, 1 failed (`test_rpr003_portability`, needs Chromium, as on every earlier checkpoint). Sprint
  checks (no flag), repository validation and the protected-file check pass; committed Page 8 and 9 previews unchanged.

## 6. Exact changed paths

- `tools/validate_puzzle_styled.py` (F2 only)
- `tests/test_f2_label_interior.py` (new)
- `issues/issue_001/production/sprint-2026-12-13/directives/HQ_WINDOWS_PROOF_DEFECT_003_F2_2026-12-16.md` (verbatim)
- `issues/issue_001/production/sprint-2026-12-13/directives/HQ_F2_DIAGNOSTIC_DISPOSITION_2026-12-16.md` (verbatim)
- `issues/issue_001/windows-evidence/f2_dedfb71_red/` (moved there unchanged on 2026-12-17) (Windows RED evidence, unchanged, with MANIFEST.sha256)
- `issues/issue_001/production/sprint-2026-12-13/evidence/f2_label_interior/` (comparisons, per-crop measurements, the script that made them)
- `issues/issue_001/production/sprint-2026-12-13/evidence/F2_LABEL_INTERIOR_MUTATIONS.txt`
- `issues/issue_001/production/sprint-2026-12-13/f2-ocr/` (this response, the read-only diagnosis and its probe, the focused probe)

Not changed: puzzle data, build_html.py and all styled-v1 CSS, artwork, solving geometry, historical outputs, the
Windows runner and the integrity check.

## 7. Evidence limitation

The first probe's instructions wrote the before and after `git status` snapshots to the root of C:\ (C:\up-f2-git-before.txt
and C:\up-f2-git-after.txt). Those writes failed, most likely because writing files directly in C:\ needs administrator
rights (inference). Only the later snapshot `up-f2-git-current.txt` exists, so the original before/after comparison was
not completed. The focused probe records both snapshots itself, inside its own output folder.

The current snapshot shows two modified tracked files: `pages-5-10/issue_001_page_10_back_page.fit.json` and
`.preview.jpg`. Runner step 06 (`build_pages_5_10.py 10`) writes them by design; they are not on the protected list.
Recorded as an observation for HQ, outside this authorization; nothing was changed.
