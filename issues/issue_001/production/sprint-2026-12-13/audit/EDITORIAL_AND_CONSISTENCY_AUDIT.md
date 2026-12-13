# Issue 001 final editorial, canon and consistency audit (2026-12-13)

HQ "Completion Sprint Continuation" (2026-12-13), items 1 and 2. **Audit only: no copy, advertisement, puzzle or
artwork was changed.** Every finding that needs an editorial call is listed for HQ as a decision (decision numbers continue the
closure register's "Consolidated decisions waiting on HQ" list, revision 5).

## What was read

The printed text of the ten pages as they stand in the sprint candidate set (sources and SHA-256 below), checked against
the content inventories under `content/` (advertisements 20, calendar 50, classifieds 50, polls 20), the letters
revision `content/letters/revisions/LTR-010.up019.json`, `world/businesses/FLAGSHIP_BUSINESSES.md`,
`issues/issue_001/production/up-018/FICTIONAL_BUSINESS_PROPOSALS.md`, `up-018/LTR-010_VERIFICATION.md` and
`up-019/CROSSWORD_DEPENDENCY_FINDING.md`. Ad artwork is image-only; its business names come from the file names and
the ad inventory. Page 9 is image-only (its text lives in the component SVGs) and was read from those files.

| Page | Source read | SHA-256 |
|---|---|---|
| 1 | `page-1-portland/v004/issue_001_page_1_portland_candidate_v004.html` | `3cdc5ad8…a19f` |
| 2 | `pages-2-3/issue_001_page_2_city_beat.html` | `92e24cb4…cc8e` |
| 3 | `sprint-2026-12-13/pages/issue_001_page_3_neighborhood_watch_art_candidate_up020.html` | `6a00c76e…05d` |
| 4 | `page-4/issue_001_page_4_editorial_opinion.html` | `666fd88a…f49` |
| 5 | `sprint-2026-12-13/pages/issue_001_page_5_arts_music_entertainment_art_candidate_up020.html` | `0c66beb4…ff6b` |
| 6 | `sprint-2026-12-13/pages/issue_001_page_6_business_neighborhood_life_art_candidate_up020.html` | `92b47760…1ba8` |
| 7 | `sprint-2026-12-13/pages/issue_001_page_7_community_classifieds_art_candidate_up020.html` | `61d2340d…a068` |
| 8 | `puzzle-dojo/styled-v1/issue_001_page_8_puzzle_dojo_styled.html` | `c324c054…5483` |
| 9 | `puzzle-dojo/styled-v1/issue_001_page_9_puzzle_dojo_styled.html` | `aa4d4700…1cd0` |
| 10 | `pages-5-10/issue_001_page_10_back_page.html` | `cafbbaa0…f5f0` |

## A. Editorial and story consistency

| # | Page(s) | Finding | Printed text | Decision for HQ |
|---|---|---|---|---|
| A1 | 1 | Dangling reference. The lead's sentence is lifted from Page 3, where "Foot Clan" is introduced first. On Page 1 nothing before it names a group or a name. | P1: "The newsroom has not confirmed that such a group caused these incidents—or that the name identifies a real organization at all." "Foot Clan" first appears later, in the box below. | Decision 14: reword the P1 sentence or bring the "Foot Clan" sentence in ahead of it. |
| A2 | 1, 2, 3 | Two witness accounts at the waterfront are never reconciled. P1 and P2 give two residents at a "locked waterfront service entrance" (four people vs "maybe two"). P3's ledger of the same approach lists only the shopkeeper (two sets of steps, three marks); its four-figure account is at the green-lamp approach. A reader can read P1's deck "Four people, or maybe two." as the waterfront door and P3 as contradicting it. | P1 deck and l.23; P2 l.22; P3 l.19 to 21 | Decision 15: confirm both accounts stand, and whether P3 should mention the residents' account. |
| A3 | 1, 3 | "black clothing" in the What We Know box vs "dark clothing" / "dark work cloth" in the body. | P1 and P3 box: "the black clothing matches"; body: "dark clothing", "common dark work cloth" | Decision 16: one word in both. |
| A4 | 2 | Pencil note does not match the quote it echoes. | Quote: "Louder is not clearer." Note: "LOUDER IS NOT CLOSER." | Decision 17: intended wordplay or a slip? |
| A5 | 2 vs 1 and others | Style: "Page One" on Page 2; every other cross-reference uses "Page 1" / "Page 3". | P2 copy | Decision 18 (style only). |
| A6 | 6 | Pull quote credited "— D. K." with no D. K. on the page. It is the first sentence of the fictional LTR-010 revision (UP-019), whose letter is not printed in Issue 001. | P6: "Harbor Wrap & Roll wraps an Italian for travel." — D. K. | Decision 19: keep the initials, credit "a reader", or drop the credit. |
| A8 | 1 | The Page 1 "READER POLLS" pointer omits the disclaimer every page poll carries ("Informal reader poll. Unofficial and nonbinding."). Low risk, as Page 1 carries no ballot. | P1 l.55 | None needed unless HQ wants it identical. |

Checked and consistent (no action): Front Page v004 banner "THREE MARKS ARE NOT THREE PEOPLE." matches the P3 quote and
P3 pull line; no page other than Page 8 prints the Pizza Cipher answer; "See THREE CORRIDORS, Page 3." points to the
P3 headline; June recurs in her role (P2 steward, P7); the bench letter (P4) and the Back Page editorial (P10) agree; Sewer Cap numbering follows HQ's ER-12 ruling (No. 001 on Pages 1 and 9, No. 002 on Page 10, whose art is the outstanding AD-P10-01);
the motto "We're all looking for a place to land." is printed exactly as `CITY_BEAT_PLAN.md` requires.

## B. Portland canon and businesses

| # | Finding | Status |
|---|---|---|
| B1 | "Zory's Donuts" in P2 copy vs the approved ad "Tony's Donuts" (P1). Known since UP-019 (ER-14). | Open: Decision 9 (ER-14). |
| B2 | The Crust Bucket appears in P3 copy (midnight orders, framed as "not an identification") and in P6 copy, beside its approved ad (P1). The copy is careful, but it ties an advertiser to a crime-watch story. | Open: Decision 9 (ER-14). |
| B3 | Ad "The Gull & Ladle" sits on P6 beside the fictional "The Wandering Gull Tap" feature. Known since UP-019. | Open: Decision 9 (ER-14). |
| B4 | Crossword 7-Across BEAR, "Great Lost ___ (restaurant and bar)", names a real Portland establishment after its P6 feature was replaced by a fictional one. UP-019 found the clue independently supported and left it; it is the only real-business reference left in the puzzles. | Open: Decision 22 (keep, or replace in a future grid with full puzzle re-validation; no puzzle change proposed now). |
| B5 | Approved ads in the inventory name real Portland businesses (Quality Shop, Great Lost Bear, Tony's Donuts). They are approved inventory and are not printed in editorial copy except as above. Page 7 also carries the approved ad "Quality Cuts", whose name sits close to Quality Shop. | Information; no decision unless HQ wants one. |

## C. Calendar, classifieds and polls

Printed: 14 calendar listings (P2 four, P5 six, P7 four), 5 reader polls (P4, P5, P6, P7, P10: POL-010, POL-012,
POL-013, POL-017, POL-008) and 20 classifieds (CLS-001, 002, 004, 006, 008, 012, 013, 015, 018, 019, 020, 021, 022, 024,
026, 028, 033, 035, 042, 046). The calendar inventory leaves day, time and place as `{{verified_location}}`-style
placeholders, so the days and rooms on the page are the relative schedules proposed under ER-05 and ER-06 (UP-018,
"proposed editorial text awaiting editor approval", consolidated decision 10). The conflicts below are input to that
review.

| # | Finding | Printed text | Decision |
|---|---|---|---|
| C1 | Same group, same evening, two places. | P2: "TUESDAY, EARLY EVENING — LANTERN REPAIR HOUR. Press drop workbench; hosted by June and the repair table." P7: "MENDING CIRCLE. Tuesday, after the evening bell. Volunteer repair table, green-lamp community room." | Decision 20 |
| C2 | Green-lamp community room double-booked on Thursday evening. | P2: "THURSDAY, SEVEN BELLS — LOCAL HISTORY LISTENING HOUR." P5: "NEIGHBORHOOD CHORUS REHEARSAL. Thursday, after the evening bell." | Decision 20 |
| C3 | Saturday in the same room runs four events back to back, with no end times: Paperback Swap one bell before noon (P7), Open Sketch Table one bell after noon (P5), Fog-Safety Talk two bells after noon (P2), Closing-Time Singalong at closing time (P5). Not a clash as printed, but tight. | as quoted | Information |
| C4 | Soup timing: P7's pull quote (classified CLS-018) is a soup-pot circle "for neighbors who cook too much on Sundays", printed above a Thursday "SOUP EXCHANGE". | P7 l.11, l.40 | Decision 20 |
| C5 | Day naming: P7 "First day of the week, morning bell" is the only listing without a weekday name, and readers may read it as Sunday or Monday. P2's Sunday storm-drain cleanup meets at the same Harbor Steps notice board. | P7 l.41 | Decision 20 |
| C6 | Time system: listings use bells ("one bell after noon", "after the evening bell", "seven bells"); the P5 poll (POL-012, approved) uses clock hours "Before eight / Before ten". "Seven bells" also reads like a clock hour. | P5 l.41, 42; P2 l.28 | Decision 21 (style rule for times) |
| C7 | Press drop naming varies: "staffed press drop" (P3), "press drop" (P1, P2), "press drop workbench" (P2, P5), "Press counter" (P7 lost and found). | as quoted | Decision 21 |

Checked and consistent: every printed poll sends ballots to the same drop box ("green-lamp community room") with the
same instruction; every poll's options match inventory (P4 sets them in capitals); all 20 printed classifieds match
inventory word for word. One small difference: inventory's poll disclaimer is "Informal reader poll; not a scientific
sample." while the pages print "Informal reader poll. Unofficial and nonbinding." (shared page furniture, `up018.POLL`).
