# AD-P06-01 v001: intake review (UP-019, 2026-12-12)

Intake only. **No `approval.json` exists; this is not art approval.** Approval is HQ's decision.

| Check | Result |
|---|---|
| `art.png` | 1958 x 1250 RGB, 300 dpi metadata, sha256 `967f1ec22b8f7c0b15ff694a6eb3ca81e0c73b7127d797bbaa2c0e24ac49edca` (matches `SHA256SUMS.txt` and `note.md`) |
| Manifest | `sha256sum -c SHA256SUMS.txt`: art.png, source.png, note.md all OK |
| Brief | `briefs-up019/AD-P06-01/BRIEF.md`, blob `15dd5460bfe5e1f439577438968030684edf363e` at b5f7310: same blob on this branch, so the brief is unchanged |
| Original retained | `source.png` 1570 x 1002 RGB, sha256 `a60afdd4…d47509`, byte-identical to the Art Desk original |
| Processing | `art.png` equals a Lanczos resize of `source.png` pixel for pixel (max difference 0): no crop or added effects. Aspect 1.5664 vs slot 1.5667. Effective source resolution about 241 ppi at 470 pt |
| Required details | white butcher paper fold in progress over an Italian with visible layers, bell, deli scale, row of wrapped sandwiches, customer's hand reaching across, one wrapped sandwich on a stool: present |
| Hands and forearms only | Met: both workers are cropped at the neck or above the frame; no faces |
| Readable text / signage / price board | None found. Scale display is blank; condiment bottles are unlabelled; red bands on the wraps are plain |
| Real business | Nothing identifies a real shop or owner; no Quality Shop cues seen |
| Safe area (24 px) | The deli scale is cut by the left edge and part of it sits outside the 24 px safe area; the stool, the lined-up wraps and the topping trays also run off the right, bottom and left edges. Under object-fit cover the scale may lose more. Placement review needed |
| Deviation: texture | Light, fine surface grain on flat colour areas. Much milder than page 05, but still baked in; disclosed by the Art Desk |
| Extra elements | Topping trays with tongs, condiment bottles, towels: consistent with the brief |
| Provenance | ChatGPT ImageGen, generation 2456b229-6a56-4187-b7df-9e0a619b0c9d, per `note.md`; no layered source |

Next gates (all pending): HQ exact-file art-only approval (`approval.json` bound to the sha256 above), wiring on a separate versioned change, actual-size proof, press treatment, physical proof. Nothing here is wired into any page.
