# Known Figma import limitations

- **Text lines, not paragraphs.** Each wrapped line is its own `<text>` at the browser's exact position (this is what keeps the layout identical). Figma will import each line as a separate text layer; to re-flow a paragraph, merge lines using `copy/page_NN_copy_reading_order.txt` (no hyphens are stored; display hyphens appear as separate `data-effect="hyphenation-glyph"` layers that should be deleted after re-flowing).
- **Justified text.** Justified lines carry `textLength`, which Figma ignores; lines may look slightly narrower until re-justified. Figma has no `hyphens: auto`.
- **Effects approximated.** Box-shadows become offset blurred rectangles (`data-effect="box-shadow"`); text shadows become a duplicate hard-shadow text layer (blur not reproduced); inset shadows (`inset box-shadow` on the red/green/black boxes) are NOT reproduced; mix-blend-mode multiply is kept as a style attribute and may be dropped on import.
- **Paper grain** (feTurbulence noise tile) is excluded from the editable layers (an SVG pattern with a filtered tile rendered incorrectly). The tile is supplied separately.
- **Fonts** are named, not embedded. If a font is missing, Figma substitutes.
- **Embedded raster ads** (Pages 5, 6, 7, 10) enlarge those SVGs to 6-17 MB; Page 9 embeds large component SVGs (ad slots) and is about 16 MB.
- **Nested SVG art** keeps its internal structure but Figma may flatten some filters/blend modes.
- **Rotated elements** (notes, stamps, titles) are exported with SVG transforms; Figma converts them to rotated layers.
- **Not pixel-identical.** Text anti-aliasing differs between HTML and SVG rendering; see VALIDATION_RESULTS.md for measured differences.
- **No automatic grouping into columns.** Column widths, gutters and grids are provided as data in `layout/page_NN_grid_margins.json` (the pages are absolutely positioned; no CSS margins exist).
- If a faithful editable import is not acceptable for an element class, the component-level transfer (standalone illustration SVGs, component SVGs, text-line CSVs, layout JSON) is also provided.
