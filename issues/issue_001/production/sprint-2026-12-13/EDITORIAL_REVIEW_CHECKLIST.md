# Issue 001 final editorial review checklist

Prepared for the HQ Completion Sprint (2026-12-13), section E. A working checklist for HQ's final read of the ten-page
proof. Production fills nothing in on HQ's behalf: every box is HQ's to tick. Items already decided on file are listed
as such so they are not reopened.

How to use: read the ten-page proof at 100% (11 x 17 in). For each page, tick the general checks, then answer the
page's open decisions. Record answers in `closure/` (closure register items 5, 6 and 11).

## A. Decisions waiting on HQ (answer these first; each changes a page)

| # | Decision | Page | Options as prepared | Where on file |
|---|---|---|---|---|
| A1 | Accept Front Page candidate v004 (banner THREE MARKS ARE NOT THREE PEOPLE.) | 1 | accept / revise | `page-1-portland/v004/V004_NOTES.md`; closure items 2 and 3 |
| A2 | Front Page candidate vs the locked Golden Image as Page One (ER-01, ER-02 contingency) | 1, 2 | candidate / Golden Image | `up-018/revisions/PAGE2.CONTINGENT.md` |
| A3 | Acceptance 002 (Pages 05, 06, 07) and 003 (Page 03) recorded 2026-12-13; checksums verified; approval records written. CLOSED | 3, 5, 6, 7 | none | `sprint-2026-12-13/directives/HQ_ART_ACCEPTANCE_002_003.md` |
| A4 | Page 03 caption strip in the art: leave the cream band empty, or set overlay text | 3 | empty / supply words | same |
| A5 | Page 07 pull-quote in the art's quiet right 18% | 7 | none / supply words | same |
| A6 | Page 05 baked-in wear and bright lamps; Page 06 scale past left safe margin; Page 07 no distinct fresh card. CLOSED: accepted in Acceptance 002 | 5, 6, 7 | none | `art-desk/intake-2026-12-12` reports |
| A7 | Page 03 v003: soft bumps on the shadow mass, body shadow behind the railing, faint left seam. CLOSED: accepted in Acceptance 003 | 3 | none | `replacements/AD-P03-01/v003/intake_review.md` |
| A8 | Page 09 Seagullotine R1 lettering (PORTLAND BELOW): serifs, olive vs cream, faint smudges | 9 | accept / redo | Page 09 thread; PR #42 |
| A9 | The Crust Bucket named in copy on Pages 3 and 6 and as an approved Front Page ad (ER-14 residual) | 1, 3, 6 | keep / rename in copy | closure item 6 |
| A10 | "Zory's Donuts" in Page 2 copy vs the approved "Tony's Donuts" ad | 2 | keep both / align | closure item 6 |
| A11 | Approved ad "The Gull & Ladle" near "The Wandering Gull Tap" on Page 6 | 6 | keep / note | closure item 6 |
| A12 | Proposed schedule, location and drop-box wording (ER-05 to ER-09) | 4, 5, 7, 10 | approve / revise | `up-019/revisions/` |
| A13 | Pizza Cipher destination THE GREEN LAMP (replaced the unsupported CANAL STREET) | 8-9 | keep / choose another canon-safe destination | `original-v1/STATUS.json` |
| A14 | Crossword clue wording, freeform grid, 7-Across BEAR | 8-9 | accept / revise (after playtest) | `CROSSWORD_PROVENANCE.md`, `up-019/CROSSWORD_DEPENDENCY_FINDING.md` |
| A15 | RPR-002 press-grain disposition: promote the isolated stream or keep B2 | all | promote / keep | `up-018/RPR-002_EVIDENCE.md` |
| A16 | Golden Image vs Page One execution benchmark labels; `page_contract.json` key name | n/a | accept labels / rename key | `closure/VISUAL_ASSET_LABELS.json` |

Already decided on file, not reopened: ER-10 closed (UP-019); RPR-001 and RPR-003 closed; Page 02 fog art accepted
(ER-13); AD-P01-01 art accepted; Page 03 v002 exceptions (20.4% caption space, cream perimeter and gutters, drawn wear,
red markings) accepted by HQ on 2026-12-12.

## B. General checks for every page

- [ ] No development or production language in printed copy (no placeholder markers, gap notes, "draft" or "candidate" wording)
      except the labelled Page 10 placeholder and the publication notice. `tools/validate_up019.py` is the technical check.
- [ ] Every business, person and place named is fictional or cleared (ER-14 policy); no real-city signage in art.
- [ ] Dates and times are relative or consistent with the issue date; the calendar, polls and next-issue box agree.
- [ ] Cross-references ("see Page N") point at the right page in the ten-page map.
- [ ] Captions match the art actually placed (Pages 3, 5, 6, 7 now carry Art Desk art in candidates).
- [ ] Approved advertisements appear as approved, uncropped, and nothing overlaps them.
- [ ] Headlines, decks and bylines: spelling, capitalisation, house style.
- [ ] Nothing on the page gives away a puzzle answer (the reason for A1).
- [ ] Legible at 100% on newsprint-like paper (also a print-proof item, closure item 12).

## C. Page by page

| Page | Department | In the proof as | Specific checks |
|---|---|---|---|
| 1 | Front Page | Portland candidate v004 (review only) | banner text; index and page references (ER-03); date, price, volume, edition (ER-04); AD-P01-01 art |
| 2 | City Beat | authoritative | Zory's/Tony's (A10); fog art (accepted); "see Page One" sentence (ER-02) |
| 3 | Crime & Neighborhood Watch | art candidate, art accepted (003) | caption strip (A4); at printed size: seam, latch scratch, shadow ambiguity, caption placement, texture (Acceptance 003); Crust Bucket (A9); article premise: the paper does not establish a count |
| 4 | Editorial & Opinion | authoritative | reader poll wording and drop box (ER-07, ER-08); letters as in-world fiction (ER-11) |
| 5 | Arts, Music & Entertainment | art candidate, art accepted (002) | cumulative texture at physical proof (Acceptance 002); CAL-050 listing; invitation printed once |
| 6 | Business & Neighborhood Life | art candidate, art accepted (002) | deli scale recognizable at printed size (Acceptance 002); Harbor Wrap & Roll copy (ER-10 closed); Crust Bucket (A9); Gull names (A11) |
| 7 | Community & Classifieds | art candidate, art accepted (002) | pull-quote (A5); ink #171812 protected, readability and cork texture at actual size (Acceptance 002); calendar (ER-05, ER-06) |
| 8 | Puzzle Dojo | styled render | clue list matches the grid; playtest findings (A14) |
| 9 | Puzzle Dojo | styled render; Seagullotine raster with four regions awaiting correction | AD-P09-01 regions (CANAL STREET sign, pizza poster, sewer plaque, subway map) are known non-canon until the patches land (A8) |
| 10 | Back Page | authoritative; Portland Harbor No. 002 is a labelled placeholder | "ARTWORK PENDING" placeholder visible and never read as final art; cap lore (ER-12); next-issue box (ER-09) |

## D. Sign-off (HQ only)

Editorial review complete: ________ (HQ)   Date: ________

This sign-off is editorial only. Visual acceptance, print acceptance and publication authorization are separate.
