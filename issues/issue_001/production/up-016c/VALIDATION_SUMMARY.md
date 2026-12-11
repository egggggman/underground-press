# UP-016C validation summary

Foundation: UP-016B `8aabffcc1bcf27bcf37735d4772434886be33dc9`. Logs: `validation/*.log`.

## Change applied
`templates/puzzle-dojo/styled-v1/build_decor_up016c.py` derives four overlay components (`templates/puzzle-dojo/styled-v1/components/{masthead,footer}-p{8,9}.svg`) from the committed golden-skin components with one asserted substitution each; `build_html.comp()` prefers the overlay. golden-skin components, the original/functional masters and every earlier proof are unchanged.
| ID | Change | Result |
|---|---|---|
| D2 | lower (0.8 pt, y=49.5) masthead rule stroke `#171812` → `#8C2118` | applied, Pages 8 and 9 |
| D3 | 748×30 footer strip fill `#171812` → `#143F2C` | applied, Pages 8 and 9 |
Untouched: 2.4 pt upper rule `#171812`, 30×30 red corner squares `#8c2118`, all dimensions, text, geometry.

## Validators (all run on the integrated output)
| Check | Result |
|---|---|
| validate_puzzle_original | 39/39 |
| validate_puzzle_functional | 67/67 |
| validate_puzzle_styled | 38/38 |
| validate_puzzle_dojo (protected zones/assets) | passed: 19 zones, 19 linked assets, 5 immutable sources |
| verify_ads_integration | passed: 0 non-identical `img` placements on Pages 5–7 and 10; Page 9 slot rasters byte-identical |
| validate_pages_5_10_content / page_4_selection / editorial_inventory / validate_repo | passed |
| pytest | 31 passed |

## Pixel evidence (new render vs the pre-change render of the same pages, saved before the build)
- Protected solving-ink layer (`pN.ink.png`, 2112×3264): **0 pixels differ** on Page 8 and Page 9.
- Clean background layer (`pN.bg.png`): differences only in two bands, y≈70.9–71.2 pt (the thin rule) and y≈1172–1202 pt (the footer strip), x 21.75–769.9 pt. Nothing else changed.
- Page 9 approved ad slots (22/102/476/280 and 510/676/260/248 pt) in the final composite: **0 pixels differ**.
- Pages 1–7 and 10: byte-identical to the UP-015 baseline except the UP-016A edits to Pages 2 and 6 (SHA-256 comparison in `CHANGE_REPORT_UP016C.md`).

## Known behaviour: press grain re-rolls
`press_treatment.treat()` draws a content-dependent number of random samples before generating its grain fields, so any change to the clean layer re-rolls grain over the entire treated page. The press-treated composite of Pages 8–9 therefore differs from the previous composite as noise (16-px block means: Page 8 mean 2.1/255, Page 9 mean 4.4/255 outside the decor bands; the treatment is deterministic for identical input). Structure, ink and ads are unchanged. This is a property of the provisional B2/"stronger" treatment, which was not altered; it is one more reason treatment values stay provisional until the paper/ink calibration.

## Not validated
Visual and print approval, human playtest, physical proof, publication approval.

Note: the regenerated Page 9 HTML also picks up two shared-CSS lines changed by UP-012A for Page 8's header-tag pills (the tracked Page 9 HTML predated them). No Page 9 element uses them; the ink layer and background render identically outside the two decor bands (above). Change report with page-by-page SHA-256 comparison: `../up-016/CHANGE_REPORT_UP016C.md`.
