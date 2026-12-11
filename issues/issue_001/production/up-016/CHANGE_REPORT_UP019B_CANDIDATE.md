# UP-019 page-by-page change report (editorial closure, Portland Front Page CANDIDATE in slot 1)

**Interim:** the consolidated Figma handoff (ten-page contact sheet, layout refinements, editable candidates) has NOT been received, so Figma layout refinements are not applied. UP-016A editorial closure IS applied (Page 2 accepted wording; Page 6 subtractive revision). This proof is the current production state plus the one nonblocked editorial correction. It is not a final-edition proof, not print-ready and not a publication approval.

Method: SHA-256 of each page file is compared with the UP-015 baseline (the page files handed to Figma, built from commit edc079f); pages whose hash differs are pixel-compared (share of pixels differing by more than 40/255).

| Page | Department | File identical to UP-015 baseline | Area changed | Changed region (pt) | Change |
|---|---|---|---|---|---|
| 1 | Front Page: Portland CANDIDATE v003 (review only; Golden Image still locked) | NO | 100.00% | none | UP-019 sec.2: SEPARATE Portland Front Page candidate v003 (v002 plus the HQ-accepted AD-P01-01 v001 art) (HQ visual approval required). Not the authoritative Page One. |
| 2 | City Beat | NO | 1.39% | (24, 318, 767, 1047) | UP-019 sec.7: development language removed from the weather line, Harbor Steps notice and delay note; provenance moved to the publication notice. |
| 3 | Crime & Neighborhood Watch | YES | 0.00% | none | UP-019: no visible change (rendered pixels identical). The HTML master was rebuilt and now embeds the same fonts as the other pages. The 'Confirmed' wording change applies to the Front Page candidate only. |
| 4 | Editorial & Opinion | NO | 0.74% | (532, 855, 766, 1069) | UP-018 ER-07/08: Reader Poll now uses the shared instruction, green-lamp community room drop box and 'Informal reader poll. Unofficial and nonbinding.' |
| 5 | Arts, Music & Entertainment | NO | 10.82% | (13, 136, 766, 1095) | UP-019 sec.5/6: 'Closing Time, Together' integrated, CAL-050 in the arts listing, invitation printed once per box, AD-P05-01 slot and ads kept. |
| 6 | Business & Neighborhood Life | NO | 2.31% | (18, 216, 765, 1008) | UP-019 sec.3/4: Harbor Wrap & Roll replaces the Quality Shop feature and quotation (ER-10 closed); The Wandering Gull Tap replaces the Great Lost Bear feature. |
| 7 | Community & Classifieds | NO | 1.74% | (540, 642, 766, 1090) | UP-019 sec.6: invitation line printed once in the principal Community Calendar box. |
| 8 | Puzzle Dojo (styled) | NO | 2.03% | (0, 0, 791, 1223) | UP-016C D2/D3: thin masthead rule #171812 -> #8C2118; footer strip #171812 -> #143F2C (styled-v1 overlay). Protected ink layer 0 px different; block-mean metric (grain re-rolls). |
| 9 | Puzzle Dojo (styled) | NO | 3.72% | (0, 0, 791, 1223) | UP-016C D2/D3 (same two colours). Approved ad slot regions 0 px different. |
| 10 | Back Page | NO | 17.19% | (14, 267, 777, 1095) | UP-019 sec.8: Portland Harbor No. 002 frame, polished collector lore, Field Notes feature, publication notice; no working title. |

Page 1 is resampled from 1024x1536 to the 2112x3264 proof size (stretch to fit, as in UP-012A); the Golden Image file is untouched.
Pages 8-9 are the current styled renders (validators below); Page 2 differs only by the UP-019 copy edits where listed (B2 remains provisional; fog illustration remains a proof crop).

Output files (git-ignored build output, regenerate with tools/build_integration_proof.py): `issue_001_integration_proof_up019b_candidate.pdf`, `issue_001_integration_proof_up019b_candidate_contact_sheet.jpg`. Proof PDF SHA-256 `9171b7a6637cbf8efb1f2bcfd83a6ef5dfa8d6d075bc9ef3954d5d7382df16ad`.
