# Issue 001 art approval and integration register (Completion Sprint, 2026-12-13)

Return item 2 of the HQ "Issue 001 Completion Sprint" directive. One row per commission, with each gate kept separate:
**intake** (technical check by Production), **art acceptance** (HQ, art only, bound to one checksum), **integration**
(the art placed on its page by a versioned production change), **visual acceptance** (HQ, whole page), **print
acceptance** and **publication authorization**. No gate implies another. Nothing here approves visuals, press treatment,
print or publication.

Checksums below were recomputed on 2026-12-13 from the committed files (`sha256sum -c` of each Art Desk
`SHA256SUMS.txt`: all OK) and match the bindings in `ART_BINDINGS.json`.

## Register

| Page | Commission | File version | SHA-256 | Intake | HQ art acceptance | Approval record | Integration | Next action |
|---|---|---|---|---|---|---|---|---|
| 1 | AD-P01-01 Quick Steps at the Waterfront Door | v001 | `528db376…9c54` | PASSED `8fabd6a` | ACCEPTED (HQ AD-P01-01 Art Acceptance, 2026-12-10) | `replacements/AD-P01-01/v001/approval.json` (exists) | In Front Page candidates v003 and v004 only | HQ visual decision on Front Page v004 |
| 2 | AD-P02-01 fog (recovered source) | n/a | `0b9c9fd7…8b32` | n/a | ACCEPTED art-only (ER-13) | ER-13 record | At its existing placement on Page 2 | Physical print proof |
| 3 | AD-P03-01 Three Corridors, No Single Story | v003 (R1 correction) | `96f438c5…35f7` | PASSED `091bbcb` (PR #41): 0 px changed outside R1, 186,864 inside | REPORTED by the sprint directive as Acceptance 003; **directive text not on file, so UNVERIFIED here** | Draft only: `approval-drafts/AD-P03-01_v003.approval.DRAFT.json` | PREPARED, NOT APPLIED: candidate `pages/issue_001_page_3_neighborhood_watch_art_candidate_up020_PENDING_ACCEPTANCE` | Nick to paste Acceptance 003; then write approval.json and drop the PENDING label |
| 5 | AD-P05-01 Closing Time, Together | v001 | `f2657a9b…3e26c` | PASSED `03ead0d` | REPORTED as Acceptance 002; **text not on file, UNVERIFIED** | Draft only | PREPARED, NOT APPLIED (Page 5 candidate, PENDING label) | Nick to paste Acceptance 002 |
| 6 | AD-P06-01 Wrapped for the Walk Home | v001 | `967f1ec2…49edca` | PASSED `03ead0d` | REPORTED as Acceptance 002; **text not on file, UNVERIFIED** | Draft only | PREPARED, NOT APPLIED (Page 6 candidate, PENDING label) | Nick to paste Acceptance 002 |
| 7 | AD-P07-01 In Defense of the Bulletin Board | v001 | `4c40cad4…0b10` | PASSED `03ead0d` | REPORTED as Acceptance 002; **text not on file, UNVERIFIED** | Draft only | PREPARED, NOT APPLIED (Page 7 candidate, PENDING label) | Nick to paste Acceptance 002 |
| 9 | AD-P09-01 The Seagullotine (canon correction) | correction of the approved raster | original unchanged | Patch kit `d4ccc89` (PR #42); R1 sign patch passed assembly (3,581 px inside R1, 0 protected) but is not committed | Not accepted; R1 lettering awaits HQ | none | Not started (page keeps the current raster) | Art Desk: R2, R3, R4 patches; HQ: R1 lettering. Page 09 thread owns PRs #39 and #42 |
| 10 | AD-P10-01 Portland Harbor No. 002 | none delivered | n/a | AWAITING ART | n/a | none | Labelled placeholder stays on Page 10 | Art Desk delivery |
| 4, 8 | no commissions | | | | | | | none |

Full SHA-256 values:

| Commission | SHA-256 |
|---|---|
| AD-P01-01 v001 | `528db3762eadef40d3c3f36a1941057610038f00b3db72b54646d9eb391d9c54` |
| AD-P03-01 v003 | `96f438c56c0b82d4b55d2e91daf72c8140c75e2a1e0c47a21fcdaa30b10835f7` |
| AD-P05-01 v001 | `f2657a9b490d34f4c790f069869cd8a1764c02c120398499e4e6c7930183e26c` |
| AD-P06-01 v001 | `967f1ec22b8f7c0b15ff694a6eb3ca81e0c73b7127d797bbaa2c0e24ac49edca` |
| AD-P07-01 v001 | `4c40cad462c33094eb5b428fd0d51981908a84279c904f7b8aa1cd8b997a0b10` |

## Why Acceptance 002 and 003 are marked unverified

The sprint directive says HQ Art Acceptance 002 (Pages 05, 06, 07) and 003 (Page 03 v003 R1) were issued, and asks
Production to "reverify checksums against the acceptance directive". The acceptance directives themselves were not in
the project chat, its threads, the main chat or any branch of the repository (searched 2026-12-13). The only indirect
evidence is HQ's Page 03 v002 review (2026-12-12), which mentions "the minor deviations accepted on Pages 05–07" and
counts "5 / 8 art approved". Production does not write an `approval.json` from a summary or invent its checksum, so:

- no `approval.json` was created for AD-P03-01 v003, AD-P05-01, AD-P06-01 or AD-P07-01;
- each page's integration is a prepared, labelled candidate that the build tool refuses to produce without
  `--pending-acceptance`, and whose file names end `_PENDING_ACCEPTANCE`;
- the authoritative page masters (`pages-2-3/`, `pages-5-10/`) are unchanged.

Once the directive text is on file, the remaining work is mechanical: check its checksums against the table above, copy
each draft to `replacements/<ID>/<ver>/approval.json` with HQ's wording, set the binding status to `ACCEPTED_ON_FILE`,
and rebuild (`python templates/newspaper-pages/press_pages_art_up020.py`), which then drops the PENDING label.

## How integration was done

- `templates/newspaper-pages/press_pages_art_up020.py` builds each candidate from the current authoritative page
  builder and swaps exactly one element: the vector stand-in in the Art Desk slot becomes the bound raster inside the
  shared `.artwrap` frame already used for the Page 2 fog art. It checks the file's SHA-256 before building and refuses on
  any mismatch.
- Slots come from `placement.json`: Page 3 at 14, 278 pt (470 x 300 pt); Pages 5, 6, 7 at 14, 262 pt (470 x 300 pt).
  The art (1958 x 1250 px) fills the slot with no visible crop (aspect 1.5664 vs slot 1.5667).
- `tools/sprint_2026_12_13_checks.py` (check `art_html`) proves each candidate's HTML is byte-identical to the
  authoritative page outside that one slot: copy, captions, approved advertisements, polls and furniture are untouched.
  The pixel check (`art_pixels`) runs once the pages are rendered.

## Decisions this raises for HQ (not taken by Production)

1. **Page 03 caption strip:** the art carries a blank cream band across its lower 20.4% (HQ accepted 20.4% for v002),
   intended for a caption overlay. No caption overlay text exists in the copy or the brief, and the page already prints
   its caption below the slot. The candidate leaves the band empty. HQ to choose: leave empty, or supply overlay text.
2. **Page 07 pull-quote:** the brief reserves the quiet right 18% for a pull-quote; the intake found the cream quote
   text too faint. The candidate adds no pull-quote. HQ to choose whether to set one, and its words.
3. Intake points already sent to HQ on 2026-12-12 and not yet answered on file: Page 05 baked-in wear and bright lamps;
   Page 06 scale crossing the left safe margin; Page 07 no distinct "fresh" card.
4. Page 03 v003: soft bumps on top of the shadow mass, body shadow behind the railing (outside R1), faint left seam.
   If Acceptance 003 already covers these, they close when its text is recorded.
