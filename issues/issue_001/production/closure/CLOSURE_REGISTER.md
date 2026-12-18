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
**Revision 9, 2026-12-14T23:40Z**, records HQ's "Artwork Handoff Recovered": the Page 9 and Page 10 art packages and
HQ's relay of Acceptances 004 and 005 arrived, passed checksum and reassembly checks, were recorded once each (original
dates UNVERIFIED) and integrated with Collector's File r4 as a separate versioned change (draft PR #46 `0f12444`).
**Revision 10, 2026-12-15T02:55Z**, records HQ's "Windows Proof Defect 001" (the first Windows run, at `0f12444`, stopped
at Front Page v005: AROUND THE BLOCK overflow) and the HQ-authorized Front Page v006 correction (draft PR #47 `348763b`).
**Revision 11, 2026-12-15T23:05Z**, records HQ's focused Windows pass of Front Page v006 at `348763b` (Defect 001
resolved), Windows Proof Defect 002 (the first run also rewrote the 2026-12-13 UP-020 candidates for pages 03, 06, 07)
and its HQ-authorized correction (draft PR #48 `ec904bc`).
**Revision 12, 2026-12-15T23:35Z**, records HQ's "Windows Proof Continuation": PR #48 is the controlling production
checkpoint, now at `63baf65` (Windows package targets it by exact commit), and HQ's confirmation of the Page 10
feature-box title "COLLECTOR'S DESK".
**Revision 13, 2026-12-16T02:35Z**, records HQ's "Windows Proof Defects 003 & 004" (the PR #48 run at `63baf65`
stopped at step 08) and their corrections; PR #48's controlling checkpoint is now `7917bde`.
**Revision 14, 2026-12-16T03:05Z**, records HQ's "Defects 003 & 004 Methodology Acceptance" and the fail-closed Windows
gate it asked for; PR #48's controlling checkpoint is now `dedfb71`.
**Revision 15, 2026-12-16T23:32Z** (first written as 2026-12-17T00:30Z, ahead of the clock), records the `dedfb71` Windows run's F2 failure at step 11 (HQ's "Windows Proof
Defect 003" read-only diagnosis, 2026-12-16), HQ's "F2 Diagnostic Disposition" and the proposed F2 correction (draft
PR #48 `4866783`, not yet the controlling checkpoint).
**Revision 16, 2026-12-16T23:59Z**, records HQ's "F2 Correction Acceptance and Production Authorization" (focused Windows F2
probe GREEN, 5/5) and the checkpoint the full Windows render targets: PR #48 `6a8e9fa` (HQ's accepted `4866783` plus
the Windows evidence moved out of the production tree so that step 10 can pass), in a new clone `C:\up-pr48c`.
**Revision 17, 2026-12-17T01:40Z**, records HQ's "Windows Render Attempt 4: Defect 006" (the full run of `6a8e9fa` passed
steps 00-11 and stopped at step 12: reportlab missing) and the proposed correction and resume on PR #48 `8cd0d7d`
(not yet the controlling checkpoint).
**Revision 18, 2026-12-18T01:15Z**, records HQ's "Issue 001 Production Validation Acceptance": the step-12 resume of
`8cd0d7d` passed through step 14 and HQ accepted Windows production validation as GREEN at `8cd0d7d`; the project moves
to proof review (evidence transfer, proof verification, checksum-bound candidate, prototype and playtest instructions).
Revision 1 (2026-12-12, closure
directive) is kept unchanged in `history/2026-12-12/`, revisions 2 to 5 in `history/2026-12-13-rev2/` to
`history/2026-12-13-rev5/`, revision 6 in `history/2026-12-14-rev6/`, revision 7 in `history/2026-12-14-rev7/`, revision 8 in `history/2026-12-14-rev8/`, revision 9 in `history/2026-12-15-rev9/`, revision 10 in `history/2026-12-15-rev10/`, revision 11 in `history/2026-12-15-rev11/`, revision 12 in `history/2026-12-15-rev12/`, revision 13 in `history/2026-12-16-rev13/`, revision 14 in `history/2026-12-16-rev14/`, revision 15 in `history/2026-12-16-rev15/`, revision 16 in `history/2026-12-16-rev16/`, revision 17 in `history/2026-12-17-rev17/`; the `up-017/`,
`up-018/` and `up-019/` registers and their evidence also stay as they are. Machine-readable copy:
`closure_register.json`. Item 4 labels: `VISUAL_ASSET_LABELS.json`.

