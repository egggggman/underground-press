# UP-016 page-by-page change report (INTERIM integration proof)

**Interim:** the consolidated Figma handoff (ten-page contact sheet, layout refinements, editable candidates) has NOT been received, so Figma layout refinements are not applied. UP-016A editorial closure IS applied (Page 2 accepted wording; Page 6 subtractive revision). This proof is the current production state plus the one nonblocked editorial correction. It is not a final-edition proof, not print-ready and not a publication approval.

Method: SHA-256 of each page file is compared with the UP-015 baseline (the page files handed to Figma, built from commit edc079f); pages whose hash differs are pixel-compared (share of pixels differing by more than 40/255).

| Page | Department | File identical to UP-015 baseline | Area changed | Changed region (pt) | Change |
|---|---|---|---|---|---|
| 1 | Front Page (Golden Image, locked) | YES | 0.00% | none | None. Page One locked (resampled for the proof only). |
| 2 | City Beat | NO | 0.74% | (410, 942, 766, 1047) | Neighborhood Notes item BEFORE THE CITY IS READY: HQ-accepted wording (At Zory’s Donuts ...) applied via versioned revision; article only, Tony’s Donuts ads untouched (UP-016A). |
| 3 | Crime & Neighborhood Watch | YES | 0.00% | none | No change. Figma refinements pending receipt. |
| 4 | Editorial & Opinion | YES | 0.00% | none | No change. Figma refinements pending receipt. |
| 5 | Arts, Music & Entertainment | YES | 0.00% | none | No change. Figma refinements pending receipt. |
| 6 | Business & Neighborhood Life | NO | 0.56% | (13, 216, 747, 244) | Lead dek: Shamos-family/institution/Italian-sandwich claim and the ownership/reputation sentence removed (subtractive; accepted by HQ in UP-016A; content/business_spotlights/revisions/BSP-002.up016.json). Nothing else on the page changed. |
| 7 | Community & Classifieds | YES | 0.00% | none | No change. Figma refinements pending receipt. |
| 8 | Puzzle Dojo (styled) | YES | 0.00% | none | No change. Figma refinements pending receipt. |
| 9 | Puzzle Dojo (styled) | YES | 0.00% | none | No change. Figma refinements pending receipt. |
| 10 | Back Page | YES | 0.00% | none | No change. Figma refinements pending receipt. |

Page 1 is resampled from 1024x1536 to the 2112x3264 proof size (stretch to fit, as in UP-012A); the Golden Image file is untouched.
Pages 8-9 are the current styled renders (validators below); Page 2 is unchanged (B2 remains provisional; fog illustration remains a proof crop).

Output files (git-ignored build output, regenerate with tools/build_integration_proof.py): `issue_001_integration_proof_up016a.pdf`, `issue_001_integration_proof_up016a_contact_sheet.jpg`. Proof PDF SHA-256 `748137dc6709a19c1b4939890728d9c0bcdf52e8deac258e1b33681922f95484`.
