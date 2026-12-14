# Crossword vocabulary provenance (Original v1, seed 1991)

Per-entry record for the 29 entries used in the printed grid. Full vocabulary: `tools/data/crossword_vocab.psv` (496 entries: 440 general, 33 local, 23 lore). Source column lists canon files that mention the term (keyword search, not an editorial sign-off). All lore entries are now located in canon files (UP-012A); editorial confirmation is still PENDING. Clues are original wording; none copied from published crosswords.

| Entry | Answer | Clue | Kind | Basis / canon files |
|---|---|---|---|---|
| 1A | TUB | Bath basin | general | common-knowledge definition written fresh; no copied crossword clue |
| 6A | MARKET | Place to shop | general | common-knowledge definition written fresh; no copied crossword clue |
| 7A | BEAR | Great Lost ___ (restaurant and bar) | lore | world/WORLD_BIBLE.md, world/businesses/FLAGSHIP_BUSINESSES.md, docs/BUSINESS_BIBLE.md |
| 9A | SON | Male child | general | common-knowledge definition written fresh; no copied crossword clue |
| 10A | LIGHT | Brightness | general | common-knowledge definition written fresh; no copied crossword clue |
| 11A | SPA | Relaxing resort | general | common-knowledge definition written fresh; no copied crossword clue |
| 13A | EVERYBODY | "Contributors ___," says the standing credit | lore | docs/CANON.md (item 8: standing credit) and docs/NEWSROOM_CHARTER.md line 42 (located UP-012A) |
| 15A | APE | Gorilla or chimp | general | common-knowledge definition written fresh; no copied crossword clue |
| 16A | LAND | Motto: "We're all looking for a place to ___" | lore | issues/issue_001/CITY_BEAT_PLAN.md |
| 18A | COUPON | Rotating pizza savings clipped from the paper | lore | world/WORLD_BIBLE.md, world/businesses/FLAGSHIP_BUSINESSES.md, docs/BUSINESS_BIBLE.md |
| 21A | MYRTLE | Hissy neighborhood cat whose ink mark authenticates the paper | lore | world/WORLD_BIBLE.md, design-system/ad-library/README.md, issues/issue_001/production/pages-5-10/SELECTIONS.md |
| 23A | COIN | Change in your pocket | general | common-knowledge definition written fresh; no copied crossword clue |
| 24A | EDGE | Border | general | common-knowledge definition written fresh; no copied crossword clue |
| 25A | LAMP | Green ___ community room, listed in the City Beat calendar | lore | issues/issue_001/production/city-beat/COPY.md (Page 2 calendar: 'Green-lamp community room', printed); clue revised by HQ Decision 23, 2026-12-14 |
| 2D | BEE | Honey maker | general | common-knowledge definition written fresh; no copied crossword clue |
| 3D | TAR | Road paving material | general | common-knowledge definition written fresh; no copied crossword clue |
| 4D | EARN | Make money | general | common-knowledge definition written fresh; no copied crossword clue |
| 5D | JET | Fast plane | general | common-knowledge definition written fresh; no copied crossword clue |
| 7D | BELL | Fog signal that rings | local | issues/issue_001/production/pages-5-10/SELECTIONS.md, issues/issue_001/CITY_BEAT_PLAN.md |
| 8D | TEA | Hot brew | general | common-knowledge definition written fresh; no copied crossword clue |
| 9D | STORMDRAIN | Underground passage for street runoff | lore | world/WORLD_BIBLE.md, issues/issue_001/CITY_BEAT_PLAN.md |
| 11D | SKY | Blue overhead | general | common-knowledge definition written fresh; no copied crossword clue |
| 12D | NOBODY | "Published by ___," says the standing credit | lore | docs/CANON.md (item 8: standing credit) and docs/NEWSROOM_CHARTER.md line 42 (located UP-012A) |
| 13D | EEL | Slippery swimmer | general | common-knowledge definition written fresh; no copied crossword clue |
| 14D | TUNNEL | Dug route through a hill or under a street | lore | world/WORLD_BIBLE.md |
| 17D | ALICE | Bored black fly who eavesdrops on the neighborhood | lore | world/WORLD_BIBLE.md, issues/issue_001/production/pages-5-10/SELECTIONS.md |
| 19D | PET | Household animal | general | common-knowledge definition written fresh; no copied crossword clue |
| 20D | HIDE | Conceal | general | common-knowledge definition written fresh; no copied crossword clue |
| 22D | RAM | Male sheep | general | common-knowledge definition written fresh; no copied crossword clue |

Status: provenance recorded; human/editorial confirmation PENDING. Not approved for publication.

## Unused lore entries in the vocabulary (not printed in Issue 001)
Keyword search of canon files only; entries marked NOT LOCATED must not be used in a future grid until confirmed.

| Answer | Clue | Canon files |
|---|---|---|
| CRUSTBUCKET | Pizza shop that replaced Tony's Pizza | design-system/ad-library/README.md, docs/BUSINESS_BIBLE.md, docs/CANON.md |
| QUALITYSHOP | Shamos family sandwich institution | design-system/ad-library/README.md, docs/BUSINESS_BIBLE.md, docs/CANON.md |
| TONYSDONUTS | Morning shop with rotating donut specials | design-system/ad-library/README.md |
| UNDERGROUND | Beneath the streets, where this paper is published | design-system/ad-library/README.md, docs/BUSINESS_BIBLE.md, docs/CANON.md |
| CASSIOPEIA | Neighbor certain her repurposed garbage beats everyone's | world/WORLD_BIBLE.md |
| SHAMOS | Family behind Quality Shop | design-system/ad-library/README.md, docs/BUSINESS_BIBLE.md, docs/CANON.md |
| RANCH | Great Lost Bear's legendary dressing | docs/BUSINESS_BIBLE.md, world/WORLD_BIBLE.md, world/businesses/FLAGSHIP_BUSINESSES.md |
| ITALIAN | Style of Quality Shop's outstanding sandwiches | docs/BUSINESS_BIBLE.md, docs/CANON.md, world/WORLD_BIBLE.md |
| SANDWICH | Quality Shop specialty | docs/BUSINESS_BIBLE.md, docs/CANON.md, world/WORLD_BIBLE.md |
| BASEMENT | Forgotten room below a building | docs/NEWSROOM_CHARTER.md, world/WORLD_BIBLE.md |
| HANDBILL | Flyer a harbor wind sends flying | NOT LOCATED - do not use until confirmed |
| DONUT | Fried ring with a hole | design-system/ad-library/README.md, docs/BUSINESS_BIBLE.md, world/WORLD_BIBLE.md |
| PIZZA | Pie with a crust | docs/BUSINESS_BIBLE.md, docs/CANON.md, world/WORLD_BIBLE.md |

Local (33) and general (440) entries carry no canon claim: local = generic Maine flavour, general = common-knowledge definitions written fresh.

## Revision 2026-12-14 (HQ Decision 23)

25A LAMP: the clue "Green one marks a meeting spot in the classifieds" cited CLS-016, which Issue 001 does not print
(sprint audit, 2026-12-13). HQ ruled the replacement "Green ___ community room, listed in the City Beat calendar".
The Page 2 calendar prints "Green-lamp community room" (Fog-safety talk, Local History Listening Hour). Answer, letter
count, crossings and grid are unchanged (validate_puzzle_original.py 39/39). Earlier wording kept in git history and in
the original-v1 ANSWER_KEYS.md / PDFs, which are the v1 playtest pack. Current pack: ../playtest-v2-2026-12-14/.
7A BEAR kept with its existing provenance (HQ Decision 22).
