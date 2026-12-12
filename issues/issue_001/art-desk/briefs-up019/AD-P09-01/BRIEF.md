# Art Desk commission AD-P09-01: The Seagullotine (Page 9 canonical correction)

Status: ISSUE 001 COMMISSION BRIEF (UP-019). Nothing is commissioned, delivered or approved by this document. The newsroom does not generate or substitute final artwork; the Art Desk owns it.
Scope note: Correction of the approved source raster; Page 9 puzzle geometry is protected.

## 1. Exact placement
- Page 9; slot x, y, w x h = 22, 676, 476 x 248 pt (page 792 x 1224 pt = 11 x 17 in).
- Target pixels: **1536 x 1024** (232 dpi at placement size). Aspect ratio **1.919:1 (476:248)**.
- Mode: exact (replaces the existing raster 1:1). Crop constraints: keep all important detail 24 px inside every edge; deliver at the exact pixel size; add no bleed, frame, paper texture, vignette, grain or ink dropout (the newsroom applies one press treatment to the whole issue afterwards). Seam: seagullotine-panel.svg via templates/puzzle-dojo/styled-v1/build_html.py. Edit the 1536x1024 source at native geometry; the panel clips it; do not distort aspect. Corrections per D-013: three NYC signs, fictional Portland utility-tunnel map, keep 'Mystery Chamber'. Preserve composition and character identity.
- Placement is object-fit cover in the page, so anything outside the safe area may be clipped.

## 2. Current artwork or stand-in
Existing approved source raster (the thing to be corrected). See `existing_stand_in.jpg` (crop of the current page) and `context_page_9_slot_outlined.jpg` (page-context preview, slot outlined in red). These show the slot only; they are not art to trace.

## 3. Accepted article / page copy this art illustrates
HQ decision: preserve the original composition and character identity; correct unsupported New York signage only. Panel copy (unchanged): THE SEAGULLOTINE; quote 'A CROSSING IS JUST TWO ANSWERS AGREEING ON WHERE TO MEET.'; badge 'KEEP YOUR PENCIL SHARP.'; credit '- THE PUZZLE DESK'; desk plate 'PUZZLE EDITOR'; newspaper in hand 'The Underground Press / TUNNEL WORK HALTS / Crews Find Mystery Chamber'; mug 'HOT PIZZA. COLD SODA. GOOD PEOPLE.'

## 4. Brief
Targeted correction of the existing approved raster; do not regenerate or restyle the panel. Coordinates are in the 1536 x 1024 source. (1) Green street sign 'CANAL STREET' (about x 50-275, y 55-110, top left): repaint as an equally sized green sign reading PORTLAND BELOW (the paper's own tagline) in the same lettering style. (2) Wall poster 'Tony's PIZZA / 2 CANAL ST.' (about x 440-560, y 55-225): replace with a pinned, clearly fictional clipped-coupon card, same size and position, text-free except 'CLIP & SAVE' (no business name, no address). (3) Round brass plaque 'MANHATTAN SEWER DIVISION' (about x 595-735, y 50-205): keep the brass plaque, riveted rim and shape; replace the lettering with the paper's 'UP' turtle-shell manhole mark (see sewer-cap-portland-001 for the UP mark). (4) Flag for HQ, not changed unless approved: the subway-style transit-map poster at top left suggests a subway system; propose a neutral hand-drawn tunnel-passage map in the same colours. (5) Flag for HQ: the newspaper headline 'Crews Find Mystery Chamber' asserts an unconfirmed event; propose 'Crews Close Three Passages' only if approved. Everything else (the seagull, hat, tie, pencil, crossword, lamp, coffee pot, mug, desk plate, title block, quote, badge, credit, borders) stays pixel-identical. Deliver the corrected raster as a new file beside the original; the original remains the approved record until HQ swaps it.

## 5. Required visual and canonical details
- preserve composition and character identity
- replace only the unsupported New York signage as specified
- deliver as a NEW file beside the original

## 6. Prohibited changes and content
- regenerating or restyling the panel
- changing the seagull, hat, tie, pencil, crossword, lamp, mug, desk plate, title block, quote, badge, credit or borders
- touching puzzle grids, clues or solving elements
- Never alter approved advertisements, the Golden Image, Page 8-9 puzzle geometry or any approved art outside this slot.
- No New York, Manhattan or Canal Street material; no real businesses, bands, people or trademarks; no rumour depicted as confirmed fact.

## 7. Versioned intake path and approval
- Deliver to `issues/issue_001/art-desk/replacements/AD-P09-01/vNNN/source_raster.png` (v001, v002, ...; earlier versions are never overwritten) with `vNNN/note.md` giving source, tool, date and author, and a one-paragraph list of deliberate choices and assumptions.
- Approval is art-only and checksum-bound: `vNNN/approval.json` must carry commission, version, file, sha256 (matching the delivered file), art_approved true, scope "art-only", approved_by, approved_on. It never implies press-treatment, print or publication approval. A changed file makes the approval stale.
- Gate: identity, dimensions, checksum, source retention, then art-only approval, then wiring on a separate versioned change, then validators and an actual-size proof. Check status with `python tools/art_replacement_intake.py`.

## 8. House style (this brief is self-contained)
The Underground Press is a fictional 1991 Portland, Maine tabloid written by an anonymous neighbourhood newsroom about the city above ('Portland Above') and the tunnels below ('Portland Below'). Tone: warm, dry, neighbourly, slightly mysterious; a mutant-subway-tabloid sensibility that never resolves its rumours. Illustrations must have their own personality: they read as drawn by the paper's resident illustrators and reproduced on the paper's own press, not as generic vintage images with a newspaper filter. Think confident hand-inked line, comic-inspired shapes, bold flat colour with limited halftone or linework shading, deliberate imperfection, strong silhouettes that survive a 1991 press run.
- Palette (anchors, not a limit): ink near-black #171812, press red #8c2118, press green #1f4d36, mustard #d9a441, paper cream #e9d9ab / #f2e6c0. The Golden Image (Page One) is the authority for *reproduction quality* (paper grain, ink wear, edge softness), not for composition. Do NOT bake in paper texture, vignette, grain or ink dropout: the newsroom applies one press treatment to the whole issue afterwards. Deliver clean, full-colour, high-contrast art on a flat or lightly shaded ground.
- NO readable text, logos, brand names, street names, signage, numbers or captions inside the art unless this packet lists them (lettering is set in the page). Use blank shapes or abstract scribble lines where text would be.
- Canon safety: no New York, Manhattan, Canal Street or other real-city signage; no real businesses, bands, people or trademarks; no depiction of the Foot Clan or any rumour as confirmed fact. Faces of real people never. Characters, where used, are original and unnamed unless listed.
- Reference images in this packet show the *existing placeholder* so you can see the slot and the content it must carry. They are inspiration for the subject only, not something to trace or restyle.
- Deliver: PNG, RGB, 300 dpi, exact pixel size below, plus the layered source if available, plus a 1-paragraph note listing every deliberate choice and anything you had to assume. Do not add bleed; keep important detail 24 px inside every edge.
- Acceptance: (1) subject and content match this brief; (2) no forbidden text or symbols; (3) legible at the printed size (470 pt is about 6.5 in); (4) palette sits comfortably with the cream/red/green page; (5) editorial review of the draft before any placement. Never replace approved art in the issue without an explicit decision.
