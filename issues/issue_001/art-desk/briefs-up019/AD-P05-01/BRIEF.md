# Art Desk commission AD-P05-01: Closing Time, Together (Page 5 hero)

Status: ISSUE 001 COMMISSION BRIEF (UP-019). Nothing is commissioned, delivered or approved by this document. The newsroom does not generate or substitute final artwork; the Art Desk owns it.


## 1. Exact placement
- Page 5; slot x, y, w x h = 14, 262, 470 x 300 pt (page 792 x 1224 pt = 11 x 17 in).
- Target pixels: **1958 x 1250** (300 dpi at placement size). Aspect ratio **1.567:1 (470:300)**.
- Mode: slot (clipped to the rectangle). Crop constraints: keep all important detail 24 px inside every edge; deliver at the exact pixel size; add no bleed, frame, paper texture, vignette, grain or ink dropout (the newsroom applies one press treatment to the whole issue afterwards). Seam: music_scene in templates/newspaper-pages/press_pages_5_10.py. Clip to the slot rectangle; no bleed.
- Placement is object-fit cover in the page, so anything outside the safe area may be clipped.

## 2. Current artwork or stand-in
Current vinyl/cassette/microphone vector stand-in (music_scene). See `existing_stand_in.jpg` (crop of the current page) and `context_page_5_slot_outlined.jpg` (page-context preview, slot outlined in red). These show the slot only; they are not art to trace.

## 3. Accepted article / page copy this art illustrates
Headline: CLOSING TIME, TOGETHER. Dek: The last song of the night belongs to everybody. Article (accepted): When the lamps are turned low in the green-lamp community room, somebody always starts the same slow chorus, and the room, which has not agreed to anything all evening, agrees to this. Nobody is quite sure who began the custom. The accordion player says it was the stairwell; the stairwell, naturally, declines to comment. The rules are posted by the press drop workbench and are mostly courtesy: sing the verse you know, hum the verse you do not, and leave the harmony to whoever has it. Children are given the high part. Coats stay on until the second chorus, and the door stays open to the long ramp so that the last note can leave before you do. A visiting neighbor asked whether the song has a name. The room considered this for a full bar and decided it did not need one. If you are walking home afterwards through fog, you will hear it follow you a little way, then thin out between the lamps. Listing: CAL-050 Saturday, at closing time, Green-lamp community room.

## 4. Brief
The green-lamp community room at closing time, as the article tells it: lamps turned low, neighbors of several ages sharing one slow closing chorus, an accordion player near the stairwell, children given the high part, coats still on until the second chorus, the door held open to the long ramp so the last note can drift out into the fog. A cardboard-mug 'microphone' or a spoon is fine. Fog and lamp-glow at the doorway; deep green ground with warm lamp light. Characters original and slightly caricatured in the paper's comic idiom; no recognisable musicians, no band-specific instruments, no lyrics or readable posters. Keep the top-right free for a small badge set in the page.

## 5. Required visual and canonical details
- green lamp(s) turned low
- accordion player beside a stairwell
- children singing the high part
- coats still on
- open door onto a long ramp with fog
- press drop workbench with posted courtesy rules (no readable words)

## 6. Prohibited changes and content
- readable text or lyrics
- real musicians, venues or bands
- a real date, clock numerals or schedule
- photographic texture
- Never alter approved advertisements, the Golden Image, Page 8-9 puzzle geometry or any approved art outside this slot.
- No New York, Manhattan or Canal Street material; no real businesses, bands, people or trademarks; no rumour depicted as confirmed fact.

## 7. Versioned intake path and approval
- Deliver to `issues/issue_001/art-desk/replacements/AD-P05-01/vNNN/art.png` (v001, v002, ...; earlier versions are never overwritten) with `vNNN/note.md` giving source, tool, date and author, and a one-paragraph list of deliberate choices and assumptions.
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
