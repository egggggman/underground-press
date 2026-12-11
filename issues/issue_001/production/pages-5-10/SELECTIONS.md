# Issue 001 Pages 5, 6, 7 and 10: proposed editorial selections and gaps

**Status: prototype for review. Selections are PROPOSED for HQ approval (UP-005).** Not final art, not print approval.
Every word is existing `approved-inventory` copy from `content/*/inventory.json`, or text printed on an approved ad. Nothing is
rewritten. Check: `python tools/validate_pages_5_10_content.py` (verbatim by id; no raw placeholders). Build:
`python templates/newspaper-pages/fetch_fonts.py && python templates/newspaper-pages/build_pages_5_10.py`.

Rules applied (carried over from the Page 4 selection in PR #34):
- Items that refer to earlier issues are not used (LTR-004, LTR-011, LTR-013, LTR-016): Issue 001 has no earlier issues.
- Inventory template fields that are unfilled (`{{day}}`, `{{date}}`, `{{time}}`, `{{verified_location}}`, poll response window, next-issue date/teaser/price) are never invented. The page prints a yellow **GAP** tag instead.
- Editorial-instruction sentences inside the business spotlights ("editorial coverage should keep...", "its permanent role is...") are production notes and are not printed.
- No id is used on two pages, and none repeats the official Page 4 selection (PR #34).

## Page 5, Arts, Music & Entertainment
| Slot | Content | Note |
|---|---|---|
| Lead | CAL-050 Closing-time singalong (title + generic invitation) | **Genuine gap:** the inventory holds no arts reporting, reviews or schedules. The lead is a calendar listing. |
| Calendar "On the bill" | CAL-014, CAL-017, CAL-010, CAL-032, CAL-038 | Day/date/time/place unfilled (GAP tags). |
| Notices | CLS-015, CLS-020, CLS-035, CLS-019, CLS-033 | Classifieds with an arts or music angle. |
| Letter / poll | LTR-005, POL-012 | Poll response window unfilled. |
| Ads (approved art, unchanged) | Brine & Grinder Records (v2 crop), Maine Comics & Collectibles (v2), Foghorn Tapes | |
| Art | Vinyl, cassette, microphone: original vector placeholder | Replace when art is commissioned. |

## Page 6, Business & Neighborhood Life
| Slot | Content | Note |
|---|---|---|
| Lead | BSP-002 Wrapped for the Walk Home (Quality Shop), two reported sentences as dek | Verify the Shamos-family and operating details before print (inventory note). |
| Spotlights | BSP-003 Great Lost Bear, BSP-001 The Crust Bucket (two sentences each) | BSP-001 is also an advertiser (large ad on Page 9): the page is labelled a business spotlight, not an ad. HQ may prefer another business. |
| Opinion / letters | EDT-007 Buy the Ordinary Thing Nearby; LTR-002, LTR-009, LTR-019; caption from LTR-010 | |
| Poll | POL-013 | Response window unfilled. |
| Ads | Harbor Heights Hardware, The Gull & Ladle, Portland Pipe & Drain Co. (v2), Coastal Byte Computers (v2) | |
| Art | Awning, counter and wrapped sandwich: original vector placeholder | Quality Shop has no approved logo or art. |
| Not used | BSP-004 Tony's Donuts | Already used on Page 2 (Neighborhood Notes). |

## Page 7, Community & Classifieds
| Slot | Content | Note |
|---|---|---|
| Lead | EDT-002 In Defense of the Bulletin Board (The Seagullotine) | Chosen over LTR-004 (continuity). Opinion-labelled piece on a community page: HQ to confirm. |
| Classifieds | CLS-001, 002, 004, 006, 008, 012, 013, 021, 022, 024, 026, 028, 042, 046 (+ CLS-018 as caption) | 14 of 50 items shown. |
| Calendar | CAL-001, CAL-002, CAL-011 | GAP tags. |
| Poll | POL-017 | |
| Ads | Alice's Alterations, Quality Cuts, Myrtle St. Suds, Seagull Cab Co. | Myrtle St. Suds is illustration-only: the tab carries the business name only. |
| Art | Community noticeboard with category cards: original vector placeholder | |
| Not used | Corrections inventory | Issue 001 has nothing to correct. |

## Page 10, Back Page: Sewer Cap & Community Features
| Slot | Content | Note |
|---|---|---|
| Lead | "This Week's Sewer Cap" (title printed on the approved cap art) | |
| Dominant art | `sewer-cap-portland-001.svg` in a collector's-file frame | **Decision for HQ:** Page 9 already carries this cap (locked). The back page repeats it. Options: keep, or supply a second cap. |
| Collector's file | "#001 - Portland", collector-frame small print | Lore / location note unwritten (GAP tag). |
| Next issue | "Keep one eye on the newsstand." (component text) | Date, teaser, price unfilled (GAP tags). |
| Features | EDT-008 The Bench Is Transit; POL-001, POL-003, POL-008; CAL-044, CAL-046, CAL-020, CAL-049; LTR-012, LTR-008, LTR-006 | |
| Ad | Cassiopeia Books | |

## Page 4 (ALT)
`issue_001_page_4_ALT_*` is an alternate composition built before PR #34 was found (editorial-cartoon art, three Seagullotine
pieces). The official Page 4 is PR #34. The alternate is kept as a preserved iteration and is not part of the proof.

## Ads not placed
Deez Bait (full ad; the coupon is on Page 9), The Snapper's Market (regeneration deferred by HQ), and the three Page 9 / Page One ads.

## Gaps that need people, not code
1. Arts reporting (reviews, schedules, venue copy) for Page 5.
2. Day / date / time / place for every calendar listing; poll response windows and sample sizes; next-issue date, teaser and price.
3. Verification of every letter byline and spotlight detail (inventory notes).
4. Second sewer cap, and lore note for the cap shown.
5. Commissioned or approved art for the placeholder pieces: fog study excepted, all dominant art on Pages 3, 5, 6, 7 is vector placeholder.
6. Puzzle answer keys (Pages 8-9) remain tracked and missing.

## UP-018 update (editorial closure, 2026-12-10)

Page 10 no longer shows the No. 001 art: the cap slot is a labelled placeholder for Sewer Cap **No. 002** (commission AD-P10-01, Art Desk owns the art). Page 9 carries Portland Sewer Cap **No. 001** (existing approved art). The Page 10 calendar, NEXT ISSUE box and POL-001/POL-003 are removed; space is reserved for the collector feature. Page 5 and Page 7 calendars use proposed relative schedules (`issues/issue_001/production/up-018/revisions/`). Retained polls: POL-010, 012, 013, 017, 008. Originals in `content/*/inventory.json` are unchanged.
