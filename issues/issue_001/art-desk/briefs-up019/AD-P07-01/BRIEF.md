# Art Desk commission AD-P07-01: In Defense of the Bulletin Board (Page 7 hero)

Status: ISSUE 001 COMMISSION BRIEF (UP-019). Nothing is commissioned, delivered or approved by this document. The newsroom does not generate or substitute final artwork; the Art Desk owns it.


## 1. Exact placement
- Page 7; slot x, y, w x h = 14, 262, 470 x 300 pt (page 792 x 1224 pt = 11 x 17 in).
- Target pixels: **1958 x 1250** (300 dpi at placement size). Aspect ratio **1.567:1 (470:300)**.
- Mode: slot (clipped to the rectangle). Crop constraints: keep all important detail 24 px inside every edge; deliver at the exact pixel size; add no bleed, frame, paper texture, vignette, grain or ink dropout (the newsroom applies one press treatment to the whole issue afterwards). Seam: classifieds_board in templates/newspaper-pages/press_pages_5_10.py. Clip to the slot rectangle.
- Placement is object-fit cover in the page, so anything outside the safe area may be clipped.

## 2. Current artwork or stand-in
Current classifieds-board vector stand-in (classifieds_board). See `existing_stand_in.jpg` (crop of the current page) and `context_page_7_slot_outlined.jpg` (page-context preview, slot outlined in red). These show the slot only; they are not art to trace.

## 3. Accepted article / page copy this art illustrates
Lead is EDT-002 'In Defense of the Bulletin Board' (The Seagullotine): 'A bulletin board is democracy with thumbtacks. It is also chaos with thumbtacks. We support both conditions, provided expired notices come down before they become wallpaper.' (Editorial note: opinion-labelled piece; verify issue context.) The page carries 14 classifieds, three calendar items and a poll; the placeholder showed six category cards: HELP WANTED, LOST / FOUND, FREE, WANTED, SERVICES, COMMUNITY.

## 4. Brief
A close, generous view of a heavily used community noticeboard in a corridor: layered flyers and index cards, tear-off tabs, rubber-banded stacks, thumbtacks of several colours, curling expired notices at the back that have become wallpaper, one fresh card pinned crisp and square on top. Warm cork-brown ground with red, green and mustard card headers. Six card-shaped areas of roughly equal weight should read as the six categories above, with headers as bands of colour only (no letters). Fill card bodies with abstract scribble lines, never real words, numbers, phone numbers or addresses. A small feather or beak-shaped clip in one corner is a permitted nod to the Seagullotine, nothing more. Leave the right-hand 18 percent quiet for a pull-quote.

## 5. Required visual and canonical details
- layered flyers, index cards, tear-off tabs, thumbtacks
- six equally weighted card areas (help wanted, lost/found, free, wanted, services, community) as colour bands only
- one fresh card pinned square on top
- optional small beak/feather clip nod to the Seagullotine
- quiet right 18 percent for a pull-quote

## 6. Prohibited changes and content
- readable words, numbers, phone numbers or addresses
- real notices or brands
- Never alter approved advertisements, the Golden Image, Page 8-9 puzzle geometry or any approved art outside this slot.
- No New York, Manhattan or Canal Street material; no real businesses, bands, people or trademarks; no rumour depicted as confirmed fact.

## 7. Versioned intake path and approval
- Deliver to `issues/issue_001/art-desk/replacements/AD-P07-01/vNNN/art.png` (v001, v002, ...; earlier versions are never overwritten) with `vNNN/note.md` giving source, tool, date and author, and a one-paragraph list of deliberate choices and assumptions.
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
