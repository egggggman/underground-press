# Directive 004 · Page 3 import gate

**Result: HOLD.** The Page 3 SVG was imported and compared with the UP-012A production proof. Text survived as live text, but the import is not faithful enough to use as the editable master. No Pages 4–10 imports or edits were started under this directive.aw-import r

HQ source checkpoint: UP-015A / 6eed1ed57259e799e7eda5a493e47bcfc4ddde9b. The supplied browser transfer validation is source-side evidence, not an actual Figma import result.

## Observed in FigmaRevalidation · separate candidate v0.2

**The reproduced Page 3 defects are corrected in v0.2.** The raw-import HOLD below remains the historical record, not the status of the repaired candidate. The repaired candidate is suitable as the pilot for the next test; the raw SVG importer is not approved for unattended batch use.

- Trim: 792 × 1224 layout units after a uniform 75% scale. All 129 live text layers retain the original text and order. All 108 non-text leaf/frame bounds agree with the uniformly scaled raw import to within 0.001 layout units. Layer order is unchanged.
- Both deck lines are PT Serif Bold Italic. The first line matches the source's 719.13-unit ink-width target and is within trim. No live text extends beyond trim. No copy or line breaks were changed.
- The drop cap now opens the first line, with its ink top 1 unit below the first line's ink top in the proof-based alignment. The three Incident Ledger run-in headings match their specified widths and leave visible 3.1–3.4-unit gaps before the following text.
- The initial trim/font/fit defects are resolved. Fine differences in proof color and edge treatment remain, and matching other independent justified runs and exact Art Desk placement remains open. The ink/stock appearance is not press calibrated or B2-approved. No new art, effects, ads, or copy were added.
- Pages 4–10 were not imported: this delivery still lacks their SVGs, authoritative placements and the Puzzle Dojo Protection packet. When supplied, use the corrected workflow and validate each page at trim before any refinement. Pages 8–9 and the Page 6 production hold remain unchanged.

## Observed in Figma · raw import (historical)

| **Check** | **Result** |
|---|---|
| Text editability | 129 live text layers. Normalized text and sequence match all 129 text elements in the supplied SVG, including effect text. Lines are separate layers, not flowable paragraphs. |
| Fonts | Bebas Neue, Bangers, PT Sans Narrow and PT Serif resolved with no missing-font flags. The two deck lines specified as PT Serif Bold Italic came in as PT Serif Bold; the italic style did not survive. |
| Line breaks and alignment | Source line strings and order survived. The deck box runs about 57 Figma units past the right trim edge at native import size; the end of the first line, including “turning,” is clipped. The SVG uses textLength on 44 elements; independent text runs are not reliably justified after import. |
| Drop cap and bold run-ins | The Bangers initial T is live but begins about 26 imported units below the first line ink; in the proof it opens the first line. The ledger run-ins are PT Sans Narrow Bold, but compare run spacing and baseline before accepting the master. |
| Dimensions | Source SVG declares 792 × 1224 pt (11 × 17 inches); the importer created 1056 × 1632 Figma units (4/3 scale). Aspect ratio is unchanged. Establish a 792 × 1224 layout master with uniform 75% normalization if the next import behaves the same; normalization alone will not fix clipping or relative placement. |
| Illustration and ordering | The corridor illustration and Incident Ledger retain their left/right relationship, and the evidence cards and stamps retain their apparent stacking. The importer kept nested vector/frame/group structure. Exact illustration geometry was not signed off without the authoritative placement specification. |
| Advertisements | No advertisement placement is visible in the Page 3 proof or identifiable in the supplied Page 3 SVG. Not applicable for this gate; confirm ads on later pages from paired placement data. |
| Effects and fidelity | Differences in grain, shadows and justification are documented limitations; the source grain layer is inactive and the vignette is present in the raw import. No B2 was applied. Clipped deck copy, lost italic style, displaced drop cap and wrong master scale block visual acceptance independently of press effects. |

## Next non-destructive integration testIntegration plan and dependencies

1. Preserve the raw import and historical proof as references. Work in a separately versioned Page 3 validation candidate. Verify the intended 11 × 17 trim, explicitly map PT Serif Bold Italic, restore deck fit and the drop-cap position from authoritative measurements, and compare the 44 positioned text elements and bold run-in spacing. Retain editable line text and independent illustration placement. Re-run a same-scale proof comparison before importing Pages 4–10.
2. Supply the rest of the UP-015A package: editable SVGs for Pages 4–10, the authoritative layout/text-line specifications and paired proofs, all six Art Desk placement specs, and the complete Puzzle Dojo Protection packet. The four attachments in this intake include only the Page 3 SVG and three transfer notes. Some later embedded-ad SVGs exceed 10 MB; use the supplied component-level transfer when necessary and verify placements against the proof.
3. For Pages 8–9: review protected-region definitions and validation evidence before placing either page. Lock and compare all solving geometry, instructions, grids, marks and writing areas. Page 8 source-side counts are not Figma verification; no puzzle fidelity is claimed for either page. Preserve both existing proof references.
4. Page 6 editorial hold: route the unsupported Shamos family attribution to Production under D-013. No replacement claim or copy edit is authorized. Resume nonblocked layout work only after the Page 3 import gate is resolved.
5. Preserve existing artwork and ads; do not substitute the six pending commissions (Pages 3, 5, 6, 7, 9 and 10). Keep Page 2 fog art marked as a proof crop. Use the Directive 003 contact sheet and reusable bands as staging references only; do not promote them to complete editable masters. No source changes, historical overwrites, B2 approval, or publication authorization.
