# UP-015A transfer validation

Source commit `6bcc42d8d8c5ced1f82a8afc06935333a2435e5d` (puzzle-dojo/up-011-styled-spread). Method: each page master HTML is read back from Chromium's layout engine (no tracing, no OCR); the resulting live-text SVG is re-rendered in Chromium at 2112x3264 px and compared with the same HTML rendered without the paper-grain overlay (and, for Pages 8-9, BG x INK composite). Text integrity compares every rendered text node of the HTML with the SVG's `<text>` elements (whitespace-insensitive, character exact).

| Page | Department | Text intact | Live text elements (+ in inline art) | Blurred 4x mean abs diff (0-255) | % area diff >40 | Dimensions 792x1224 pt | Protected layers |
|---|---|---|---|---|---|---|---|
| 3 | Crime & Neighborhood Watch | YES | 129 (+23) | 5.96 | 2.43 | OK | 0 groups / 0 data-pz |
| 4 | Editorial & Opinion | YES | 101 (+0) | 5.69 | 2.4 | OK | 0 groups / 0 data-pz |
| 5 | Arts, Music & Entertainment | YES | 96 (+0) | 4.95 | 1.53 | OK | 0 groups / 0 data-pz |
| 6 | Business & Neighborhood Life | YES | 78 (+0) | 5.41 | 1.57 | OK | 0 groups / 0 data-pz |
| 7 | Community & Classifieds | YES | 116 (+6) | 5.57 | 1.72 | OK | 0 groups / 0 data-pz |
| 8 | Puzzle Dojo (styled) | YES | 393 (+22) | 5.61 | 1.71 | OK | 78 groups / 500 data-pz |
| 9 | Puzzle Dojo (styled) | YES | 31 (+31) | 5.6 | 1.25 | OK | 0 groups / 0 data-pz |
| 10 | Back Page | YES | 99 (+6) | 4.65 | 1.59 | OK | 0 groups / 0 data-pz |

Page 8 protected identification: per-kind `data-pz` counts in the SVG equal the 500 regions measured by render_layers.py: **MATCH**.

## How to read the numbers
Residual difference is anti-aliasing (SVG text and HTML text rasterise slightly differently), sub-pixel glyph positioning, and CSS effects reproduced approximately (see LIMITATIONS). Panels with the largest differences are listed in each page's `validation/proof__svg_export__difference.jpg`. These images are comparison aids; they are not print approvals.

## Representative-page test (before the package was produced)
Page 3 (Crime & Neighborhood Watch) was exported and validated first. It exposed four defects that were fixed before any other page was produced: (1) the paper-grain overlay rendered as large blotches when emitted as an SVG pattern (now excluded from the editable layers and shipped as a separate tile); (2) the first-letter drop cap was exported with the paragraph font (now exported with its own style); (3) hyphenated line breaks produced a glyph with a rectangle spanning two lines (now handled; the hyphen glyph is exported as a non-copy effect element); (4) whitespace between inline runs shifted bold run-in heads (x now taken from the first visible glyph). After the fix Page 3's text matched the HTML character for character.

## Puzzle validators
Logs of `validate_puzzle_styled.py`, `validate_puzzle_original.py`, `validate_puzzle_functional.py` and `validate_puzzle_dojo.py` run for this package are in `Puzzle_Dojo_Protection/validation_results/`.
