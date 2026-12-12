# UP-014 — artwork integration register

Source packets frozen at UP-013A `8aee7b93b00590485634790d223b61b34f60b316`: [transfer README](transfer/README.md), [hash manifest](transfer/manifest.json). Use actual packet crops, page context and locked Golden Image reference, not stock substitutes. Original packet bytes remain unchanged; this addendum supersedes their open-decision flags.

All coordinates top-left in pt. Candidate paths below are reserved, not files that already exist. No default renderer switch until individually accepted. Keep approved source masters and old proofs byte-identical. Render to a separately versioned proof directory.

| Commission | Slot x,y,w,h pt | Existing integration seam | Reserved candidate |
|---|---|---|---|
| AD-P03-01 | 14,278,470,300 | Page 3 hero in press_pages.py | replacements/AD-P03-01/v001/art.png |
| AD-P05-01 | 14,262,470,300 | music_scene in press_pages_5_10.py | replacements/AD-P05-01/v001/art.png |
| AD-P06-01 | 14,262,470,300 | shop_scene in press_pages_5_10.py | replacements/AD-P06-01/v001/art.png |
| AD-P07-01 | 14,262,470,300 | classifieds_board in press_pages_5_10.py | replacements/AD-P07-01/v001/art.png |
| AD-P09-01 | 22,676,476,248 | seagullotine-panel.svg via styled-v1/build_html.py | replacements/AD-P09-01/v001/source_raster.png |
| AD-P10-01 | 19.5,283.5,289,303 | collector frame in press_pages_5_10.py | replacements/AD-P10-01/v001/cap-002.png |

Page 3/5/6/7 art target 1958×1250 px. Page 9 edit the 1536×1024 source at native geometry; 1983×1033 is the placed panel target, not a mandate to distort source aspect ratio. Page 10 framed target 1204×1262 px plus separate transparent cap. Record actual pixels, effective print resolution and any crop; no silent stretching/upscaling. All versions need source digest, candidate digest, generation/edit note, rights/approval status, placement and actual-size render evidence.

## Commission addenda

- AD-P09-01: exact source raster in transfer packet. Correct CANAL STREET to PORTLAND BELOW; Tony's PIZZA / 2 CANAL ST. to fictional CLIP & SAVE card; MANHATTAN SEWER DIVISION plaque to UP turtle-shell mark. Replace subway-style map with fictional utility/service tunnel map. Retain Mystery Chamber headline, character and composition. Require comparison outside edited regions; do not claim pixel identity without verification.
- AD-P10-01: continuous No. 002 PORTLAND; maritime/municipal-inspired fictional cast pattern, e.g. wave-and-bell motif as a candidate, not a locked design. No. 001 unchanged. Distinguish fictional collectible from real infrastructure; no official seal or unverified lore claim.
- AD-P06-01: generic sandwich counter, no Shamos attribution, family portraits, real signage or logo. Copy hold remains until verification.
- Other packets retain their established content/quiet zones and canonical constraints.

## Integration gate

1. Receive candidate and note; verify exact identity, file dimensions, checksum and source retention.
2. Editor approves art independently of press treatment. Check legibility, crop, caption/overlay clearances and canon.
3. On separate versioned branch, wire only accepted candidate to its named slot; render page and compare all other content. Preserve puzzle source and solving ink. No global treatment until B2 accepted.
4. Run relevant content, geometry and puzzle validators; produce actual-size proof and obtain separate print/editorial approval. Never auto-promote or overwrite source masters.

Status: integration points documented; no replacement images received, no renderer modifications.
