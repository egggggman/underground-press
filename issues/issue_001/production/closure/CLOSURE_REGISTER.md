# Issue 001 closure register

The one durable register for closing Issue 001. **Revision 2, 2026-12-13**, under the HQ "Issue 001 Completion Sprint"
directive; revision 3 (2026-12-13T22:45Z) recorded HQ Art Acceptance 002 and 003 and the render environment;
revision 4 (2026-12-13T23:10Z) marked Acceptance 002's original approval date UNVERIFIED (HQ correction);
revision 5 (2026-12-13T23:55Z) recorded the continuation audits, the portable rendering handoff and decisions 14 to 23;
**revision 6, 2026-12-14T03:00Z**, records HQ's "Production Execution Continuation": checkout operational, nothing
ruled-on left to apply, the 2026-12-14 validation run and the Windows rendering package;
**revision 7, 2026-12-14T03:40Z**, records HQ's "Production Checkpoint Reconciliation": HQ Art Acceptances 004 and 005
and rulings on decisions 13 to 23 were searched for and not found, Collector's File r4 remains staged on PR #45, the
accepted art checksums are verified in the candidate HTML, and scipy 1.18.1 is installed (press-treatment tests 8/8).
**Revision 8, 2026-12-14T04:45Z**, records HQ's "Issue 001 Production Continuation": Decisions 13 to 23 implemented in
the production sources as candidate 2026-12-14 (PR #43 `f4cb173`); Acceptance 005 blocked (assembled raster not received);
Acceptance 004 text still not recovered.
Revision 1 (2026-12-12, closure
directive) is kept unchanged in `history/2026-12-12/`, revisions 2 to 5 in `history/2026-12-13-rev2/` to
`history/2026-12-13-rev5/`, revision 6 in `history/2026-12-14-rev6/`, revision 7 in `history/2026-12-14-rev7/`; the `up-017/`,
`up-018/` and `up-019/` registers and their evidence also stay as they are. Machine-readable copy:
`closure_register.json`. Item 4 labels: `VISUAL_ASSET_LABELS.json`.

- Foundation: PR #40 branch `issue-001/closure-register` at `bdb11b0`. Sprint work: PR #43, branch
  `issue-001/completion-sprint-2026-12-13` at `f4cb173` (stacked on PR #41 `091bbcb`). Page 10 art intake: PR #45 (another session, `203cf70`). All of
  PRs #38 to #45 are drafts and not for merge.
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
| 1 | Art Desk commissions | OPEN | P03 v003, P05, P06, P07 art accepted (HQ Acceptance 002, 003), checksums verified, approval records written; integrations prepared as versioned candidates | Art Desk (HQ); Production | Page renders (Chromium blocked here; HQ accepted the block); P09 Acceptance 005 raster (dfc9ad16) not received, not integrated; P10 v001 checksum-bound acceptance (PR #45; HQ wording staged as draft) |
| 2 | UP-020A editorial closure | PREPARED | Sprint directive defines UP-020A as the Front Page banner correction; v004 built | Production; HQ (acceptance) | v004 render; HQ visual acceptance |
| 3 | Front Page puzzle-answer disclosure | PREPARED (was DEFECT) | Fixed in candidate v004 (banner-only change, source-verified) | Production; HQ | Same as item 2 |
| 4 | Golden Image vs execution benchmark labels | CLOSED | Decision 13 applied (rev 8): `page_one_execution_benchmark_sha256` and `golden_image_sha256` in page_contract.json, consumers and test updated, PR #43 `f4cb173` | Production | none |
| 5 | Final copyedit and Portland canon review | PREPARED | Decisions 14 to 19 applied after the witness and LTR-010 checks (rev 8, PR #43 `f4cb173`) | Editorial (HQ) | Items 1, 2, 3; HQ review |
| 6 | Business, calendar, classified, poll consistency | PREPARED | Decisions 20 and 21 applied, rooms and weekdays rechecked with no clashes; 22 kept (rev 8, PR #43 `f4cb173`) | Editorial (HQ) | Decisions 9, 10; candidate render |
| 7 | Crossword provenance and human playtest | OPEN | Decision 23 clue applied, geometry unchanged; playtest pack v2 (rev 8, PR #43 `f4cb173`) | Nick (testers); HQ | No playtest results recorded |
| 8 | RPR-001 font reproducibility | CLOSED | none | Production | none |
| 9 | RPR-002 press-render determinism | OPEN | Press-treatment tests pass here (8/8, scipy 1.18.1, 2026-12-14) | HQ | Disposition decision, tied to item 12 |
| 10 | RPR-003 remains closed | CLOSED | none | Production | none |
| 11 | Final ten-page visual review | OPEN | Proof builder prepared; renders blocked (no Chromium here; HQ accepted); Windows rendering package (rev 6) | HQ; Production | Renders; items 1, 3, 5, 6 |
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
| AD-P10-01 Portland Harbor No. 002 | 10 | v001 PASSED intake, draft PR #45 (`203cf70`, another session), art `07321b51…b244`; HQ's revised Collector's File wording staged as a draft beside the unchanged live copy; HQ dispositions on five deviations recorded there, subject to proofing | Not accepted (checksum-bound acceptance pending) | Labelled placeholder ("ARTWORK PENDING") stays | HQ review of v001 (decision 8) |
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

- Revision 5: `sprint-2026-12-13/audit/GOLDEN_IMAGE_LABEL_RECONCILIATION.md` (PR #43) re-verified both hashes on PR #43
  `48cfed1`, `agent/repository-cleanup` `3e2bebd` and `feature/repeatable-newspaper-production` `ddd069d`. The only
  mislabel is `page_contract.json` `benchmark_sha256` (and `assemble_issue_proof.py`, which reads it); every other
  occurrence is labelled correctly. The three-step proposal stands; nothing was renamed.
- Status: READY FOR HQ (decision 13).

## 5. Final copyediting and Portland canon review

- New: `sprint-2026-12-13/EDITORIAL_REVIEW_CHECKLIST.md` (PR #43): the decisions waiting on HQ, general checks for every
  page and page-by-page checks. Production fills nothing in on HQ's behalf.
- Revision 5: `sprint-2026-12-13/audit/EDITORIAL_AND_CONSISTENCY_AUDIT.md` (PR #43) read all ten pages against canon.
  No copy changed. Findings for HQ: decisions 14 to 19 below. Sewer Cap numbering is consistent with ER-12.
- Status: OPEN. Owner: Editorial (HQ). Depends on: items 1, 2, 3.

## 6. Fictional business, calendar, classified and poll consistency

- Revision 1 items stand: Crust Bucket (Pages 3, 6 copy; Front Page approved ad), Zory's vs Tony's Donuts (Page 2),
  Gull & Ladle near Wandering Gull Tap (Page 6), ER-05 to ER-09 proposed wording.
- Revision 5 audit (same file as item 5): 20 printed classifieds and 5 polls match the inventory verbatim; 14 calendar
  listings checked. Calendar conflicts (same group in two places on Tuesday, green-lamp room double-booked Thursday,
  Sunday vs Thursday soup, an unnamed "first day of the week") feed decision 10 as decision 20; bells vs clock hours
  and press-drop naming are decision 21; crossword 7A BEAR is decision 22. No ad or copy changed.
- Status: OPEN. Owner: Editorial (HQ).

## 7. Crossword provenance and human Puzzle Dojo playtest

- New: `sprint-2026-12-13/playtest/FACILITATOR_GUIDE.md` and `RESULTS_TEMPLATE.csv` (PR #43). They use the existing
  `original-v1/PLAYTEST_PACK.pdf` (sha256 `9ca01fac…3107`) and `ANSWER_KEYS.pdf` (`054934b9…8597`), which carry the same
  puzzle data as the styled Pages 8-9. Validator 39/39 PASS on 2026-12-13. No puzzle changed.
- Revision 5: `audit/CROSSWORD_AND_PUZZLE_PROVENANCE_CHECK.md`: 29 of 29 entries and clues match provenance, 11 of 11
  canon terms; Sudoku, word search and Pizza Cipher identical to their sources. `audit/PLAYTEST_READINESS.md`: pack and
  keys re-hashed, validators 39/39 and 67/67; the older `functional-v1/HUMAN_PLAYTEST_CHECKLIST.md` is stale (do not use).
  Only the human sessions remain. Clue points: decisions 22, 23.
- Status: OPEN. Owner: Nick (3+ testers, one who rarely solves puzzles); HQ (editorial acceptance).

## 8. RPR-001 font reproducibility

CLOSED (revision 1 evidence stands). Revision 5 note: a fresh `fetch_fonts.py` download today gives subsets that differ
byte for byte from the committed ones, so PR #43 adds `tools/restore_committed_font_subsets.py`, which restores the exact
committed subsets from the Page 1 HTML and checks them against `render_environment.json`. Not reopened.

## 9. RPR-002 isolated press-render determinism

Revision 7: scipy 1.18.1 installed under HQ's 2026-12-14 reconciliation; `tests/test_press_treatment.py` passes 8/8 here.
Pages 8-9 `compose_press.py` still needs Chromium layers, so it runs on the Windows workstation (steps 07 and 11). Status: OPEN, pending HQ disposition (promote the isolated stream, or keep B2).

## 10. RPR-003 remains closed

CLOSED. The Chromium relocation half still cannot run in this environment (no Playwright); that is an environment limit.

## 11. Final ten-page visual review

- New: `tools/build_sprint_proof.py proof` (PR #43) assembles a ten-page proof with a status label above every page:
  Page 1 CANDIDATE v004; Pages 3, 5, 6, 7 ART INTEGRATION CANDIDATE, PENDING ACCEPTANCE; Page 9 Seagullotine correction
  pending; Page 10 placeholder. Page pixels are not altered. It refuses to build while any page render is missing.
- Not yet built: renders need Chromium, which this environment's network refuses. HQ accepted that as an environmental
  blocker (Completion Sprint Continuation, 2026-12-13). No further download attempts.
- Revision 5: `sprint-2026-12-13/RENDER_HANDOFF.md` (PR #43) gives the checkpoint, versions, exact commands in order,
  expected outputs, pass conditions and what not to redo, so another authorized environment can render.
  `audit/BRANCH_RECONCILIATION_PLAN.md`: a local trial merge of PRs #42, #43, #44 and #45 had no conflicts (not pushed);
  merge order is proposed only.
- Revision 6: `sprint-2026-12-13/windows-render/` (PR #43 `dd9f9f3`): `RENDER_WINDOWS.md`, `render_issue001.ps1`, with
  `tools/lf_run.py` (LF text writes on Windows) and `tools/render_preflight.py` (read-only machine check). Not yet run
  on Windows. Validation run 2026-12-14: every non-browser validator passes; pytest 61 passed, 1 failed (Chromium);
  press-treatment tests and validate_puzzle_styled need scipy. A local trial merge of PRs #43, #42, #44 and #45 (at
  `203cf70`) again had no conflicts (not pushed). Report: `sprint-2026-12-13/IMPLEMENTATION_REPORT_2026-12-14.md`.
- Status: OPEN. Owner: HQ. Depends on: items 1, 3, 5, 6.

## 12. Actual-size print proof and press-treatment acceptance

Unchanged. Status: OPEN.

## 13. Production master, archival manifest and publication authorization

Unchanged. Publication NOT AUTHORIZED. Status: OPEN.

## Consolidated decisions waiting on HQ

Revision 6: no HQ ruling is on record yet for decisions 2 to 4 or 7 to 23, so their copy stays as printed.


1. CLOSED 2026-12-13: Acceptance 002 and 003 recorded, checksums verified, approval records written. Open only: Acceptance
   002's original approval date is UNVERIFIED (HQ, 2026-12-13); records show 2026-12-13 only as the relay and
   recording date. HQ can supply the original date.
2. Front Page v004 visual acceptance (UP-020A), and candidate vs Golden Image as Page One (ER-01, ER-02).
3. Page 03 art: leave the cream caption band empty, or supply overlay text.
4. Page 07 art: pull-quote in the quiet right 18%, or none.
5. CLOSED by Acceptance 002: Page 05 wear and lamps, Page 06 cropped scale, Page 07 no distinct fresh card (proof checks remain).
6. CLOSED by Acceptance 003: Page 03 soft shadow contours, body shadow behind the railing, faint left seam; latch scratch still checked at printed size.
7. Page 09 R1 lettering (serifs, olive vs cream, faint smudges); then R2 to R4 from Art Desk.
8. Page 10 Portland Harbor No. 002 v001: checksum-bound art acceptance of `07321b51…b244` and authorization of the staged Collector's File wording (PR #45).
9. Crust Bucket naming and its tie to the crime-watch story; Zory's vs Tony's Donuts; Gull & Ladle vs Wandering Gull Tap (ER-14 residual).
10. ER-05 to ER-09 proposed schedule, location and drop-box wording (see decision 20 for the calendar conflicts).
11. Pizza Cipher destination THE GREEN LAMP; crossword clue wording and freeform grid (after playtest).
12. RPR-002 disposition.
13. Golden Image vs execution benchmark labels; `page_contract.json` key name (re-verified, revision 5).
14. Page 1: "such a group" has nothing before it on Page 1 to refer to.
15. Pages 1, 2 vs 3: two waterfront witness accounts are never reconciled.
16. Pages 1, 3: "black clothing" in the box vs "dark clothing" in the body.
17. Page 2: pencil note "LOUDER IS NOT CLOSER." vs the quote "Louder is not clearer." (wordplay or slip).
18. Page 2: "Page One" vs "Page 1" style.
19. Page 6: pull quote credited "D. K." with no D. K. on the page (LTR-010 is not printed).
20. Calendar conflicts: Tuesday repair group in two places, Thursday green-lamp room double-booked, Sunday vs Thursday
    soup, unnamed "first day of the week" (input to decision 10).
21. Bells vs clock hours (POL-012 uses clock hours; "seven bells"), and press-drop naming variants.
22. Crossword 7-Across BEAR clue names a real Portland establishment.
23. Crossword 25-Across LAMP clue points to the classifieds, but CLS-016 is not printed (clue wording only).

## Revision 7 reconciliation (2026-12-14)

- HQ Art Acceptance 004: not found in the channel, its threads, the repository or the project files. No record written.
- HQ Art Acceptance 005: not found. No record written.
- Collector's File r4: staged as draft on PR #45 (203cf70) per HQ's Editorial Disposition, which keeps the live Page 10
  text until a versioned correction is authorized; no such authorization on record. Live copy unchanged.
- Decisions 13 to 23: no HQ ruling on record. They remain open below, and no copy was changed.
- Accepted art in the production sources: Page 01 528db376…, 03 96f438c5…, 05 f2657a9b…, 06 967f1ec2…, 07 4c40cad4…, each
  declared hash == file hash == `ART_BINDINGS.json` (`sprint-2026-12-13/RECONCILIATION_2026-12-14.md`, PR #43 `e51571e`).

## Revision 8: HQ Issue 001 Production Continuation (2026-12-14)

Directive kept verbatim on PR #43 (`sprint-2026-12-13/directives/HQ_ISSUE_001_PRODUCTION_CONTINUATION_2026-12-14.md`).
Report: `sprint-2026-12-13/CONTINUATION_REPORT_2026-12-14.md`; candidate: `candidate-2026-12-14/README.md`, both on PR #43 `f4cb173`.

- Decisions 13 to 23: implemented in the sources (13 contract keys; 14 Front Page v005; 15, 16 Page 3; 17, 18 Page 2;
  19 Page 6 credit; 20 calendar; 21 staffed press drop; 22 BEAR kept; 23 LAMP clue, playtest pack v2). Copy edits are
  the versioned layer `hq-2026-12-14/revisions/`; masters and inventory kept.
- Acceptance 005 (AD-P09-01, `dfc9ad16…8e71`): BLOCKED. No file with that SHA-256 in uploads, project files, any
  branch or the page 09 thread. No record; Page 9 unchanged. HQ to send the assembled raster or the R1 to R4 patches.
- Acceptance 004 (AD-P10-01, `07321b51…b244`): text not recovered; no record; Page 10 and PR #45 untouched.
- Validation: validate_repo passed; pytest 72 passed, 1 failed (Chromium); press tests 8/8; sprint checks PASS
  (pixel checks need renders); content and Page 1 validators pass, including `--candidate` and `--v005`.
- Windows package updated for the candidate (steps 05a, 05b, 07a, 09a, 09b, 13a).

## Preserved

Revisions 1 to 6 of this register (`history/`), historical proofs, approved advertisements, the Golden Image,
Front Page v001-v003 and puzzle geometry are untouched. No Figma work.
