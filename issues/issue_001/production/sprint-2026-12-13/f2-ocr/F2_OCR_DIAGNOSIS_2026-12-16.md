# Step 11 F2 OCR failure at PR #48 `dedfb71`: read-only diagnosis (2026-12-16)

HQ directive: "Windows Proof Defect 003" (Nick, 2026-12-16T17:46Z), read-only diagnosis. Nothing in the repository was
changed and nothing was committed. Windows evidence (C:\up-pr48b, its run folder, the step 11 logs) stays as it is.

## Finding 1: the "Â·" is a display artefact and cannot cause the failure

| Layer | What happens | Evidence |
|---|---|---|
| Source text | `16 WORDS · 1 SECRET`, U+00B7 middle dot, UTF-8 `C2 B7` | `templates/puzzle-dojo/styled-v1/build_html.py:238`; the Bebas Neue subset has a U+00B7 glyph |
| Tesseract output | UTF-8 on stdout | read by F2 through `subprocess.run(..., text=True)` |
| Python decoding | UTF-8, because the runner sets `PYTHONUTF8=1` | `render_issue001.ps1` line 21 |
| F2 normalisation | `re.sub(r"[^A-Z0-9]", "", t.upper())` drops every character that is not A–Z or 0–9 from both strings before scoring | `tools/validate_puzzle_styled.py:264` |
| Console and log display | Python writes the `.out.log` in UTF-8 with no BOM; the runner shows it with `Get-Content`, which in Windows PowerShell 5.1 reads such a file as ANSI (cp1252), so `C2 B7` displays as `Â·` | `render_issue001.ps1` `Invoke-Step` |

The middle dot is stripped before the similarity is computed. Even if the mojibake `Â·` reached F2, it would normalise
to the same string and score 1.000. The other four header tags passed F2 on Windows, and three of them print the
same middle dot (`ACROSS · DOWN`, `ONE SOLUTION · NO GUESSING`, `CAESAR · SHIFT 3`).

## Finding 2: the failure is a letter or digit read, not the dot

Expected after F2's normalisation and confusable fold: `16W0RD515ECRET` (14 characters). F2 needs a similarity
>= 0.9 in at least one of six crops. Worked scores (Python `difflib`, F2's own rule):

| Read | Score | F2 |
|---|---|---|
| exact, or the dot read as `+`, `.`, `o`, `e` or `Â·` | 0.966–1.000 | pass |
| one letter wrong (`SECRFT`) | 0.929 | pass |
| one `1` dropped | 0.963 | pass |
| `W` read as `VV` | **0.897** | fail |
| two letters wrong | 0.857 | fail |

So all six crops must have read this tag with two character errors or more, or with the single `W` → `VV` split that
letter-spaced display capitals commonly produce. Which of these happened is not in the step 11 log: F2 prints only the
failing tag, not what tesseract read or the scores.

## Finding 3: what is the same as the last full pass, and what is not

- `validate_puzzle_styled.py` passed 38/38 on Linux at UP-016C (`3132c11`, `up-016c/validation/validate_puzzle_styled.log`).
- Since then the validator is unchanged, and `build_html.py` changed only its image paths (RPR-003). The tag's text,
  font (Bebas Neue 10.5 pt, 1.2 pt letter spacing), box and CSS are unchanged.
- What differs on Windows: Chromium's text rasterisation of that tag, and tesseract 5.5.3.20260724 (the Linux version
  used for UP-016C is not recorded in the repository).
- This is the first time step 11 has run on Windows (earlier runs stopped at 05a and 08).

## What could not be checked here

Exact OCR output, scores, crops and the rendered tag's legibility need the Windows render and tesseract. This
environment has neither the Windows Page 8 raster nor authorization to run tesseract.

## Recommendation (smallest, evidence first)

1. **No code change yet.** Run the read-only probe `diagnose_f2_ocr.py` once in `C:\up-pr48b`. It repeats F2 exactly
   (same crops, preprocessing, normalisation and 0.9 rule; it stops with a warning if F2's code differs) on the Page 8
   raster step 07 already wrote, and records for all five tags and all six crops: the crop image, tesseract's raw output
   bytes, their UTF-8 and text-mode decodings, the normalised strings, the score and the exact character edits. It
   never rebuilds, renders or writes inside the clone.
2. Then one decision, from that evidence:
   - **Glyphs clean and complete, and the edits are one known display-caps confusable** (for example `W` → `VV`):
     a validation defect. The smallest correction is to add that one confusable to F2's existing fold (the same
     mechanism as I/1, G/6, O/0, S/5), with a regression test, threshold 0.9 and all six crops unchanged, F2 not skipped.
     Needs HQ authorization.
   - **Glyphs clipped, broken or blurred in the crops** (for example cut by the tag box's 12 pt `overflow:hidden`):
     a genuine visual defect. No validator change; report to HQ with the crops.
   - **Raw bytes not UTF-8, or text-mode decoding differs from UTF-8**: an encoding defect (not expected; Finding 1).
3. Optional, display only: the runner could read logs with `Get-Content -Encoding UTF8` so the console shows `·`. It
   changes no result. Not proposed for this checkpoint unless HQ wants it.