- Foundation: PR #40 branch `issue-001/closure-register` at `bdb11b0`. Sprint work: PR #43, branch
  `issue-001/completion-sprint-2026-12-13` at `f4cb173` (stacked on PR #41 `091bbcb`). Art integration (Pages 9, 10): PR #46, branch `issue-001/art-integration-2026-12-14` at
  `0f12444` (stacked on PR #43); it carries the files of PRs #39, #42 and #45 byte-identical. Front Page v006 correction:
  PR #47, branch `issue-001/front-page-v006-2026-12-15` at `348763b` (stacked on PR #46, which stays at `0f12444` as the
  failed Windows run's exact source). Defect 002 correction (historical UP-020 isolation): PR #48, branch
  `issue-001/up020-historical-pin-2026-12-15` at `f1882f7` (HQ-accepted Windows production checkpoint `8cd0d7d2ce598b0e627cd324f3fed12dbe659bdc`, 2026-12-18; Defect 002 correction `ec904bc`, Defects 003/004 corrections `7917bde`, fail-closed gate `dedfb71`, HQ-accepted F2 correction `4866783`, evidence relocation `6a8e9fa`, Defect 006 correction `8cd0d7d`, documentation-only `f1882f7`; stacked on PR #47, which stays at `348763b` as the focused
  v006 run's source). All of PRs #38 to #48 are drafts and not for merge.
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
| 1 | Art Desk commissions | PREPARED (was OPEN) | All 8 commissions art-accepted: P03 v003, P05, P06, P07 (Acceptance 002, 003); P09 (Acceptance 005) and P10 (Acceptance 004) recorded in rev 9, original dates UNVERIFIED; every integration prepared as a versioned, checksum-bound candidate (PR #43; P09, P10 in PR #46) | Production; HQ (visual) | Page renders (Windows workstation; Chromium blocked here, HQ accepted the block); HQ actual-size review conditions |
| 2 | UP-020A editorial closure | PREPARED | Sprint directive defines UP-020A as the Front Page banner correction; v004 built | Production; HQ (acceptance) | v004 render; HQ visual acceptance |
| 3 | Front Page puzzle-answer disclosure | PREPARED (was DEFECT) | Fixed in candidate v004 (banner-only change, source-verified) | Production; HQ | Same as item 2 |
| 4 | Golden Image vs execution benchmark labels | CLOSED | Decision 13 applied (rev 8): `page_one_execution_benchmark_sha256` and `golden_image_sha256` in page_contract.json, consumers and test updated, PR #43 `f4cb173` | Production | none |
| 5 | Final copyedit and Portland canon review | PREPARED | Decisions 14 to 19 applied after the witness and LTR-010 checks (rev 8, PR #43 `f4cb173`) | Editorial (HQ) | Items 1, 2, 3; HQ review |
| 6 | Business, calendar, classified, poll consistency | PREPARED | Decisions 20 and 21 applied, rooms and weekdays rechecked with no clashes; 22 kept (rev 8, PR #43 `f4cb173`) | Editorial (HQ) | Decisions 9, 10; candidate render |
| 7 | Crossword provenance and human playtest | OPEN | Decision 23 clue applied, geometry unchanged; playtest pack v2 (rev 8, PR #43 `f4cb173`); rev 18: v2 pack PDFs built on Windows (step 07a), checksums in the continuation run's OUTPUT_SHA256.txt, to verify after transfer; facilitator guide updated | Nick (testers); HQ | No playtest results recorded; run the playtest from the verified v2 PDFs |
| 8 | RPR-001 font reproducibility | CLOSED | none | Production | none |
| 9 | RPR-002 press-render determinism | OPEN | Press-treatment tests pass here (8/8, scipy 1.18.1, 2026-12-14) | HQ | Disposition decision, tied to item 12 |
| 10 | RPR-003 remains closed | CLOSED | none | Production | none |
| 11 | Final ten-page visual review | OPEN | Proof builder prepared; renders blocked (no Chromium here; HQ accepted); Windows rendering package (rev 6); rev 9: ten-page proof of all pages with accepted art (`proof-art20261214`, Windows steps 05c, 09c, 13b); rev 10: first Windows run passed steps 00-05 and stopped at Front Page v005 (AROUND THE BLOCK overflow); Front Page v006 correction (PR #47) with focused step 05a1; both proofs place v006; rev 11: v006 passed HQ's focused Windows check (8.28pt, 0 over); Defect 002 (historical UP-020 rebuild drift) corrected on PR #48; rev 12: HQ made PR #48 the controlling checkpoint (`63baf65`); runner checks the exact commit and, in step 14, that the final proof's Page 1 is v006 and no committed HTML changed; rev 13: Windows run at `63baf65` stopped at step 08 (Defects 003 historical previews, 004 Page 9 pixel stage); both corrected on PR #48 `7917bde`; rev 14: HQ accepted the method; Windows gate made fail-closed on missing inputs, PR #48 `dedfb71`; rev 15-17: F2 correction, evidence relocation, Defect 006; rev 18: Windows production validation accepted (GREEN) at `8cd0d7d`, three ten-page proofs built on the workstation | HQ; Production | Transfer and verify the workstation evidence; checksum-bound art candidate proof; HQ visual acceptance; items 1, 3, 5, 6 |
| 12 | Actual-size print proof and press treatment | OPEN | rev 18: actual-size prototype instructions (`sprint-2026-12-13/PROTOTYPE_AND_PLAYTEST_INSTRUCTIONS_2026-12-18.md`); print file follows the transfer | Nick (print); HQ | Item 11; print file; HQ decision on a folded mock-up (ten pages); B2 provisional |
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
| AD-P09-01 The Seagullotine (canon correction) | 9 | v001 package (2026-12-14): assembled `source_raster.png` `dfc9ad16…8e71` + four final patches; reassembled here with the PR #42 patch kit from the unchanged original: byte-identical, 98,372 authorized px, 0 of 1,474,492 protected px changed | ACCEPTED art-only, HQ Acceptance 005 (original date UNVERIFIED; relayed and recorded 2026-12-14); `approval.json` written | PREPARED: Page 9 candidate (PR #46), Seagullotine panel only | Render proof; at actual size: R1 lettering contrast, cumulative texture, patch boundaries |
| AD-P10-01 Portland Harbor No. 002 | 10 | v001 PASSED intake (PR #45 `203cf70`), art `07321b51…b244`, byte-identical to the 2026-12-14 package | ACCEPTED art-only, HQ Acceptance 004 (original date UNVERIFIED; relayed and recorded 2026-12-14); `approval.json` written; seven deviations accepted | PREPARED: Page 10 candidate (PR #46): cap in the collector frame, alpha kept, tab unchanged; Collector's File r4 (`bad98c59…`, from PR #45, byte-identical) as `page10.r4.json`, r2 kept | Render proof; PDF transparency, text fit, actual-size appearance; feature box title "COLLECTOR'S DESK" confirmed by HQ 2026-12-15 (rev 12) |
| Pages 4, 8 | 4, 8 | no commissions | | | none |

Art count (rev 9): 8 of 8 commissions art-approved (P01, P02, P03, P05, P06, P07, P09, P10). Revision 8 count was 6 of
8. Directive text for 004 and 005: `sprint-2026-12-13/directives/HQ_ARTWORK_AUTHORIZATION_RELAY_2026-12-14.md` (PR #46). Directive text: `sprint-2026-12-13/directives/HQ_ART_ACCEPTANCE_002_003.md`.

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
- Revision 10: HQ's first Windows run (PR #46 `0f12444`; Windows 11 Pro, Python 3.13.15, Playwright 1.66.0, Chromium
  160.0.8195.19, Tesseract 5.5.3, SciPy 1.18.1) passed the preflight and steps 00 to 05 (Front Page v004, Pages 03, 05,
  06, 07: zero overflowing zones) and stopped at 05a: Front Page v005, AROUND THE BLOCK at the 8pt floor, fill 1.02.
  Cause: Decision 21's "staffed" adds one line at the floor; not platform font metrics. Fresh Windows v003 vs committed
  v003 drift: 696,612 px (10.1%), smoothing differences, not layout. HQ authorized Front Page v006 (v005 plus one scoped
  rule removing the empty gap under the box's last paragraph); built on PR #47 `348763b`. The Windows runner renders v006
  in 05a, checks HQ's criteria in 05a1 (13 zones, 0 overflowing, AROUND THE BLOCK at or above 8pt, neighbouring zones as
  in v005) and validates `--v006` in 09a; both ten-page proofs place v006. Report:
  `sprint-2026-12-13/FRONT_PAGE_V006_CORRECTION_2026-12-15.md` (PR #47).
- Revision 11: HQ reports Front Page v006 PASSED its focused Windows check at PR #47 `348763b` (13 fitted zones, 0
  overflowing, AROUND THE BLOCK 8.28pt fill 1.01, other zones identical to v005, `--v006` PASS, preflight PASS with 16
  HTML checksums; HQ's figures, not re-measured here). HQ also found that the first run rewrote three tracked 2026-12-13
  UP-020 candidates (pages 03, 06, 07) with approved 2026-12-14 wording (Defect 002): step 05 rebuilt them while the
  2026-12-14 editorial layer was the shared builders' default. HQ-authorized correction on PR #48 `ec904bc`: the
  historical candidates are built with the 2026-12-13 copy and checked against their recorded checksums before any
  write; all four rebuild byte-identical; a mismatch stops step 05 with nothing written. Report:
  `sprint-2026-12-13/WINDOWS_PROOF_DEFECT_002_CORRECTION_2026-12-15.md` (PR #48). The complete newspaper is not accepted.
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

## Revision 9: HQ Artwork Handoff Recovered (2026-12-14)

Directive and relay kept verbatim on PR #46 (`sprint-2026-12-13/directives/HQ_ARTWORK_HANDOFF_RECOVERED_2026-12-14.md`,
`HQ_ARTWORK_AUTHORIZATION_RELAY_2026-12-14.md`). Report: `sprint-2026-12-13/ART_INTEGRATION_REPORT_2026-12-14.md`;
candidate: `candidate-2026-12-14/README.md` section "Art integration", both on PR #46 `0f12444`.

- Integrity: both packages pass the zip test and their own checksum lists; Page 9 raster `dfc9ad16…` and Page 10 cap
  `07321b51…` match HQ; the Page 9 raster was rebuilt here from the original and the four patches, byte-identical.
- Records: one approval each for Acceptances 005 and 004, art only, `approved_on: UNVERIFIED` (the relay gives no
  original date and says not to infer one). The rev 7 and rev 8 entries saying 004 and 005 were not found stay as the
  record of that time.
- Integration: Page 9 panel and Page 10 frame plus Collector's File r4, as a separate versioned change; source-level
  check `candidate_art20261214` PASS. Decisions 13 to 23 unchanged.
- Validation: validate_repo passed; pytest 88 passed, 1 failed (Chromium); press tests 8/8; sprint checks PASS
  (`protected` now lists the HQ-authorized playtest pack v2, which it had flagged at `f4cb173`); content validators pass
  for masters, `--candidate` and `--candidate-art`.
- Windows package: steps 05c, 09c, 13b; zip `Issue001_windows_render_package_0f12444.zip` (sha256 `d6bbff45…dd29`) in the
  project's shared production folder.
- Physical proofing: READY once the Windows render passes; nothing is missing in the sources. Physical Prototype 001 not
  started (not yet asked for).

## Revision 10: Windows Proof Defect 001 and Front Page v006 (2026-12-15)

Directives kept verbatim on PR #47 (`sprint-2026-12-13/directives/HQ_WINDOWS_PROOF_DEFECT_001_2026-12-15.md`,
`HQ_FRONT_PAGE_V006_CORRECTION_AUTHORIZATION_2026-12-15.md`). Report: `sprint-2026-12-13/FRONT_PAGE_V006_CORRECTION_2026-12-15.md`.

- Defect: the first Windows run at `0f12444` stopped at step 05a (Front Page v005, AROUND THE BLOCK 8pt, fill 1.02).
  PR #46 stays at `0f12444` as that run's exact source; HQ keeps the failed run's evidence.
- Diagnosis (read-only): Decision 21's "staffed" is the only change in the box since v004 and adds one line at the 8pt
  floor (the box sat at 8.09pt before); fonts are embedded, so Windows metrics are not the cause.
- Correction: Front Page v006 = v005 plus `.box[data-name='AROUND THE BLOCK'] .bd .it:last-child{margin-bottom:0}`;
  the HTML differs from v005 only by that rule and the version title. Wording, the 8pt minimum, geometry, fitting range,
  art, ads, banner, v001-v005 and the Golden Image unchanged.
- Validation (no browser): pytest 90 passed, 1 failed (Chromium); sprint source checks PASS (`candidate_hq20261214` now
  also proves v006 = v005 + rule); `validate_page1_candidate.py` v001-v006 valid; content and puzzle validators pass.
- Windows package: steps 05a (v006), 05a1 (focused check), 09a (`--v006`); fresh separate clone; zip
  `Issue001_windows_render_package_348763b.zip` in the project's shared production folder.
- Physical proofing: READY once the Windows render of PR #47 passes. Physical Prototype 001 not started.

## Revision 11: Defect 001 resolved; Windows Proof Defect 002 and its correction (2026-12-15)

Directives kept verbatim on PR #48 (`sprint-2026-12-13/directives/HQ_WINDOWS_PROOF_DEFECT_001_RESOLUTION_2026-12-15.md`,
`HQ_WINDOWS_PROOF_DEFECT_002_2026-12-15.md`, `HQ_WINDOWS_PROOF_DEFECT_002_CORRECTION_AUTHORIZATION_2026-12-15.md`).
Report: `sprint-2026-12-13/WINDOWS_PROOF_DEFECT_002_CORRECTION_2026-12-15.md`.

- Defect 001 resolved (HQ, 03:06Z): Front Page v006 passed the focused Windows check at `348763b`; evidence on the
  Windows workstation (`C:\up-v006\...\generated\focused-v006-20261214-220249`). Not reopened.
- Defect 002 (HQ, 03:08Z): the first run at `0f12444` rewrote the 2026-12-13 UP-020 HTML for pages 03, 06, 07 with
  approved 2026-12-14 wording. Cause (read-only diagnosis): commit `f4cb173` made the HQ 2026-12-14 layer the default in
  the shared `up018.py`, and step 05 rebuilt the historical candidates from it. Reproduced on Linux at `348763b`.
- Correction (HQ, 22:36Z), PR #48 `ec904bc`, one builder file: historical candidates built with the 2026-12-13 copy;
  every HTML checked against `render_environment.json` before any write; mismatch = stop, nothing written. The
  2026-12-14 candidates still carry every approved edit. No wording, ads, geometry, typography, art, thresholds or
  recorded checksums changed; PR #46, PR #47 and both Windows runs' evidence preserved.
- Validation (no browser): four pages byte-identical and repeatable; deliberate mismatch rejected before any write;
  sprint source checks PASS; all validators pass; pytest 96 passed, 1 failed (Chromium, environment-dependent).
- Next: HQ verifies PR #48, then the complete Windows rendering and validation sequence in a fresh clone of PR #48.
  The complete newspaper is not accepted. Physical Prototype 001 not started.

## Revision 12: Windows Proof Continuation (2026-12-15)

Directives kept verbatim on PR #48 (`sprint-2026-12-13/directives/HQ_ISSUE_001_WINDOWS_PROOF_AUTHORIZATION_2026-12-15.md`,
`HQ_WINDOWS_PROOF_CONTINUATION_2026-12-15.md`).

- HQ's earlier note (22:49Z) named PR #46 `0f12444` as the render target; HQ's Windows Proof Continuation (22:59Z)
  superseded it: draft PR #48 is the controlling production checkpoint.
- Page 10 feature-box title "COLLECTOR'S DESK" confirmed by HQ. The candidate already prints it; no copy change.
  Collector's File r4 and its artwork preserved.
- Windows package updated on PR #48; documentation, runner and a read-only check moved the commit from `ec904bc` to
  **`63baf651f65ecd8c398c5b541a6cd07348f5b66e`, the controlling checkpoint**. Checkout is by that exact commit in a new clone (`C:\up-pr48`); the runner's
  `-ExpectCommit` stops at any other commit; new step 14 (`tools/check_windows_run_integrity.py`) confirms that the
  final ten-page proof's Page 1 is Front Page v006, that no tracked HTML changed and that the four 2026-12-13 UP-020
  candidates match their recorded SHA-256. Package `Issue001_windows_render_package_63baf65.zip`, SHA-256
  `1b49ac4f58ff955b273e7702198b885b57d546aed6193495dd7d72aa7eb7412e`.
- Validation (no browser): sprint source checks PASS; validators pass; pytest 98 passed, 1 failed (Chromium,
  environment-dependent). No art, copy, thresholds or recorded checksums changed; both earlier Windows runs' evidence
  preserved.
- Next: the complete Windows render of PR #48 at `63baf65` on Nick's workstation. The complete newspaper is not accepted.
  Physical Prototype 001 not started.

## Revision 13: Windows Proof Defects 003 and 004 (2026-12-15)

Directive kept verbatim on PR #48 (`sprint-2026-12-13/directives/HQ_WINDOWS_PROOF_DEFECTS_003_004_2026-12-15.md`).
Report: `sprint-2026-12-13/WINDOWS_PROOF_DEFECTS_003_004_2026-12-15.md`.

- Windows run (HQ's figures): PR #48 `63baf65`, `C:\up-pr48`, `run-20261215-203013`, kept as evidence. Preflight PASS;
  four UP-020 HTML checksums verified; Front Page v006 13 zones, 0 over, AROUND THE BLOCK 8.28 pt; bindings and
  candidate HTML PASS; no tracked HTML changed; Page 10 pixel check 0 outside. Stopped at step 08.
- Defect 003: step 07's `compose_press.build` saves its preview JPEG beside the styled masters, over the committed Page 8
  and 9 previews (protected; SHA-256 `6696e4fc…4b36`, `e482830e…0089`, unchanged in the repository). Step 07 now runs
  `tools/compose_press_fresh.py`: compose_press unchanged, previews to `_generated/`, exit 2 if a committed preview
  changed. `compose_press.py` and the protected list are not changed.
- Defect 004: the press treatment is whole-page (paper percentiles, vignette fit, noise stream set by the bare-paper
  count), so the treated Page 9 baseline and candidate differ everywhere although only the panel changed. Reproduced
  without Chromium: 5,475,277 changed, 4,571,690 outside; untreated 0 outside; same input twice 0 (HQ's Windows figures:
  5,454,145 and 4,554,716). `art20261214_pixels` now compares the untreated `p9.bg.png` layers (same region, 6 pt
  margin, zero outside) and requires each treated Page 9 to be reproduced exactly from its layer with the master's
  press parameters.
- PR #48 at **`7917bde6b2189333dd52b8e75567f82c613035d5`, the controlling checkpoint**. Package `Issue001_windows_render_package_7917bde.zip`, SHA-256
  `12fdbf4b7e7a19bcc4e6e43ed3040e846fc1b9e6e82a57d6c990593e63a75bdc`; render in a new clone `C:\up-pr48b`.
- Validation (no browser): sprint source checks PASS; all validators pass; pytest 110 passed, 1 failed (Chromium,
  environment-dependent); 12 new regression tests including deliberate failures. No art, copy, layout, thresholds,
  protected paths or recorded checksums changed.
- Disposition: READY for the complete Windows render of `7917bde`. The complete newspaper is not accepted. Physical
  Prototype 001 not started.

## Revision 14: Defects 003 and 004 methodology acceptance, fail-closed gate (2026-12-16)

Directive kept verbatim on PR #48 (`sprint-2026-12-13/directives/HQ_DEFECTS_003_004_METHODOLOGY_ACCEPTANCE_2026-12-16.md`).
Report: `sprint-2026-12-13/WINDOWS_PROOF_DEFECTS_003_004_2026-12-15.md` section F.

- HQ accepted the Defect 003 correction and approved the Defect 004 method in principle (untreated isolation separate
  from deterministic whole-page press treatment).
- Finding at `7917bde`: the gate did not fail closed. `art20261214_pixels` skipped a missing Page 9 or Page 10 input
  (PASS with any one pair, SKIPPED exit 0 with none), and steps 08 and 14 did not catch it. Probe:
  `sprint-2026-12-13/evidence/GATE_PROBE_7917bde_RED.txt`.
- Narrow correction (HQ-authorized if necessary): step 08 runs the checks with `--require-art20261214`, so any missing
  Page 9 untreated layer, treated Page 9 image (its exact reconstruction) or Page 10 image is a FAIL; step 14 adds
  `art20261214_pixels_complete`, which requires a complete passing result in `validation.json`. Every missing-input case
  now fails (`evidence/GATE_PROBE_FAIL_CLOSED_GREEN.txt`).
- Confirmed: both Page 9 untreated images, both treated images with exact reconstruction, and the Page 10 comparison are
  mandatory; a missing input cannot give an accepted run; the RED evidence stays on the Windows workstation untouched;
  committed Page 8 and 9 previews still `6696e4fc…4b36` and `e482830e…0089`.
- PR #48 at **`dedfb71e6954be06c86d35e74d0c954078761c52`, the controlling checkpoint**. Package `Issue001_windows_render_package_dedfb71.zip`, SHA-256
  `e14702a20dbe23e80f294671ec511a326a68162db8a07bf52c1df8591d2d247d`; render in a new clone `C:\up-pr48b` (`7917bde` was never rendered).
- Validation (no browser): all validators pass; pytest 124 passed, 1 failed (Chromium, environment-dependent); 14 new
  regression tests including deliberate failures. No art, copy, layout, thresholds, regions, margin, protected paths or
  recorded checksums changed.
- Disposition: READY for the complete Windows render of `dedfb71`. The complete newspaper is not accepted. Physical
  Prototype 001 not started.

## Revision 15: F2 header-tag OCR failure at step 11 and its proposed correction (2026-12-16)

Directives kept verbatim on PR #48: `sprint-2026-12-13/directives/HQ_WINDOWS_PROOF_DEFECT_003_F2_2026-12-16.md` (HQ
reused the number 003) and `HQ_F2_DIAGNOSTIC_DISPOSITION_2026-12-16.md`. Report:
`sprint-2026-12-13/f2-ocr/F2_DIAGNOSTIC_DISPOSITION_RESPONSE_2026-12-16.md`.

- The Windows run of `dedfb71` (`C:\up-pr48b`) passed steps 00 to 10 (HQ's figures: preflight, the four UP-020 HTML
  checksums, Front Page v006 13 zones / 0 over / 8.28pt, historical puzzle previews unchanged, all sprint and pixel
  checks). Step 11 `validate_puzzle_styled.py` passed 37 of 38: F2 failed only on "16 WORDS · 1 SECRET", best 0.846
  against 0.900 (tesseract 5.5.3.20260724). Defect 002's correction is demonstrated on Windows.
- Read-only diagnosis: the `Â·` was display only (the runner's PowerShell reads the UTF-8 log as ANSI); F2 drops every
  character outside A-Z and 0-9 before scoring. HQ rejected the W to VV idea; no substitution was added.
- Root cause (from the Windows evidence, committed unchanged with a manifest in `evidence/f2_dedfb71_windows/`): the
  lettering is complete and touches the label's bottom border on every label, as in the approved Linux render; no
  glyph is clipped (round-letter overshoot 0.1 pt). F2 crops the tag's element box, which reaches past the label into
  the dark panel; autocontrast made that strip a black bar fused to the glyph bottoms. No visual defect is established,
  so no spacing correction and no change to historical outputs.
- Proposed correction on PR #48 `486678320d4832edf4e17d83c48a28c099c92e30`: F2 paints border and panel rows touching the
  crop's top or bottom edge white before the unchanged upscale and autocontrast. Threshold 0.9, folds, six crops and
  psm 7 unchanged. 17 regression tests on the Windows evidence (the 30 current inputs rebuild byte-identical; lettering
  rows never touched) plus seven deliberate failures caught; pytest 141 passed, 1 failed (Chromium).
- Focused F2 results with the correction: pending one read-only run on the Windows workstation against the existing
  `dedfb71` render, `Issue001_F2_focus_probe_4866783.zip` (SHA-256
  `ce47be5ca9903e0f5032c1aa79816c0e064bda3b0e0abbffeb061b33b43c5dfb`). No full rerender until HQ reviews.
- Evidence limitation (HQ): the first probe's before/after `git status` snapshots were to be written to the root of
  C:\ and those writes failed; only the later current snapshot exists, so the original before/after comparison was not
  completed. The focused probe writes both snapshots inside its own output folder.
- Observation for HQ, outside this authorization: that snapshot shows runner step 06 (`build_pages_5_10.py 10`) rewrote
  the tracked `pages-5-10/issue_001_page_10_back_page.fit.json` and `.preview.jpg`; they are not protected paths.
  Nothing was changed.
- Controlling checkpoint stays `dedfb71` until HQ accepts the correction; `4866783` is the proposed checkpoint. The
  complete newspaper is not accepted. Physical Prototype 001 not started.

## Revision 16: F2 correction accepted; controlling checkpoint and Windows package (2026-12-16)

Directive kept verbatim on PR #48: `sprint-2026-12-13/directives/HQ_F2_CORRECTION_ACCEPTANCE_2026-12-16.md`.

- Focused acceptance recorded. The read-only F2 focus probe ran on the Windows workstation against the existing
  `dedfb71` render (`C:\up-pr48b`, raster SHA-256 `cf7a942f…79bf`, tesseract 5.5.3.20260724). Current F2: 4/5 labels
  (the original failure reproduced). With the correction: 5/5, all five best scores 1.000, all 30 proposed crops at or
  above 0.900 (lowest 0.929), threshold 0.900 unchanged, git status identical before and after. The probe ran the
  committed validator (SHA-256 `8a9c1d5e…66f1`). Its crops match the ones built here pixel for pixel. Evidence:
  `Issue001_F2_focus_results.zip`, SHA-256 `8abb18d710233ce626a430d0053576f09a8428c5ef3ba5bab1e6c85d85e78b1c` (HQ's figure,
  verified), unzipped unchanged in `issues/issue_001/windows-evidence/f2_focus_4866783_green/` with a manifest (GREEN).
  The RED evidence is kept unchanged beside it in `f2_dedfb71_red/`.
- Found while preparing the package: at `4866783` runner step 10 (`tools/validate_repo.py`) fails. The RED probe text
  committed in revision 15 sat under `production/`, and its OCR edit lists open with two square brackets, which the
  repository's unresolved-placeholder rule rejects. Revision 15 said the repository check passed; it was not run on
  that commit. Correction on PR #48 `6a8e9fa4e68a83a3ce0aba0a01ee0542969f1794`: both evidence sets moved, bytes unchanged,
  to `issues/issue_001/windows-evidence/`. `tools/validate_repo.py` is unchanged (same SHA-256 as at `dedfb71`), and so
  are every other gate, the F2 code, puzzles, art and copy. New `tests/test_windows_evidence_gate.py` (8 tests) runs the
  gate, checks its file, verifies both manifests, and shows that the unchanged gate still fails the same file placed
  under a production path; all 8 fail against `4866783`. pytest 149 passed, 1 failed (Chromium); repository check,
  sprint checks and a fresh clone of `6a8e9fa` all pass and stay clean.
- Controlling checkpoint: PR #48 `6a8e9fa4e68a83a3ce0aba0a01ee0542969f1794` (HQ's accepted `4866783` plus the evidence
  move). Windows package `Issue001_windows_render_package_6a8e9fa.zip`, SHA-256
  `c69538fe8a7616d57c7df298414e99595b05edb94ebb509f337c13220586ce51`, with `EXECUTE.txt` for a new clone `C:\up-pr48c`.
  Every gate through step 14 is kept. `C:\up-pr48`, `C:\up-pr48b` and `C:\up-f2-focus` stay as evidence.
- Not changed: no creative, typography, puzzle or threshold change and no OCR substitution. Nothing merged or
  published. The ten-page proof goes to visual acceptance only after a full Windows run passes every step through 14.
  Physical Prototype 001 not started.

## Revision 17: Windows Render Attempt 4, Defect 006 (2026-12-17)

Directive kept verbatim on PR #48: `sprint-2026-12-13/directives/HQ_WINDOWS_RENDER_ATTEMPT_4_DEFECT_006_2026-12-17.md`.

- Results recorded (HQ's figures, from Nick's log): the full Windows render of `6a8e9fa` in `C:\up-pr48c`, run
  `run-20261216-195941`, passed steps 00 to 11: all eight sprint validation groups, repository validation, Puzzle Dojo
  38/38, and every gate of Defects 001 to 005. Step 12 (pytest) stopped with 149 passed, 1 failed:
  `tests/test_tooling.py::ToolingTests::test_component_builder_import_has_no_output_side_effect`, because
  `scripts/build_component_library.py` imports reportlab and the Windows install line had no reportlab.
- Cause and audit: the development environment has reportlab 5.0.1 with charset-normalizer 3.5.1. A clean Python 3.13
  venv with only the old six Windows pins reproduces the failure here; with reportlab 5.0.1 added, only the Chromium
  test fails here (expected on the cloud computer). Steps 13 (numpy, Pillow) and 14 (standard library) need nothing
  else. A scan of every tracked Python file finds no other third-party import that a runner step or test reaches.
- Proposed correction on PR #48 `8cd0d7d2ce598b0e627cd324f3fed12dbe659bdc` (controlling checkpoint stays `6a8e9fa`
  until HQ accepts): one pinned list, `windows-render/requirements-windows.txt` (the six earlier pins plus reportlab
  5.0.1 and charset-normalizer 3.5.1); the preflight fails when any pinned package is missing, at another version or
  not importable; `tests/test_windows_dependency_spec.py` (9 tests) keeps the list, the preflight and the repository's
  imports in step and shows the failure cases. pytest 173 passed, 1 failed (Chromium); repository check passed.
- Continuation: `render_issue001.ps1 -ResumeRun` continues the failed run at step 12 in the same clone without repeating
  rendering steps 01 to 07a. `tools/check_resume_continuity.py` checks that `8cd0d7d` changes no rendering input since
  `6a8e9fa`, that the run reached step 12 and that no output changed since; steps 08 to 11 run again on the existing
  outputs and step 08's `validation.json` must come out byte-identical; then 12, 13, 13a, 13b, a check that no step 01
  to 11 output changed, and step 14 unchanged. It writes only a new `run-<time>-resume` folder; the failed run's folder
  and outputs are never written. `tests/test_windows_resume.py` (15 tests). The PowerShell runner itself was not run
  here (no PowerShell on the cloud computer).
- Package for Nick: `Issue001_defect006_resume_package_8cd0d7d.zip`, SHA-256
  `ffa3d5359cb779466d0ab07246887033364d5ab1002000e8d74e56e21a1ee278` (`EXECUTE.txt`: keep the evidence, check out
  `8cd0d7d` in `C:\up-pr48c`, install the list, focused verification, resume). If a continuity check fails, the path is
  a full render of `8cd0d7d` in a fresh clone.
- Not changed: no test excluded, no validator or threshold weakened, no artwork, copy or puzzle change. Nothing merged or
  published. Steps 13 and 14 remain mandatory. Physical Prototype 001 not started.

## Revision 18: Windows production validation accepted (2026-12-18)

Directive kept verbatim on PR #48: `sprint-2026-12-13/directives/HQ_PRODUCTION_VALIDATION_ACCEPTANCE_2026-12-18.md`.
Record: `sprint-2026-12-13/PRODUCTION_VALIDATION_ACCEPTANCE_2026-12-18.md` (PR #48 `f1882f7`, documentation only).

- Results accepted by HQ (from Nick's log): in `C:\up-pr48c` at `8cd0d7d`, the continuation
  `run-20261217-195120-resume` of `run-20261216-195941` passed: package checksum, all eight pins, continuity before,
  sprint checks 8/8 with `validation.json` byte-identical, repository validation, Puzzle Dojo 38/38, pytest 174 passed,
  three ten-page proofs, continuity after, step 14 integrity. HQ: all six known Windows production defects have passed
  their production gates. `8cd0d7d` is the accepted checkpoint; `f1882f7` adds documents only.
- Evidence transfer (actions 1-2): read-only collector `Issue001_windows_evidence_tool_8cd0d7d.zip`, SHA-256
  `7c116632c4d392a105fd3e28f957a94d0d73b83cc2c0185e937a228c3cbf8194` (shared sprint folder). Both run folders, git
  state, every untracked or ignored output and an audit of tracked changes, in zip parts with a manifest. Nothing in
  the clone is changed or deleted.
- Tracked changes on the workstation (action 4, traced from the code; final once the transferred audit confirms it):
  `seagullotine-panel.ap005.svg` is rewritten by pytest (step 12) through `build_candidate_art20261214.page9_html()`
  without `lf_run.py`, so its one trailing line feed becomes CR LF (expected SHA-256 `94ef8ec9…c07a`, raster
  `dfc9ad16…` unchanged; steps 05c and 08 write it with LF). The Page 10 fit report and preview are rewritten by step
  06 (Windows rendering of an unchanged master). No proof reads the SVG after step 05c. Any restore or code change is
  left to HQ.
- Proof verification and candidate binding (actions 3, 6): checks listed in the record; to run on the transferred
  files. The candidate is the art candidate proof (`proof-art20261214`).
- Prototype and playtest (action 7): `PROTOTYPE_AND_PLAYTEST_INSTRUCTIONS_2026-12-18.md`, `PROTOTYPE_REVIEW_SHEET.csv`,
  updated `playtest/FACILITATOR_GUIDE.md`. The labelled proofs are 11 x 17.625 in, so an unlabelled 11 x 17 print
  file is assembled from the bound page images after the transfer. A folded mock-up needs an HQ decision (ten pages,
  four per folded sheet).
- Not changed: no rendering, artwork, copy or puzzle change; no evidence deleted; nothing merged or published. Visual
  acceptance and physical print approval remain separate gates.

## Preserved

Revisions 1 to 17 of this register (`history/`), historical proofs, approved advertisements, the Golden Image,
Front Page v001-v003 and puzzle geometry are untouched. No Figma work.
