# Directive 003 · Issue 001 production handoff4AUP-015B · Issue 001 production handoff and validation

**Status:** HQ accepted the Page 2 visual direction. This is the first editable pass, not final print approval. Do not publish. B2 remains provisional; no new texture or ink treatment has been applied.Batch 1 editable layouts are staged for review. HQ accepted the Page 2 visual direction as the working foundation only. Not approved for print or publication. B2 remains provisional and separate from the clean layout candidatesremains an accepted working milestone. Batch 2 Pages 8–9 are staged for the final Figma layout checkpoint, not print or publication approval. Page 2 is the visual foundation only

## What is ready in Figma

- **Batch 2:** [Page 8 · Puzzle Dojo](https://www.figma.com/design/9caui0UHdi4nKF8w4rgWLk?node-id=2038-11) and [Page 9 · Dojo Side Quests](https://www.figma.com/design/9caui0UHdi4nKF8w4rgWLk?node-id=2036-11) are editable 792 × 1224 layout-unit review candidates. [Page 8 original review SVG import](https://www.figma.com/design/9caui0UHdi4nKF8w4rgWLk?node-id=2034-11) and [Page 9 original review SVG import](https://www.figma.com/design/9caui0UHdi4nKF8w4rgWLk?node-id=2033-11) remain separate and locked. The [consolidated ten-page contact sheet](https://www.figma.com/design/9caui0UHdi4nKF8w4rgWLk?node-id=2011-157) shows both batches; it is not a print proof.

### UP-015B · Puzzle protection validation

| **Check** | **Result / limit** |
|---|---|
| Package integrity | The ZIP SHA-256 matches the published GitHub asset digest: `ca33e062c387784361e6a44412e434dd7e3a0d7847f7ba6e146e4a6122aa7198`. The archive passed its integrity check. Ten entries extracted, all under 1 MB, and all nine checksums listed in the README matched. |
| Baselines before refinement | Compared the unedited review SVGs at 11 × 17 proportions to the supplied Page 8–9 previews. Geometry and content are assessed from the source and region records; the downsampled, press-treated JPEGs are visual references, not pixel-identical targets. The release SVGs contain five raster placeholders, not embedded artwork. |
| Page 8 solving ink | All 500 tagged elements match the protection manifest by kind and text with SVG layout whitespace ignored. The protected SVG markup is unchanged. Separate import comparisons showed small coordinate rounding differences in some glyph placements, so the final candidate retains the original 792-unit control's protected group untouched instead of reimporting or recreating it. The same group rendered byte-for-byte identically at 2× before and after the decorative changes and positioning. Its 364 live text layers, ordering, graphics and topmost stacking are retained and the group is locked. |
| Page 9 protected content | No solving-ink group on this page. Puzzle Bench, Cipher Corner and Last Issue Solutions match the size-normalized, unedited Figma import in text, geometry, paint and styling; these groups are locked. Figma used Inter Bold in the cipher example where the SVG specifies a Courier New stack; this import behavior predates the refinements and must not be copied back to production. |
| Page 9 approved ads | Outer slot bounds match the source: main slot **22 / 102 / 476 / 280 pt**, mini-slot **510 / 676 / 260 / 248 pt** (nominal x / y / w / h). The three ad review proxies use the unchanged manifest placement, aspect and crop. The ad groups are locked. Proxy pixels are not approved original pixels. |
| Decorative scope | The lower masthead rule uses the existing oxide red, and the footer strip uses the existing Dojo green. Changes are outside protected regions. No B2 or new press effects applied. |

**Asset restoration:** All five original raster entries recovered read-only from source commit `6eed1ed57259e799e7eda5a493e47bcfc4ddde9b` match their full SHA-256 and byte counts in the restoration manifest. Figma uses review-only derivatives. Restore the originals during production integration and verify original ad checksums, pixel fidelity, crop and position. The Page 9 Seagullotine D-013 correction remains pending; the supplied historical art is not an approved replacement commission.

**Acceptance gates still open:** UP-015A historical results are styled 38/38, original 39/39 and functional 67/67; the historical Dojo zone/asset check also passed. These were not fresh runs on Figma-derived production artwork. After restoring originals, rerun the styled, original and functional validators on production output, confirm printed-content fidelity and legibility at full size, and complete the paper playtest. Keep functional validation, human playtest, visual approval and print approval separate.

### Batch 1 · retained record

- Pages 3–7 and 10 have clean, editable issue-identification and press-motto components on top of unmodified proof content. Body type, ads, art, local icons and page-specific editorial layout remain baked into the proof. The before view shows the same proof without those bands; the after views are not fully editable masters.**Batch 1:** Pages 3–7 and 10 now have separate editable layout candidates. [Page 3 v0.2](https://www.figma.com/design/9caui0UHdi4nKF8w4rgWLk?node-id=2017-35) retains 129 live text layers; [Page 4 v0.1](https://www.figma.com/design/9caui0UHdi4nKF8w4rgWLk?node-id=2019-36) retains 101. Their earlier validation records remain in place
- Pages 8–9 are intentionally unchanged protected references. No overlay, filter, geometry change or decorative work crosses the proof. Page 1 remains the locked original; Page 2 is the accepted layout reference, with its fog image still a proof crop.**Pages 5–7 and 10:** The supplied lightweight SVGs were imported as editable layer trees. Each locked raw SVG and locked proof is separate from its editable v0.1 candidate. Trim is 792 × 1224 layout units (11 × 17 in). Source text and line breaks were preserved. Selected font and line-width issues were normalized to match the Pages 3–4 workflow, and clipped text boxes were widened without rewriting copy. No live text is outside trim. Candidate-to-proof review does not establish pixel-identical rendering or print calibration
- The ten-page contact sheet shows the above states, not a print proof. It is a static snapshot; regenerate after the next approved design pass.**Scope:** Page 1 remains the locked Golden Image. Page 2 is the accepted visual foundation only; its fog art is still a proof crop. Pages 8–9 remain unchanged, protected and unverified pending Batch 2The separate Directive 004A comparison board remains a historical Batch 1 comparison
- The [comparison board](https://www.figma.com/design/9caui0UHdi4nKF8w4rgWLk?node-id=2011-11) shows the original proofs beside current Batch 1 snapshots; the [ten-page contact sheet](https://www.figma.com/design/9caui0UHdi4nKF8w4rgWLk?node-id=2011-157) is a static issue overview, not a print proof. The earlier bands-only comparison layers are retained but hidden.ten-page contact sheet](https://www.figma.com/design/9caui0UHdi4nKF8w4rgWLk?node-id=2011-157) is a static overview showing both batches. The [UP-015B GitHub prerelease](https://github.com/egggggman/underground-press/releases/tag/up-015b-figmatch2-ba) holds the authoritative intake references

### Batch 1 · latest import record

| **Page** | **Editable candidate / locked references** | **Live text** | **Source text/order hash** | **Art x / y / w / h from trim** |
|---|---|---|---|---|
| 05 | [v0.1](https://www.figma.com/design/9caui0UHdi4nKF8w4rgWLk?node-id=2022-36) · [raw SVG](https://www.figma.com/design/9caui0UHdi4nKF8w4rgWLk?node-id=2023-35) · [proof](https://www.figma.com/design/9caui0UHdi4nKF8w4rgWLk?node-id=2022-35) | 96 | 1928578071 | 14 / 262 / 470 / 300 |
| 06 | [v0.1](https://www.figma.com/design/9caui0UHdi4nKF8w4rgWLk?node-id=2022-827) · [raw SVG](https://www.figma.com/design/9caui0UHdi4nKF8w4rgWLk?node-id=2024-35) · [proof](https://www.figma.com/design/9caui0UHdi4nKF8w4rgWLk?node-id=2022-826) | 78 | 2129032586 | 14 / 262 / 470 / 300 |
| 07 | [v0.1](https://www.figma.com/design/9caui0UHdi4nKF8w4rgWLk?node-id=2022-1195) · [raw SVG](https://www.figma.com/design/9caui0UHdi4nKF8w4rgWLk?node-id=2026-35) · [proof](https://www.figma.com/design/9caui0UHdi4nKF8w4rgWLk?node-id=2022-1194) | 116 | 2483850544 | 14 / 262 / 470 / 300 |
| 10 | [v0.1](https://www.figma.com/design/9caui0UHdi4nKF8w4rgWLk?node-id=2022-1698) · [raw SVG](https://www.figma.com/design/9caui0UHdi4nKF8w4rgWLk?node-id=2025-35) · [proof](https://www.figma.com/design/9caui0UHdi4nKF8w4rgWLk?node-id=2022-1697) | 99 | 98882217 | 19.49 / 283.48 / 289.01 / 303.02 |

**Embedded artwork and ads:** Keep existing placed art and approved ad content unchanged. An editable layout does not make every embedded image editable, supply a standalone original, or establish native resolution, crop, bleed, color fidelity, or print fitness. Use approved standalone assets and exact placement records for any later replacement. Six replacement commissions remain pending.

**Open holds:** Page 06 still carries the Shamos-family attribution exactly as supplied; Production must keep it on editorial hold. Page 10’s imported sewer-cap artwork reads **No. 001** while the Art Desk requirement is **Sewer Cap No. 002**. Keep the current artwork and copy until Editorial and Art Desk confirm the approved asset/version, crop and caption.

## Shared components and constraints

| **Element** | **Directive 003 candidate specification** |
|---|---|
| Issue strip | 768 × 25 layout units on these proofs. Bebas Neue Regular 11/13, cream reverse type, separate editable department/folio, edition line and issue number. Red, green, brown and ink treatments preserve department identity. |
| Press motto | 768 × 36 units, Bangers Regular 13/16, cream on the accepted City Beat red. Editable motto; the original lower folio and callout remain in each proof. |
| Trim and safe area | 11 × 17 inches portrait, 792 × 1224 layout units at 72 units/in. Patch positions are review overlays, not universal trim/bleed or safe-area specs. Confirm press bleed, safe area, small type, reverse text and ink coverage on a physical proof. |
| Continuing layout | Inherit accepted Page 2 type hierarchy, restrained rules, section relationships and local spot accents. Do not impose Page 2’s three columns where a page’s service rail, letters, listings, puzzles or collector feature requires a different layout. |
| Iconography | Keep the existing lantern, bell, pencil and comparable period-style line art. In later editable passes, normalize visible size and stroke locally against proof art; no replacement glyphs or artwork have been invented. Preserve evidence icons and puzzle symbols as source content. |

## Artwork requirements (placement holds)

The six draft commissions are not approved replacements. Preserve the current placement and original review art until the approved assets and exact placement records arrive. For each approval, record asset ID/version, x/y/w/h relative to the top-left trim edge, intended crop and scale, bleed, and caption clearance.

- **03 · Three Corridors, No Single Story:** retain story adjacency and caption relationship; keep the evidence/ledger relationship legible.
- **05 · Closing-Time Singalong:** verify the composition at final size; keep editorial art distinct from the AD rail.
- **06 · Wrapped for the Walk Home:** maintain the boundary between the illustration and paid display space.
- **07 · Community Noticeboard:** preserve reading order and the boundary with the listings.
- **09 · Seagullotine:** original candidate not received; no change inside protected puzzle or writing regions.
- **10 · Sewer Cap No. 002:** obtain approved crop and matching caption; proof shows No. 001. Do not silently substitute.
- **02 · Fog illustration (separate dependency):** replace the proof crop only when the standalone approved original is supplied.

## Proposed editorial corrections · not applied

1. **Page 06:** remove or revise the withheld family attribution only through editorial approval. The governing handoff allows a generic sandwich counter. Verify any named business, attributed claim or endorsement separately.
2. **Pages 05, 07, 10:** review recurring schedule/status markers for items whose schedule is unconfirmed. Consider consolidating repetitive notices at the section level only if editorial approves and the uncertainty remains explicit.
3. **Pages 04, 05, 06, 07, 10:** review repeated poll instructions and explanatory notices for an in-world voice. Preserve unofficial/nonbinding status, poll choices and necessary disclaimers. Do not remove any disclosure without editorial approval.
4. **Pages 09–10:** settle No. 001 versus No. 002 and the associated asset/version and caption before changing either page. Do not reinterpret approved ad masters because the Page 2 business wording changed.

## Next integration checkpoint

1. Supply the source-package HTML masters for Pages 3–10, the paired placed assets and exact layout/Art Desk specifications. The handoff manifest lists them; the actual masters are not present in this intake. Use verified source text rather than proof transcription for body content. Keep source history and confirm synchronization of the accepted Page 2 wording independently.Keep the Batch 1 candidates, locked proofs, and historical sources separate. Reconcile against the source-package HTML masters, standalone placed assets and exact layout/Art Desk specifications when supplied; the lightweight SVG intake does not replace those masters. Confirm the accepted Page 2 wording independently. Do not modify production sources
2. Rebuild Pages 3–7 and 10 as clean editable layouts with proof-checked copy and asset placement. Keep historical art and approved ads intact; confirm rights and final display assignments separately. Use the Checkpoint 002 page-by-page audit as the next layout punch list.solve the Page 06 attribution and Page 10 cap-art holds before final sign-off. Use the Checkpoint 002 page-by-page audit for remaining layout work. Confirm rights, output resolution, bleed and final ad assignments from approved masters; preserve the current art and ads in the meantime
3. For Pages 8–9, supply the styled and functional masters, protected-region definitions and validation evidence. Freeze grids, clues, instructions, puzzle marks, letter extraction, cipher/wheel, writing areas and solving geometry; compare before and after at identical scale, then run the functional checks and human playtest.obtain Batch 2 styled and functional masters, protected-region definitions and validation evidence before making edits. Freeze grids, clues, instructions, puzzle marks, letter extraction, cipher/wheel, writing areas and solving geometry. Verify the baseline at identical scale before refinement, then repeat the comparison, functional checks and human playtest after any authorized changerestore the full-resolution assets from the manifest to the unchanged slots. Verify source checksums and approved ad pixels, crop and placement; rerun the required validators on the integrated output. Do not alter grids, clues, instructions, puzzle marks, extraction, wheel, writing areas or solving geometry. Complete a full-size proof and human playtest before any production approval
4. Once complete layouts are accepted, calibrate press treatment separately across the whole issue. Obtain full-resolution B2 comparison and physical proofs. Keep the clean layout masters separate from press effects. Print and publication approval remain separate HQ decisions.issue. Obtain full-resolution B2 comparison and physical proofs. Keep
No production source or approval state was changed by this Figma pass.

