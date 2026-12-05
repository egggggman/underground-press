# UP-007 press-treatment checkpoint (recoverable; NOT a visual approval)

Status: work paused for the Puzzle Dojo P0. Nothing here is applied to any page. Page One is untouched and is never an input.

## What is here
- `press_treatment.py` - deterministic raster post-process (seeded; same input + profile + seed = same output). Layers kept separate: PAPER (tone grade, vignette flatten, mottle, fibre grain, flecks), INK (black point, soft edge, pinholes only inside heavy solids, density mottle on colour, optional chroma misregistration), ART (photos get grain only; approved ads are restored to original pixels), EDGE (optional faint soil). Profiles: `restrained`, `stronger`.
- `analyze_golden.py` - measures paper colour, grain, mottle, vignette, black level on any page at identical scale (1009 px wide).
- `samples/page2_{current,restrained,stronger}.jpg` - Page 2 calibration samples at 1056 x 1632.

## Golden Image (Page One) measurements, 1009 px wide
paper RGB ~ (206, 181, 146) kraft; grain (high-pass std) ~ 7.2; low-frequency mottle ~ 3.0; edge vs centre luminance 182 / 185 (no vignette); near-black ink (darkest 2% ~ RGB 1-2); heavy display type and colour bars carry paper-coloured pinholes and density mottle; body text stays crisp with a soft edge; no obvious misregistration or edge wear.

Page 2 before treatment: paper ~ (215, 196, 150) yellower; grain 2.9; strong CSS vignette (edge 188 / centre 197); ink floor ~ 10-12.

## Result
`stronger` matches Page One's paper colour (205.7/181.3/146.3) and grain (7.1) numerically. Numerical similarity is **not** visual approval. The first `stronger` pass looked over-cooked (wobbly edges, grey cast); the profile was then softened (less warp/blur, density only on colour inks, mid-frequency grain) and re-measured but has **not** been re-reviewed by eye side by side with Page One. Known caveats: the mottle metric is contaminated by cream box fills; approved ads are deliberately left untreated, so they will look cleaner than the paper until HQ decides.

Next (after functional and editorial acceptance of Puzzle Dojo): eyeball `stronger` vs Page One at identical scale, get editorial acceptance, then apply to Pages 3-10 and finalize the artwork briefs (artwork refinement register and briefs are still owed under UP-007).
