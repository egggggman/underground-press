# AD-P05-01 v001: intake review (UP-019, 2026-12-12)

Intake only. **No `approval.json` exists; this is not art approval.** Approval is HQ's decision.

| Check | Result |
|---|---|
| `art.png` | 1958 x 1250 RGB, 300 dpi metadata, sha256 `f2657a9b490d34f4c790f069869cd8a1764c02c120398499e4e6c7930183e26c` (matches `SHA256SUMS.txt` and `note.md`) |
| Manifest | `sha256sum -c SHA256SUMS.txt`: art.png, source.png, note.md all OK |
| Brief | `briefs-up019/AD-P05-01/BRIEF.md`, blob `cb86a57ec7523f9b1e4762a051cd8e0d0dd6a477` at b5f7310: same blob on this branch, so the brief is unchanged |
| Original retained | `source.png` 1570 x 1002 RGB, sha256 `ea69d8d2…a4698a7`, byte-identical to the Art Desk original |
| Processing | `art.png` equals a Lanczos resize of `source.png` pixel for pixel (max difference 0): no crop, texture, sharpening or other edit added at intake or packaging. Aspect 1.5664 vs slot 1.5667. Effective source resolution is about 241 ppi at 470 pt; upsampling adds no detail |
| Required details | accordion player beside the stairwell (left), children singing, coats and scarves on, green lamps, open door onto a railed ramp with fog and lamps beyond, workbench shelf with a pinned notice board (abstract scribbles): present |
| Lamps "turned low" | Not really: both green lamps read as bright. Editorial call |
| Readable text | None found. One small yellow mark pinned on the board (about x 1400, y 300) is glyph-like but not a letter or number |
| Characters | Original humans and anthropomorphic neighbours (raccoon accordionist, seagull, seal, cat, dog); no recognisable people, bands or band instruments |
| Top-right badge | Upper-right corner (about x 1560-1934, y 24-230) is flat dark-green wall: clear for a small badge |
| Safe area (24 px) | Peripheral figures (dog lower left, man at right edge, mug and table at bottom) run off the edges by design; faces and the required details sit inside the safe area |
| **Deviation: texture** | Distressed linework and speckle/mottling are baked into the art across the whole image (walls, coats, faces). The brief forbids baked-in grain and ink wear because the newsroom applies one press treatment afterwards. Disclosed by the Art Desk; needs an HQ exception or a revision |
| Canon | No New York, Manhattan or Canal Street material; no real businesses or trademarks seen |
| Provenance | ChatGPT ImageGen per `note.md`, recovered from a prior Art Desk session; no layered source |

Next gates (all pending): HQ exact-file art-only approval (`approval.json` bound to the sha256 above), wiring on a separate versioned change, actual-size proof, press treatment, physical proof. Nothing here is wired into any page.
