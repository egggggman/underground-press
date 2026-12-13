# AD-P10-01 v001: intake review (UP-019, 2026-12-13)

Portland Harbor No. 002, Page 10 collector frame. Intake only. **No `approval.json` exists; this is not art approval.** Approval is HQ's decision. Nothing is wired into any page.

## Technical intake

| Check | Result |
|---|---|
| Manifest | `sha256sum -c SHA256SUMS.txt`: CLAUDE_HANDOFF.md, cap-002.png, note.md, sewer-cap-portland-001.svg, source.png, validation.json all OK (checked on the original uploads and again in this folder) |
| `cap-002.png` | 1204 x 1262 RGBA PNG, 300 dpi metadata (stored as 11811 px/m, which reads back as 299.9994), sha256 `07321b51fc4cdf7bab2a55b5e4294ceb041ad93919acc575cff72c00499ab244` |
| Official intake | `python tools/art_replacement_intake.py`: `v001 CANDIDATE: passes intake (NOT approved)`, dimensions/format OK. `tools/validate_up019.py` passes; `tests/test_art_replacement_intake.py` 4 passed |
| Transparency | All four corners alpha 0; 921,697 px (61 percent) fully transparent with one RGB value under them. Cut-out is clean |
| Cap size | Opaque disc 863 x 896 px = about 207 x 215 pt at the slot scale (4.166 px/pt). Height matches the 215 pt target |
| Safe area (24 px) | Disc sits 170 to 183 px inside every edge; centred (offset under 1 px) |
| `validation.json` claims | size, mode, alpha bbox `[170,183,1033,1079]`, dpi and transparent corners all confirmed. Its `official_intake: "not run"` is now answered by the run above |
| Source retained | `source.png` 1130 x 1392 RGBA, sha256 `85e6283c…ca4b86`, byte-identical to the upload. Reproduced the note's processing (alpha <= 1 cleared, cropped to bounds 1064 x 1105, Lanczos to 863 x 896, centred): 99.97 percent of pixels identical, largest difference 4/255 on edge pixels. No crop of the design, no added effects. Downscaled only (about 0.81), so no upscaling |
| Brief | `briefs-up019/AD-P10-01/BRIEF.md` blob `e40a01fa677a855a206721e049d980203468b758`, the same at b5f7310 and on this branch, as the note cites |
| Portland No. 001 | `sewer-cap-portland-001.svg` in this delivery is byte-identical to `issues/issue_001/assets/puzzle-dojo/art/sewer-cap-portland-001.svg` (blob `8df0a620…`). That asset, `sewer-cap-001.png` and `sewer-caps/templates/collector_frame.svg` are unchanged by this intake; the SVG here is a reference copy kept so the manifest verifies |
| Layered source | None, as disclosed. The brief asks for one only if available |

## Found at intake (not in the Art Desk's exception list)

1. **Interior not fully opaque.** About 98 percent of the cap's pixels have alpha 250 to 253, not 255 (median 253, so about 0.8 percent see-through). Inherited from the generated source. Invisible on cream at print size, but the PDF/press step would treat the whole cap as a transparency. A flatten to 255 inside the disc is an Art Desk edit, not done here.
2. **Slightly oval.** The silhouette is about 3.5 percent taller than wide (fitted semi-axes 427 x 442 px, major axis tilted about 6 degrees from vertical). Present in `source.png` too, so not caused by the resize. No. 001 is a true circle; the brief asks for a round cap seen straight on.
3. **Pictorial badge, not a cast pattern.** The design is a full harbour scene (pier, warehouse, brick buildings, lighthouse on rocks, waves) inside a riveted rim, where the brief asks for a cast-iron cap in a distinct cast pattern family like No. 001's. Lettering is cream-and-ink on a sky and a plaque rather than raised cast iron, and the number reads `NO.002` with no space (brief: `NO. 002`). The UP mark is on the buoy, about 95 px below centre, rather than a hub.
4. **Lighthouse and skyline.** Not asked for by the brief. A white lighthouse on rocks may read as a real Portland landmark, against the copy's "the harbor is invented". Not a prohibited utility cover or municipal marking; an editorial call.
5. **No flat-in-frame version.** Brief section 4 asks for the cap as a transparent PNG and flat inside the 289 x 303 pt collector frame; only the transparent cap was delivered.

Readable text: only PORTLAND HARBOR, NO.002 and UP. Zoomed crops of the buildings, windows, lighthouse and plaque show no other letters, numbers or signage. No New York material, real businesses or trademarks seen.

## The Art Desk's five exceptions, against the UP-019 brief

| Exception | Brief | Observed | Note for HQ |
|---|---|---|---|
| Gull on the buoy, not the rim | Section 4/5: "one gull on the rim" | One gull, standing on top of the buoy | Accepting it needs the Collector's File line "the gull on the rim" changed |
| Rope appears tied | "a rope-knot border that never quite ties" | Rope runs the full rim and meets in a clear knot at the bottom, just below the number plaque | Contradicts the copy's "never quite ties" |
| Bell not distinctly visible | "a bell buoy riding the swell" | Lattice-tower buoy with an UP disc; no bell visible | Copy names a bell buoy |
| Heavy illustrated texture | "no photographic texture"; house style: no baked-in grain, flat colour | Speckled grunge over the rim, sky, plaque and buoy | Risks doubling with the single press treatment the newsroom applies to the whole issue |
| Number on a plaque, not stamped | "the number 002 stamped" | Ink numerals on a riveted cream plaque | Copy calls it "the stamped number" |

Met: required motifs present in some form (rope border, buoy, one gull, number 002, faint green lamp glow at left as the nod to No. 001); dominant deep harbour blue-green with rust and mustard, distinct from No. 001's green/gold; strong cut-out edge with a dark outline and a riveted iron rim.

Four of the five exceptions contradict the proposed Collector's File copy on Page 10, so accepting the art as is means a copy change; otherwise the art needs a revision.

## Next gates (all pending)

HQ exact-file art-only approval (`approval.json` bound to sha256 `07321b51fc4cdf7bab2a55b5e4294ceb041ad93919acc575cff72c00499ab244`), any copy change, wiring on a separate versioned change, actual-size proof (browser rendering is blocked in this environment), press treatment, physical proof. No merge, no publication.
