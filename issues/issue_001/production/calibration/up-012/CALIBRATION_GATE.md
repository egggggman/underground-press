# UP-012A calibration gate: Golden Image vs three Page 2 treatments (FOR EDITORIAL SELECTION)

Status: **stopped for editorial selection. Nothing has been propagated to any other page.** Page One is read-only. Page 2 illustration is the calibration subject as directed.

Images (all at identical 1009 px width): `full_page_comparison.jpg` (Golden | A current | B restrained | C stronger), `detail_paper.jpg`, `detail_typography_body.jpg`, `detail_typography_headline.jpg`, `detail_illustration.jpg`. Regenerate: `python3 templates/newspaper-pages/calibration_gate.py` (deterministic, seed 1991). Full-res treated Page 2 files are in `_generated/` (git-ignored).

## Measurements (templates/newspaper-pages/analyze_golden.py, same estimator on all four)
| | paper RGB | grain (HP s3) | darkest-2% ink RGB | strong-edge grad p99 |
|---|---|---|---|---|
| Golden | 214.9 192.7 162.2 | 5.99 | 0.1 0.0 0.2 | 863 |
| A current | 215.1 196.3 150.0 | 2.85 | 9.7 11.5 9.5 | 743 |
| B restrained | 218.7 197.7 160.4 | 5.51 | 6.3 7.8 6.6 | 733 |
| C stronger | 221.2 198.8 166.3 | 7.77 | 5.4 4.7 3.6 | 714 |

Distance to Golden: paper colour A 12.7, **B 6.6**, C 9.6 (C overshoots blue, i.e. greyer/cooler); grain A -3.1, **B -0.5**, C +1.8; ink black floor A 10, B 6.5, **C 4.6** (Golden 0). None restores the Golden's crisp edge gradient.
**Measurement caveat:** the analyzer's paper mask also catches cream panel fills, and a margin-strip / ink-free-patch cross-check gave different absolute values (and a lower Golden grain than the other estimators). Rankings agree; absolute numbers should not be quoted as approval evidence. Numerical closeness is not visual approval.

## Visual evidence
- Paper: Golden is lighter, creamier, with soft warm blotches and fine grain. A is flat and yellow. B is finest and nearest in warmth. C reads coarse, grey-green and speckled.
- Headline type: Golden's black display type is solid with only slight edge wear. Both B and C put visible speckle inside the black and red; C's is heavy. This is the main departure from Golden in all treatments.
- Illustration: the fog plate is low-key; none of the treatments changes it materially (plates get grain only). It differs from Golden art mostly in saturation and contrast, which is an art issue, not a texture issue.

## Recommendation
Adopt **B restrained** as the base treatment, with two follow-up tweaks to be reviewed before propagation: (1) lift paper luminance about 3-4 points and warm it slightly toward Golden's cream; (2) reduce ink dropout on large display type so heavy black stays solid as on Page One. Reject C (coarse, cooler, over-speckled). Do not keep A (flat, yellow).
Awaiting editorial selection: A / B / B with tweaks / other.

## UP-013 addendum: Revised B (`restrained_b2`) candidate
Same as B plus a tone trim and display-black pinholes reduced to 25% (`press_treatment.py`, profile `restrained_b2`). Panel 4 of every comparison image. Measured with the same estimator: paper 215.4 / 193.6 / 162.2 against Golden 214.9 / 192.7 / 162.2 (B was 218.7 / 197.7 / 160.4); grain 5.42 against Golden 5.99 (B 5.51); ink floor 6.2 / 7.6 / 6.8 (B 6.3 / 7.8 / 6.6, unchanged). The earlier note to 'lift' the paper was wrong by the numbers: B overshoots R and G and lacks blue, so the trim lowers R/G and raises B. Visually the black display type is slightly cleaner; ink edge sharpness (Golden edge gradient 863 vs 745) is not recovered by any variant. Still a candidate: **no selection made, nothing propagated**; Page 2 only.
