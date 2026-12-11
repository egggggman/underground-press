# Missing or unavailable dependencies

| Item | Status | Evidence / consequence |
|---|---|---|
| Higher-resolution Golden Image original | MISSING | The repository holds only the 1024 x 1536 PNG (git history shows a single version since commit 85c3246). No DPI metadata. HQ must supply any larger original. |
| Golden Image generation record (tool/prompt) | MISSING | Not recorded in the repository. |
| Live-text editable SVG of Page 2 | NOT AVAILABLE | The source is an HTML master. The SVG supplied is PDF-derived: text is outlined glyphs, filters may be flattened. Use `layout/page2_elements.json` and `page2_text_blocks.csv` (exact text, boxes, type specs) to rebuild live text in Figma. |
| Full TTF/OTF font sources | NOT INCLUDED | Only Latin WOFF subsets (git-ignored build output) are supplied. All four families are in Figma's built-in Google Fonts library. |
| Replacement artwork for the six commissions | NOT YET EXISTING | Packets are drafts; the ChatGPT Seagullotine candidate is to be supplied by HQ and was not recreated. |
| Approved Page 2 article copy sign-off | NOT RECORDED | Copy is HQ "provisionally accepted" at UP-004; no publication approval exists. |
| Advertiser rights / clearance records | NOT IN REPOSITORY | Only approval and handoff records in design-system/ad-library. |
| Final ad placement | PENDING | Editorial decision outstanding. |
| Human playtest, print proof, print and publication approval | PENDING | Nothing in this package approves any of them. |
| Page 1 as 2112 x 3264 | N/A | Supplied natively at 1024 x 1536; the UP-012A proof PDF contains a resampled copy. |
