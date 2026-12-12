# AD-P03-01 Three Corridors: v003 shadow-correction package (Page 3)

Status: **CORRECTION PACKAGE ONLY.** Nothing here is artwork, and nothing is approved. The UP-019 brief says the newsroom does not generate or substitute final artwork; the Art Desk makes the correction. This package gives the Art Desk the exact edit region and gives the newsroom a pixel-exact check of what comes back.

Authority: HQ AD-P03-01 v002 intake review, 2026-12-12 (recorded in `replacements/AD-P03-01/v002/hq_review.md`): technical intake accepted, art acceptance withheld, v003 authorized for the countable silhouettes in the central panel only.

## Base file (do not modify)

| | |
|---|---|
| Path | `issues/issue_001/art-desk/replacements/AD-P03-01/v002/art.png` |
| SHA-256 | `a944ffb6b47b89a5d0e09654606e25a92178ef48aeb48b377b8d22e01485818f` |
| Size / mode | 1958 x 1250, RGB, 300 dpi |
| Working source | `v002/source.png` 1570 x 1002, sha256 `2697b845…12e8439b7`; art.png is its PIL Lanczos resize |

## The one authorized region: R1, central shadow group

Polygon in art pixels (points in `regions.json`), bbox x 708 to 1321, y 215 to 773; 229,070 px, 9.4 percent of the image. Mask: `masks/R1_central_shadow_group.png` (white = may change, black = must stay pixel-identical).

It covers the lit wall under the green lamp with all five heads and the upper bodies. It stops about 35 px below the lamp shade, under the pipes, about 10 px short of the railing and its end cap, and about 12 px above the red line.

**Intent, in plain words:** turn the five countable shadow people into overlapping shadows, distorted reflections and uncertain movement. Someone looking at it should not be able to say how many people cast them: no separate heads, hats or shoulders to tally. Keep the same yellow light cone, green wall, bricks, palette and hatching, and let the new shadows meet the untouched shadow edges at the railing and below the red line. No faces, no figures standing in front of the wall, no text or numbers.

## Must not change (outside the mask)

The green lamp and shade, the pipes, the brass railing with its cap and posts, the red evidence line and all three rings, the stairs, the shadow continuation below the red line and behind the railing, the waterfront scene, the delivery passage, the cream perimeter and gutters, and the caption area (y 995 and below). No regeneration and no restyle.

Edges: brush spill or texture that crosses the mask edge fails the check. The safest last step is to composite the edited layer onto v002 `art.png` through `masks/R1_central_shadow_group.png` as a hard mask.

Working at source scale instead: use `masks/R1_source_scale_1570x1002.png` (R1 shrunk by 6 px). An edit only inside it, resized with the same PIL Lanczos resize to 1958 x 1250, changes nothing outside R1 (tested). The art-scale check below is the authority either way.

## Delivery and check

1. Art Desk delivers a NEW `replacements/AD-P03-01/v003/art.png` (1958 x 1250 RGB, 300 dpi), its working `source.png`, `note.md` (source, tool, date, author, choices) and `SHA256SUMS.txt`. v001 evidence and v002 stay as they are.
2. Newsroom runs `python tools/ad_p03_01_correction.py verify issues/issue_001/art-desk/replacements/AD-P03-01/v003/art.png --out <dir>`. PASS means no pixel outside R1 changed; the report also says how much of R1 changed (`diff_report.json`, `diff_map.png`: blue = changed inside R1, red = changed outside).
3. `python tools/art_replacement_intake.py` for identity, dimensions and checksum.
4. HQ editorial review (no countable people) and art-only approval (`v003/approval.json`, checksum-bound). Wiring, validators and the actual-size proof (including the latch scratch) are separate later gates. A PASS diff is not art approval.

Previews (review only, not art; rebuilt by `build`, kept out of git): `previews/regions_overlay.jpg`, `previews/R1_central_shadow_group_outlined.png`, `previews/R1_central_shadow_group_v002_x2.png`.

Evidence: `evidence/baseline_v002_vs_itself.json` (v002 checked against itself: PASS, 0 pixels changed, R1 not yet corrected). Tests: `tests/test_ad_p03_01_correction.py`.

Rebuild masks and previews from `regions.json`: `python tools/ad_p03_01_correction.py build` (also rewrites `manifest.json`).
