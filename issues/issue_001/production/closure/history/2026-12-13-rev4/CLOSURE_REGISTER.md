# Issue 001 closure register

The one durable register for closing Issue 001. **Revision 2, 2026-12-13**, under the HQ "Issue 001 Completion Sprint"
directive; revision 3 (2026-12-13T22:45Z) recorded HQ Art Acceptance 002 and 003 and the render environment;
**revision 4, 2026-12-13T23:10Z**, marks Acceptance 002's original approval date UNVERIFIED (HQ correction). Revision 1
(2026-12-12, closure directive) is kept unchanged in `history/2026-12-12/`, revision 2 in `history/2026-12-13-rev2/` and
revision 3 in `history/2026-12-13-rev3/`; the `up-017/`,
`up-018/` and `up-019/` registers and their evidence also stay as they are. Machine-readable copy:
`closure_register.json`. Item 4 labels: `VISUAL_ASSET_LABELS.json`.

- Foundation: PR #40 branch `issue-001/closure-register` at `bdb11b0`. Sprint work: PR #43, branch
  `issue-001/completion-sprint-2026-12-13` at `48cfed1` (stacked on PR #41 `091bbcb`). All of PRs #38 to #44 are drafts
  and not for merge.
- Evidence verified 2026-12-13 against those commits. An item is CLOSED only where repository evidence shows it; nothing
  already resolved was reopened.
- Status words: **CLOSED** (verified by evidence), **READY FOR HQ** (work done, HQ acceptance outstanding), **PREPARED**
  (change built and source-verified; render and HQ acceptance outstanding), **OPEN** (work or a decision outstanding),
  **DEFECT** (open, with a demonstrated defect).
- Gates are separate: art intake, art acceptance, integration, visual acceptance, print acceptance and publication
  authorization. None implies another. Nothing in this register is print approval or publication authorization.

## Summary

| # | Item | Status | Change since revision 1 | Owner | Blocked by |
|---|---|---|---|---|---|
| 1 | Art Desk commissions | OPEN | P03 v003, P05, P06, P07 art accepted (HQ Acceptance 002, 003), checksums verified, approval records written; integrations prepared as versioned candidates | Art Desk (HQ); Production | Page renders (Chromium blocked here); P09 patches R2-R4; P10 art |
| 2 | UP-020A editorial closure | PREPARED | Sprint directive defines UP-020A as the Front Page banner correction; v004 built | Production; HQ (acceptance) | v004 render; HQ visual acceptance |
| 3 | Front Page puzzle-answer disclosure | PREPARED (was DEFECT) | Fixed in candidate v004 (banner-only change, source-verified) | Production; HQ | Same as item 2 |
| 4 | Golden Image vs execution benchmark labels | READY FOR HQ | none | HQ | HQ acceptance of the labels |
| 5 | Final copyedit and Portland canon review | OPEN | Editorial review checklist prepared | Editorial (HQ) | Items 1, 2, 3; HQ review |
| 6 | Business, calendar, classified, poll consistency | OPEN | none | Editorial (HQ) | ER-14 residual names; ER-05 to ER-09 wording |
| 7 | Crossword provenance and human playtest | OPEN | Facilitator guide and results template prepared | Nick (testers); HQ | No playtest results recorded |
| 8 | RPR-001 font reproducibility | CLOSED | none | Production | none |
| 9 | RPR-002 press-render determinism | OPEN | none | HQ | Disposition decision, tied to item 12 |
| 10 | RPR-003 remains closed | CLOSED | none | Production | none |
| 11 | Final ten-page visual review | OPEN | Labelled ten-page proof builder prepared; renders blocked (no Chromium in this environment) | HQ; Production | Renders; items 1, 3, 5, 6 |
| 12 | Actual-size print proof and press treatment | OPEN | none | Nick (print); HQ | Item 11; B2 provisional |
| 13 | Production master, archival manifest, publication authorization | OPEN | none | Production; HQ (authorization) | Items 1 to 12 |

## 1. Art Desk commissions

Full register with checksums: `issues/issue_001/production/sprint-2026-12-13/ART_INTEGRATION_REGISTER.md` (PR #43).
Checksums recomputed 2026-12-13 (`sha256sum -c` of every Art Desk `SHA256SUMS.txt`: all OK).

| Commission | Page | Intake | HQ art acceptance | Integration | Next step / owner |
|---|---|---|---|---|---|
| AD-P01-01 Quick Steps at the Waterfront Door | 1 | PASSED `8fabd6a` | ACCEPTED art-only, `528db376…9c54` (`v001/approval.json`) | Front Page candidates v003 and v004 only | HQ visual decision on v004 |
| AD-P02-01 fog (reference) | 2 | n/a | ACCEPTED (ER-13), `0b9c9fd7…8b32` | Existing placement | Physical print proof (item 12) |
| AD-P03-01 Three Corridors, No Single Story | 3 | v003 R1 PASSED `091bbcb` (0 px outside R1) | ACCEPTED art-only, HQ Acceptance 003 (2026-12-12); checksum verified; `approval.json` written | PREPARED: versioned candidate (PR #43); page master unchanged | Render proof; at printed size: seam, latch scratch, shadow ambiguity, caption placement, texture |
| AD-P05-01 Closing Time, Together | 5 | PASSED `03ead0d` | ACCEPTED art-only, HQ Acceptance 002 (original approval date UNVERIFIED; relayed and recorded 2026-12-13); checksum verified; `approval.json` written | PREPARED: versioned candidate | Render proof; cumulative texture at physical proof |
| AD-P06-01 Wrapped for the Walk Home | 6 | PASSED `03ead0d` | ACCEPTED art-only, HQ Acceptance 002; checksum verified; `approval.json` written | PREPARED: versioned candidate | Render proof; deli scale recognizable at printed size |
| AD-P07-01 In Defense of the Bulletin Board | 7 | PASSED `03ead0d` | ACCEPTED art-only, HQ Acceptance 002; checksum verified; `approval.json` written | PREPARED: versioned candidate | Render proof; protect ink #171812; readability and cork texture at actual size |
| AD-P09-01 The Seagullotine (canon correction) | 9 | Correction package v2 (PR #39, `43dbf10`); patch kit (PR #42, `d4ccc89`). R1 sign patch (PORTLAND BELOW) passed assembly: 3,581 px inside R1, 0 protected px; not committed | Not accepted; R1 lettering awaits HQ | Not started; page keeps the current raster | Art Desk: R2 (coupon), R3 (turtle-shell mark), R4 (utility-tunnel map); HQ: R1 lettering. Page 09 thread owns PRs #39, #42 |
| AD-P10-01 Portland Harbor No. 002 | 10 | AWAITING ART | n/a | Labelled placeholder ("ARTWORK PENDING") stays | Art Desk delivery |
| Pages 4, 8 | 4, 8 | no commissions | | | none |

Art count with Acceptance 002 and 003 on file: 6 of 8 commissions art-approved (P01, P02, P03, P05, P06, P07); P09
(correction) and P10 (art) outstanding. Directive text: `sprint-2026-12-13/directives/HQ_ART_ACCEPTANCE_002_003.md`.

## 2. UP-020A editorial closure

- The sprint directive (2026-12-13, section C) names the Front Page banner replacement as UP-020A. No other UP-020A
  record exists in the repository.
- Implemented as Front Page candidate v004 (`templates/newspaper-pages/press_page1_v004.py`, notes in
  `page-1-portland/v004/V004_NOTES.md`, PR #43). Status PREPARED: the source change is verified; the render and HQ visual
  acceptance are outstanding.

## 3. Front Page puzzle-answer disclosure

- Revision 1 finding stands for v002 and v003: their banner reads MEET BENEATH THE GREEN LAMP AT SEVEN., the CLS-016
  contact line that sources the Pizza Cipher answer and 25-Across LAMP.
- Fix: v004 banner reads THREE MARKS ARE NOT THREE PEOPLE. (the incident-ledger pencil note in
  `neighborhood-watch/COPY.md`; also v001's banner). v001, v002, v003 and the Golden Image untouched; puzzle, answer key
  and classifieds inventory untouched. No other page prints the CLS-016 contact line.
- Evidence (`tools/sprint_2026_12_13_checks.py`, check `v004_html`, PASS): the v004 HTML differs from a fresh v003 build
  only in `<title>` and the banner text; the fresh v003 build is byte-identical to the committed v003 HTML. Check
  `protected` PASS: Golden Image `d424a288…f39d9`; no change since `091bbcb` to v001-v003, the ad library, puzzle data,
  answer keys or classifieds inventory.
- Still to run: `v004_pixels` (every changed pixel inside the banner strip, with environment and press-grain variation
  between a same-session v003 render and the committed v003 reported separately).
- Status: PREPARED. Owner: Production (render), then HQ visual acceptance.

## 4. Golden Image vs execution benchmark checksum labels

Unchanged from revision 1. Status: READY FOR HQ.

## 5. Final copyediting and Portland canon review

- New: `sprint-2026-12-13/EDITORIAL_REVIEW_CHECKLIST.md` (PR #43): the decisions waiting on HQ, general checks for every
  page and page-by-page checks. Production fills nothing in on HQ's behalf.
- Status: OPEN. Owner: Editorial (HQ). Depends on: items 1, 2, 3.

## 6. Fictional business, calendar, classified and poll consistency

Unchanged from revision 1: Crust Bucket (Pages 3, 6 copy; Front Page approved ad), Zory's vs Tony's Donuts (Page 2),
Gull & Ladle near Wandering Gull Tap (Page 6), ER-05 to ER-09 proposed wording. Status: OPEN. Owner: Editorial (HQ).

## 7. Crossword provenance and human Puzzle Dojo playtest

- New: `sprint-2026-12-13/playtest/FACILITATOR_GUIDE.md` and `RESULTS_TEMPLATE.csv` (PR #43). They use the existing
  `original-v1/PLAYTEST_PACK.pdf` (sha256 `9ca01fac…3107`) and `ANSWER_KEYS.pdf` (`054934b9…8597`), which carry the same
  puzzle data as the styled Pages 8-9. Validator 39/39 PASS on 2026-12-13. No puzzle changed.
- Status: OPEN. Owner: Nick (3+ testers, one who rarely solves puzzles); HQ (editorial acceptance).

## 8. RPR-001 font reproducibility

CLOSED (revision 1 evidence stands).

## 9. RPR-002 isolated press-render determinism

Unchanged. Status: OPEN, pending HQ disposition (promote the isolated stream, or keep B2).

## 10. RPR-003 remains closed

CLOSED. The Chromium relocation half still cannot run in this environment (no Playwright); that is an environment limit.

## 11. Final ten-page visual review

- New: `tools/build_sprint_proof.py proof` (PR #43) assembles a ten-page proof with a status label above every page:
  Page 1 CANDIDATE v004; Pages 3, 5, 6, 7 ART INTEGRATION CANDIDATE, PENDING ACCEPTANCE; Page 9 Seagullotine correction
  pending; Page 10 placeholder. Page pixels are not altered. It refuses to build while any page render is missing.
- Not yet built: renders need Playwright, Chromium and fonts.
- Status: OPEN. Owner: HQ. Depends on: items 1, 3, 5, 6.

## 12. Actual-size print proof and press-treatment acceptance

Unchanged. Status: OPEN.

## 13. Production master, archival manifest and publication authorization

Unchanged. Publication NOT AUTHORIZED. Status: OPEN.

## Consolidated decisions waiting on HQ

1. CLOSED 2026-12-13: Acceptance 002 and 003 recorded, checksums verified, approval records written. Open only: Acceptance
   002's original approval date is UNVERIFIED (HQ, 2026-12-13); records show 2026-12-13 only as the relay and
   recording date. HQ can supply the original date.
2. Front Page v004 visual acceptance (UP-020A), and candidate vs Golden Image as Page One (ER-01, ER-02).
3. Page 03 art: leave the cream caption band empty, or supply overlay text.
4. Page 07 art: pull-quote in the quiet right 18%, or none.
5. CLOSED by Acceptance 002: Page 05 wear and lamps, Page 06 cropped scale, Page 07 no distinct fresh card (proof checks remain).
6. CLOSED by Acceptance 003: Page 03 soft shadow contours, body shadow behind the railing, faint left seam; latch scratch still checked at printed size.
7. Page 09 R1 lettering (serifs, olive vs cream, faint smudges); then R2 to R4 from Art Desk.
8. Page 10 Portland Harbor No. 002 art (Art Desk).
9. Crust Bucket naming; Zory's vs Tony's Donuts; Gull & Ladle vs Wandering Gull Tap (ER-14 residual).
10. ER-05 to ER-09 proposed schedule, location and drop-box wording.
11. Pizza Cipher destination THE GREEN LAMP; crossword clue wording and freeform grid (after playtest).
12. RPR-002 disposition.
13. Golden Image vs execution benchmark labels; `page_contract.json` key name.

## Preserved

Revision 1 of this register (`history/2026-12-12/`), historical proofs, approved advertisements, the Golden Image,
Front Page v001-v003 and puzzle geometry are untouched. No Figma work.
