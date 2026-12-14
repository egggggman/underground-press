# AD-P10-01 v001: HQ final editorial review, prepared for checksum-bound art acceptance (2026-12-14)

Per HQ's AD-P10-01 final editorial review (relayed by Nick, 2026-12-14). Preparation only: **no `approval.json`, no wiring, no art edit, no regeneration, no merge, no publication.** PR #45 stays draft.

## Artwork (retained v001)

`cap-002.png`: sha256 **`07321b51fc4cdf7bab2a55b5e4294ceb041ad93919acc575cff72c00499ab244`**, 1204 x 1262 RGBA, 300 dpi. Unchanged since intake (6879bbe).

## Revised Collector's File (HQ)

Staged verbatim as `issues/issue_001/production/up-019/revisions/page10.r4-hq-final.DRAFT.source.md` (text sha256 `bad98c5926ff1f956c3b553c55c210be17a32a73cfab09edacefe355d4de4050`) with `page10.r4-hq-final.DRAFT.json`. The live `page10.up019.json` (r2) is unchanged and stays what Page 10 builds from until HQ authorizes the versioned correction. Nick's earlier draft `page10.r3-cap002.DRAFT.*` is kept.

Against the art: knotted rope border, buoy (no bell claimed), the gull's seat on the buoy, the numbered plate at the bottom and the green lamp all match. "An invented harbor" and "an imagined harbor scene" now say the place is fictional; the casting/foundry wording is gone ("workshop"); "These caps" and "Cut along the rim" keep the sewer-cap identity alongside the page's SEWER CAP FILE tab. About 1,045 characters, 189 words, against r2's 1,170; fit not proven without a browser render.

## Documented artwork deviations (accepted by HQ, subject to final proofing)

| Deviation | HQ disposition |
|---|---|
| Painted rather than cast-iron appearance | Accepted as artistic interpretation |
| Additional surface texture | Accepted for the artwork; inspect at press proof |
| Slightly oval shape (about 3.5 percent taller than wide) | Accepted as deliberate collectible variation |
| Recognizable lighthouse | Accepted as fictional Portland-inspired imagery |
| No version delivered inside the collector frame | Accepted; track the version in production metadata (HQ's section 3 words this as "absence of a printed version identifier") |

Interior transparency was the one item HQ held back; findings below.

## Interior transparency (measured separately from the intended clear exterior)

Method: Pillow/numpy on the committed file, no browser. Exterior = alpha-0 pixels connected to the canvas edge (8-connected). Scripts and raw output in `evidence/`.

| Zone | Pixels | Alpha | Note |
|---|---|---|---|
| Clear exterior (intended) | 921,295 | 0 | Untouched, as intended |
| Clear pockets touching the outline | 402 in 142 specks, the largest 18 px | 0 | All sit 2 px inside the exterior, at radius 429 to 447 px, on the outer black outline (left/right/top/bottom extremes). Ragged anti-aliased edge, not holes in the picture; the mat shows through exactly as it does outside the cap |
| Outline band, within 6 px of the edge | 17,405 | 1 to 255 | Normal anti-aliasing of the cut-out |
| Interior, more than 6 px inside | 580,346 | 249 to 255 | No holes. 99.5 percent at 250 to 253, so the whole disc is uniformly about 1 percent see-through, inherited from the generated source |

Effect against the collector mat (`#f2e6c0`, the `.adframe .mat` background in `press_pages_5_10.py`), compared with the same cap fully opaque: more than 6 px inside the edge, the largest colour change is 5.6 of 255 levels and the average 1.7; no pixel changes by 8 levels or more. The change falls mostly on dark ink lines, which lighten by 1 to 2 percent. More than 8 px inside, the maximum is 4.7. Against the frame template's `#ede0b3`: maximum 5.5, average 1.6. On a dark ink background: maximum 3.6. The four zones add up to the full 1,519,448-pixel canvas.

**Finding: no material visual defect.** There are no unintended holes inside the cap; the interior is solidly painted at about 99 percent opacity, and the resulting shift on the cream mat is below what reads at print size, before the press treatment adds its own grain. The only practical consequence is technical: a PDF or press step will treat the whole cap as a soft transparency rather than an opaque image. If HQ wants that removed, setting interior alpha to 255 is an Art Desk edit and would change the checksum; nothing was changed here.

`evidence/transparency_board.jpg`: (1) the cap on the mat inside an ink border, an approximation of the frame without a browser; (2) alpha map, red showing how far below 255 (x40), grey for the 6 px edge band, yellow for the clear edge specks; (3) colour change against a fully opaque cap on the mat, x20.

## For HQ's checksum-bound acceptance

Bind `approval.json` to sha256 `07321b51fc4cdf7bab2a55b5e4294ceb041ad93919acc575cff72c00499ab244`, scope "art-only". Still pending after that: authorizing r4 as the live copy, wiring on a separate versioned change, an actual-size proof (browser rendering is blocked in this environment), press treatment and physical proof.
