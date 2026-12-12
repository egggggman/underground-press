# Art Desk commission AD-P10-01: Portland Harbor No. 002 (Page 10 collectible)

Status: ISSUE 001 COMMISSION BRIEF (UP-019). Nothing is commissioned, delivered or approved by this document. The newsroom does not generate or substitute final artwork; the Art Desk owns it.


## 1. Exact placement
- Page 10; slot x, y, w x h = 19.5, 283.5, 289 x 303 pt (page 792 x 1224 pt = 11 x 17 in).
- Target pixels: **1204 x 1262** (300 dpi at placement size). Aspect ratio **0.954:1 (289:303)**.
- Mode: alpha (transparent cap disc inside the collector frame). Crop constraints: keep all important detail 24 px inside every edge; deliver at the exact pixel size; add no bleed, frame, paper texture, vignette, grain or ink dropout (the newsroom applies one press treatment to the whole issue afterwards). Seam: collector frame in templates/newspaper-pages/press_pages_5_10.py. Continuous No. 002 PORTLAND; transparent cut-out cap about 215 pt inside the frame; fictional maritime/municipal-inspired; No. 001 unchanged; frame text unchanged. NUMBERING UNDER HQ REVIEW: see production/up-017 EDITORIAL_REVIEW ER-12.
- Placement is object-fit cover in the page, so anything outside the safe area may be clipped.

## 2. Current artwork or stand-in
Labelled dashed placeholder (PORTLAND HARBOR / ARTWORK PENDING); no art generated. See `existing_stand_in.jpg` (crop of the current page) and `context_page_10_slot_outlined.jpg` (page-context preview, slot outlined in red). These show the slot only; they are not art to trace.

## 3. Accepted article / page copy this art illustrates
Collector's File (proposed polish, pending editorial review): #002 — PORTLAND HARBOR. Where No. 001 kept to the neighborhood and its green lamp, No. 002 turns toward the water. The harbor is invented, and so is every rope, rivet and ring of it. Cut it out, collect it, trade it. Numbers keep counting from issue to issue. Collect • clip • trade • do not feed to alligators. These caps are made-up collectibles, not copies of real street hardware. Field Notes: WHAT TO LOOK FOR. Collectors sort their finds by where the water is. Look for the rope-knot border that never quite ties, the bell buoy riding the swell, the gull on the rim that seems to have noticed your sandwich, and the stamped number, which is the only thing on the cap anyone agrees about. DESIGN HISTORY. The Portland Harbor design is told as a bit of harbor-district lore: a cap cast for a waterline that exists only in this paper, with a lamp-glow that nods to the green lamp where No. 001 began. Nobody has found the foundry. Nobody is looking very hard. TRADING TIP. Cut along the rim, keep your corners square, and trade face up. A clean No. 001 for a clean No. 002 is considered a fair swap, and a gull is never a fair swap for anything.

## 4. Brief
Design the second cast-iron cap: Portland Harbor, No. 002, same format and collectible logic as No. 001 (round cap seen straight on, usable cut-out, hub marked UP) but a distinct maritime/municipal pattern family. The harbor motif is fixed by the approved direction: a rope-knot border that never quite ties, a bell buoy riding the swell, one gull on the rim, the number 002 stamped, and a faint lamp-glow nod to the green lamp of No. 001. Dominant colour deep harbor blue-green with rust and mustard highlights, different from 001's green/gold. Cast lettering limited to NO. 002 and PORTLAND HARBOR. Strong cut-out edge, 6 px cast-iron bevel, subtle rust, no photographic texture. Deliver the cap as a transparent PNG and flat inside the 289 x 303 pt collector frame.

## 5. Required visual and canonical details
- rope-knot border
- bell buoy
- one gull on the rim
- stamped number 002
- faint lamp-glow nod to No. 001

## 6. Prohibited changes and content
- any claim or imitation of a real Portland utility cover or municipal marking
- readable text beyond NO. 002 and PORTLAND HARBOR
- a release date, price or next-issue promise
- changing Portland No. 001 (Page 9)
- Never alter approved advertisements, the Golden Image, Page 8-9 puzzle geometry or any approved art outside this slot.
- No New York, Manhattan or Canal Street material; no real businesses, bands, people or trademarks; no rumour depicted as confirmed fact.

## 7. Versioned intake path and approval
- Deliver to `issues/issue_001/art-desk/replacements/AD-P10-01/vNNN/cap-002.png` (v001, v002, ...; earlier versions are never overwritten) with `vNNN/note.md` giving source, tool, date and author, and a one-paragraph list of deliberate choices and assumptions.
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
