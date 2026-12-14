# AD-P09-01 The Seagullotine: canonical correction package (Page 9)

Status: **CORRECTION PACKAGE ONLY.** Nothing here is artwork, and nothing is approved. The UP-019 brief says the newsroom does not generate or substitute final artwork; the Art Desk owns the correction. This package gives the Art Desk the exact edit regions and gives the newsroom a pixel-exact check of whatever comes back.

Authority: HQ Issue 001 closure directive, 2026-12-12 ("Page 09 decision"); D-013 in `docs/DECISIONS.md`; brief `issues/issue_001/art-desk/briefs-up019/AD-P09-01/BRIEF.md` (governs where it differs from the older packet).

## Original (do not modify)

| | |
|---|---|
| Path | `issues/issue_001/assets/puzzle-dojo/art/seagullotine-issue-001.png` |
| SHA-256 | `ffedc48bf4eae625daf1df85edefd2fc87a31b9129750f2c72c9772e98773759` |
| Size / mode | 1536 x 1024, RGB |
| Identical copies | `art-desk/packets/p09_05.source_raster_1536x1024.png`, `art-desk/transfer/AD-P09-01/source_raster_1536x1024.png` |

## The four authorized regions

Coordinates are source pixels (origin top left). Rectangles are `[x0, y0, x1, y1)` with the end exclusive. The mask PNGs in `masks/` are the exact authority: white = may change, black = must stay pixel-identical. `masks/all_regions.png` is their union (98,372 px, 6.25% of the image; per region R1 14,552, R2 20,400, R3 10,531, R4 52,889, as in `manifest.json`).

| ID | Now | Change to | Geometry | Mask |
|---|---|---|---|---|
| R1 | Green street sign CANAL STREET | Same green sign, size, wear and lettering style, reading **PORTLAND BELOW** | rect [51, 51, 265, 119) | `masks/R1_canal_street_sign.png` |
| R2 | Poster "Tony's PIZZA" with chef, footer "2 CANAL ST." | Pinned, clearly fictional clipped-coupon card, same size and place, dashed clip border, text **CLIP & SAVE** only (no business, address, price, person or logo) | rect [439, 54, 559, 224) | `masks/R2_tonys_pizza_poster.png` |
| R3 | Plaque face lettered MANHATTAN SEWER DIVISION | Lettering removed; the paper's **UP turtle-shell manhole mark** on the dark face in the plaque's brass-on-dark colours (reference `issues/issue_001/assets/puzzle-dojo/art/sewer-cap-portland-001.svg`, sha256 `1c7ef3a3…6cff92`). Riveted rim and outline are outside the mask and stay. | ellipse in bbox [613, 72, 724, 193) | `masks/R3_manhattan_sewer_plaque_face.png` |
| R4 | Subway-style transit map (route lines, station dots, hub) | **Fictional Portland utility-tunnel map** in the same red, green and mustard: hand-drawn service passages, pipe runs, junction chambers and manhole circles. No words, numbers, street names or real-city layout. | polygon, bbox [38, 119, 301, 399); points in `regions.json` | `masks/R4_subway_style_map.png` |

Previews (review only, not art): `previews/regions_overlay.jpg` (whole panel, regions outlined) and `previews/R*_x3.png` (each region at 3x, outside dimmed). The repository ignores `previews/` folders, so run `python tools/ad_p09_01_correction.py build` to make them; the Art Desk zip includes them.

## Must not change (outside every mask)

- The newspaper in hand, including **"Crews Find Mystery Chamber"** (HQ: retain the Mystery Chamber headline).
- "KEEP THE GRID / CROSSINGS COUNT" on the map poster and the "SEWER WORK SLOWS TRAFFIC" clipping (not in HQ's authorized list).
- The seagull, hat, feather, tie, jacket, pencil, crossword, lamp, coffee pot, mug, eraser, shavings, desk plate, papers, title block, quote, badge, credit and borders.
- No regeneration and no wholesale restyle.

Edges: anti-aliasing, brush spill or texture that crosses a mask edge fails the check. The safest last step is to composite the edited layer onto the original through `masks/all_regions.png` as a hard mask, so every pixel outside it comes from the original file.

Known edge cases at the mask boundary (left as they are, because the pixels belong to protected elements):
- A few pixels of the old red map line remain where it passes behind the hat brim near (240-252, 290-297) and just above the coffee-pot lid near (72-89, 369-371); they read as a line going behind the object.
- The top few pixels of the old red line under "CROSSINGS COUNT" (about x 129, y 157-161) stay.

## Delivery and check

1. Art Desk delivers `issues/issue_001/art-desk/replacements/AD-P09-01/v001/source_raster.png` (1536 x 1024 RGB, a NEW file; the original stays as the approved record), with `v001/note.md` (source, tool, date, author, deliberate choices) and the package's `CLAUDE_HANDOFF.md`.
2. Newsroom runs `python tools/ad_p09_01_correction.py verify issues/issue_001/art-desk/replacements/AD-P09-01/v001/source_raster.png --out <dir>`. PASS means no pixel outside R1-R4 changed; the report also says which regions changed and where (`diff_report.json`, `diff_map.png`: blue = changed inside a region, red = changed outside).
3. `python tools/art_replacement_intake.py` for identity, dimensions and checksum.
4. HQ art-only approval (`v001/approval.json`, checksum-bound). Wiring, validators and the actual-size proof are separate later gates. A PASS diff is not art approval.

Evidence: `evidence/baseline_original_vs_itself.json` (the check run on the original: PASS, 0 pixels changed, no region corrected yet). Tests: `tests/test_ad_p09_01_correction.py` (mask reproducibility, disjoint regions, protected points outside the masks, inside-only edit passes, a one-pixel outside edit fails, wrong size fails).

Rebuild masks and previews from `regions.json`: `python tools/ad_p09_01_correction.py build` (also rewrites `manifest.json` with mask checksums).
