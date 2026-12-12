# UP-016C page-by-page change report (Figma integration closed)

**UP-016C:** Figma design integration is complete (UP-016B recovered the native file; the only accepted design deltas were the two Page 8-9 decorative colours, now applied through the production builders). UP-016A editorial closure remains applied. This is a review proof only: not print-ready, not a publication approval, not a final-edition proof.

Method: SHA-256 of each page file is compared with the UP-015 baseline (the page files handed to Figma, built from commit edc079f); pages whose hash differs are pixel-compared (share of pixels differing by more than 40/255).

| Page | Department | File identical to UP-015 baseline | Area changed | Changed region (pt) | Change |
|---|---|---|---|---|---|
| 1 | Front Page (Golden Image, locked) | YES | 0.00% | none | None. Page One locked (resampled for the proof only). |
| 2 | City Beat | NO | 0.74% | (410, 942, 766, 1047) | Neighborhood Notes item BEFORE THE CITY IS READY: HQ-accepted wording (At Zory’s Donuts ...) applied via versioned revision; article only, Tony’s Donuts ads untouched (UP-016A). |
| 3 | Crime & Neighborhood Watch | YES | 0.00% | none | No change. |
| 4 | Editorial & Opinion | YES | 0.00% | none | No change. |
| 5 | Arts, Music & Entertainment | YES | 0.00% | none | No change. |
| 6 | Business & Neighborhood Life | NO | 0.56% | (13, 216, 747, 244) | Lead dek: Shamos-family/institution/Italian-sandwich claim and the ownership/reputation sentence removed (subtractive; accepted by HQ in UP-016A; content/business_spotlights/revisions/BSP-002.up016.json). Nothing else on the page changed. |
| 7 | Community & Classifieds | YES | 0.00% | none | No change. |
| 8 | Puzzle Dojo (styled) | NO | 0.00% | none | UP-016C D2/D3: thin masthead rule #171812 -> #8C2118; footer strip #171812 -> #143F2C (styled-v1 overlay). Protected ink layer 0 px different; block-mean metric (grain re-rolls). |
| 9 | Puzzle Dojo (styled) | NO | 0.00% | none | UP-016C D2/D3 (same two colours). Approved ad slot regions 0 px different. |
| 10 | Back Page | YES | 0.00% | none | No change. |

Page 1 is resampled from 1024x1536 to the 2112x3264 proof size (stretch to fit, as in UP-012A); the Golden Image file is untouched.
Pages 8-9 are the current styled renders (validators below); Page 2 is unchanged (B2 remains provisional; fog illustration remains a proof crop).

Output files (git-ignored build output, regenerate with tools/build_integration_proof.py): `issue_001_integration_proof_up016c.pdf`, `issue_001_integration_proof_up016c_contact_sheet.jpg`. Proof PDF SHA-256 `004174d85db1ec03a2eb74d1dbeb1ab478897f9399b70cb469c7db5635482780`.
