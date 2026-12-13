# AD-P09-01 Seagullotine: patch instructions for the Art Desk

HQ authorized this four-region patch kit on 2026-12-13. You paint four small crops. The assembly script pastes each one onto the untouched original through its official mask, so no pixel outside the four regions can change. The kit itself paints nothing and approves nothing.

## What to paint

Each template is the original artwork cropped at native resolution (1 template pixel = 1 source pixel). Open the TEMPLATE, paint the correction on it, and save it as a patch at exactly the same size.

| Patch file | Size (w x h px) | Template | Paint this |
|---|---|---|---|
| `R1_patch.png` | 214 x 68 | `templates/R1_canal_street_sign_TEMPLATE.png` | Same green sign, same size, colour, wear and lettering style, reading **PORTLAND BELOW**. No other words. |
| `R2_patch.png` | 120 x 170 | `templates/R2_tonys_pizza_poster_TEMPLATE.png` | A pinned, clearly fictional clipped-coupon card with a dashed clip border and the words **CLIP & SAVE** only. No business name, address, price, person, chef or logo. |
| `R3_patch.png` | 111 x 121 | `templates/R3_manhattan_sewer_plaque_face_TEMPLATE.png` | Remove the lettering and put The Underground Press **UP turtle-shell manhole mark** on the dark face, in the plaque's brass-on-dark colours. Reference: `reference/sewer-cap-portland-001.svg`. The riveted rim is outside the mask and stays. |
| `R4_patch.png` | 263 x 280 | `templates/R4_subway_style_map_TEMPLATE.png` | A **fictional Portland utility-tunnel map** in the same red, green and mustard: hand-drawn service passages, pipe runs, junction chambers and manhole circles. No route lines with station dots, no words, numbers, street names or real-city layout. |

Match the surrounding ink, line weight and colour so each patch sits in the existing drawing. Don't add paper texture, grain or a press filter; the newsroom applies one treatment to the whole issue later.

## What counts

- `templates/*_MASK.png`: white = your paint is used, black = ignored. Those are the official PR #39 masks, cropped.
- `templates/*_GUIDE.png` and `enlarged/*_GUIDE_x4.png`: the template with every protected pixel washed in magenta. Anything you paint under the magenta is discarded and the original pixel is kept. R1 and R2 are fully paintable rectangles. In R3, the corners outside the oval (the rivet band) are protected. In R4, the KEEP THE GRID lettering, the feather, hat brim, gull and coffee pot are protected.
- Paint right up to the mask edge. Don't rely on soft edges past it: they are cut off.
- Keep the Mystery Chamber headline and everything else in the panel as it is. You don't touch them, because they aren't in any patch.

## File rules (the script rejects anything else)

- PNG, 8-bit RGB (RGBA is accepted only if fully opaque inside the mask).
- Exactly the size in the table above.
- All four files present, named `R1_patch.png` to `R4_patch.png`, in one folder.

## Assemble and check

From the folder this kit unzips into (Python 3 with Pillow and NumPy):

    python tools/ad_p09_01_patch_kit.py assemble --patches patches --out assembled

- Exit 0 and `"acceptance": "PASS"` mean that the candidate is 1536 x 1024 RGB, the authorized area is 98,372 px, the protected area is 1,474,492 px and 0 protected pixels changed (checked by the official validator `tools/ad_p09_01_correction.py`).
- `all_four_regions_changed` must also be true for a complete correction.
- Exit 2 means a patch was rejected; the message says which file and why. Nothing is assembled then.
- Output: `assembled/source_raster.png` (the candidate), `assembly_report.json`, `validator/diff_report.json` and `diff_map.png`, `evidence/R*_before_after_diff_x3.png` (before, after and changed pixels per region; blue = changed inside the mask) and `SHA256SUMS.txt`.
- The candidate is pixel-identical to the original outside the regions. Its file checksum differs from the original's because the PNG is re-encoded.

Self-test: the templates themselves are valid patches. Copy each `*_TEMPLATE.png` to `patches/R*_patch.png` and assemble: it should PASS with 0 pixels changed anywhere (`evidence/selftest_templates_as_patches_report.json`).

## Deliver

Send the four patch PNGs and the whole `assembled/` folder with `CLAUDE_HANDOFF.md` filled in. A PASS is a pixel check, not art approval: HQ still reviews the art (canon, lettering, legibility), and wiring, press treatment, print and publication remain separate gates.
