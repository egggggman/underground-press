# Art Desk commission AD-P01-01: Quick Steps at the Waterfront Door (Portland Front Page lead art)

Status: ISSUE 001 COMMISSION BRIEF (UP-019). Nothing is commissioned, delivered or approved by this document. The newsroom does not generate or substitute final artwork; the Art Desk owns it.
Scope note: Portland Front Page CANDIDATE v002 only; the locked Golden Image is never edited.

## 1. Exact placement
- Page 1; slot x, y, w x h = 238, 430, 324 x 226 pt (page 792 x 1224 pt = 11 x 17 in).
- Target pixels: **1350 x 942** (300 dpi at placement size). Aspect ratio **1.434:1 (324:226)**.
- Mode: slot (clipped to the rectangle). Crop constraints: keep all important detail 24 px inside every edge; deliver at the exact pixel size; add no bleed, frame, paper texture, vignette, grain or ink dropout (the newsroom applies one press treatment to the whole issue afterwards). Seam: lead art slot in templates/newspaper-pages/press_page1_v002.py (Portland Front Page CANDIDATE v002; NOT the locked Golden Image). Aspect 324:226 (1.434). Candidate Front Page only; the locked Golden Image is never touched. Quick Steps at the Waterfront Door: no countable figures, no faces, no identity.
- Placement is object-fit cover in the page, so anything outside the safe area may be clipped.

## 2. Current artwork or stand-in
Vector stand-in in press_page1_v002.py (fog, door, lamp, blurred shadows). Replace only by approved art. See `existing_stand_in.jpg` (crop of the current page) and `context_page_1_slot_outlined.jpg` (page-context preview, slot outlined in red). These show the slot only; they are not art to trace.

## 3. Accepted article / page copy this art illustrates
Headline: QUICK STEPS AT THE WATERFRONT DOOR. Dek: Four people, or maybe two. Nobody saw a face. Story (accepted Page 2 / Page 3 wording): Two residents reported quick steps near a locked waterfront service entrance after midnight. One believed there were four people; the other heard “maybe two, moving badly.” Neither saw faces. A shopkeeper near the waterfront said a rear latch was bent inward sometime after the last delivery. The shopkeeper heard two sets of steps and later found three muddy marks. “That does not make three people,” the shopkeeper said. “It makes three marks.” Nothing was reported missing. The descriptions overlap at the edges—dark clothing, quick movement, little conversation—but none supplies a clear face, name, or shared destination. The newsroom has not confirmed that such a group caused these incidents—or that the name identifies a real organization at all. Pull quote: “That does not make three people,” the shopkeeper said. “It makes three marks.” Caption beside the art: Fog at the waterfront service door.

## 4. Brief
A night-and-fog view of a locked waterfront service door under a single hanging lamp. Soft, overlapping, indistinct shadows near the door suggest that someone was there without telling the viewer who or how many: NO countable figures, NO faces, no costume or insignia, no group identity. Optional discoverable details that support the copy: a bent rear latch, a dark cloth strip caught on a screw, and three muddy marks on the step (marks, not people). Low white fog, damp cobbles, a ferry-horn mood. Calm lower 12 percent for the caption.

## 5. Required visual and canonical details
- locked waterfront service door
- one hanging lamp (warm mustard glow)
- low harbor fog
- indistinct shadows whose number cannot be counted
- optional: bent latch, three muddy marks, dark cloth strip

## 6. Prohibited changes and content
- any readable text, numbers or logos
- any face or identifiable person
- a countable or confirmed number of figures
- any depiction of the Foot Clan or any rumour as fact
- weapons, blood or injury
- New York or real-business signage
- copying the Golden Image composition
- Never alter approved advertisements, the Golden Image, Page 8-9 puzzle geometry or any approved art outside this slot.
- No New York, Manhattan or Canal Street material; no real businesses, bands, people or trademarks; no rumour depicted as confirmed fact.

## 7. Versioned intake path and approval
- Deliver to `issues/issue_001/art-desk/replacements/AD-P01-01/vNNN/art.png` (v001, v002, ...; earlier versions are never overwritten) with `vNNN/note.md` giving source, tool, date and author, and a one-paragraph list of deliberate choices and assumptions.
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
