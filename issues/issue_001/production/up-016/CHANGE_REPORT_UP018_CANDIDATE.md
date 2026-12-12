# UP-018 page-by-page change report (editorial closure, Portland Front Page CANDIDATE in slot 1)

**UP-018:** editorial closure applied on top of UP-017 (91bf82f) and the closed Figma integration. Page 1 in the authoritative proof is the permanently locked Golden Image; a separate `_candidate` proof substitutes the Portland Front Page candidate v001, which needs HQ visual approval. Review proof only: not print-ready, not a publication approval; ER-10 (Quality Shop quotation) is UNRESOLVED and blocks publication.

Method: SHA-256 of each page file is compared with the UP-015 baseline (the page files handed to Figma, built from commit edc079f); pages whose hash differs are pixel-compared (share of pixels differing by more than 40/255).

| Page | Department | File identical to UP-015 baseline | Area changed | Changed region (pt) | Change |
|---|---|---|---|---|---|
| 1 | Front Page: Portland CANDIDATE v001 (review only; Golden Image still locked) | NO | 100.00% | none | UP-018 ER-01/02/03/04: SEPARATE Portland Front Page candidate v001 (HQ visual approval required). Not the authoritative Page One. |
| 2 | City Beat | NO | 0.74% | (410, 942, 766, 1047) | Neighborhood Notes item BEFORE THE CITY IS READY: HQ-accepted wording (At Zory’s Donuts ...) applied via versioned revision; article only, Tony’s Donuts ads untouched (UP-016A). |
| 3 | Crime & Neighborhood Watch | YES | 0.00% | none | No change. |
| 4 | Editorial & Opinion | NO | 0.74% | (532, 855, 766, 1069) | UP-018 ER-07/08: Reader Poll now uses the shared instruction, green-lamp community room drop box and 'Informal reader poll. Unofficial and nonbinding.' |
| 5 | Arts, Music & Entertainment | NO | 4.37% | (24, 207, 766, 1081) | UP-018 ER-05/06/07: GAP tags removed; relative schedules at established fictional locations (proposed wording); POL-012 on the shared poll frame. |
| 6 | Business & Neighborhood Life | NO | 0.99% | (13, 216, 765, 1008) | UP-018 ER-07/08: POL-013 on the shared poll frame. BSP-002 / LTR-010 unchanged (ER-10 hold). |
| 7 | Community & Classifieds | NO | 1.75% | (540, 643, 766, 1090) | UP-018 ER-05/06/07: principal Community Calendar (CAL-001/002/011/020) with relative schedules; POL-017 on the shared poll frame. |
| 8 | Puzzle Dojo (styled) | NO | 2.03% | (0, 0, 791, 1223) | UP-016C D2/D3: thin masthead rule #171812 -> #8C2118; footer strip #171812 -> #143F2C (styled-v1 overlay). Protected ink layer 0 px different; block-mean metric (grain re-rolls). |
| 9 | Puzzle Dojo (styled) | NO | 3.72% | (0, 0, 791, 1223) | UP-016C D2/D3 (same two colours). Approved ad slot regions 0 px different. |
| 10 | Back Page | NO | 15.57% | (14, 267, 780, 1095) | UP-018 ER-05/06/07/09/12: calendar, next-issue box and two polls removed; Sewer Cap No. 002 labelled placeholder (AD-P10-01), proposed lore note, reserved collector-feature space. |

Page 1 is resampled from 1024x1536 to the 2112x3264 proof size (stretch to fit, as in UP-012A); the Golden Image file is untouched.
Pages 8-9 are the current styled renders (validators below); Page 2 is unchanged (B2 remains provisional; fog illustration remains a proof crop).

Output files (git-ignored build output, regenerate with tools/build_integration_proof.py): `issue_001_integration_proof_up018_candidate.pdf`, `issue_001_integration_proof_up018_candidate_contact_sheet.jpg`. Proof PDF SHA-256 `2fe18981e9cd36df13b1f4b0ca933189367fed003ff08e21af08fc0ccf23f46d`.
