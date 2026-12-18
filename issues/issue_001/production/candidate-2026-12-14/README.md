# Issue 001 production candidate 2026-12-14 (HQ Decisions 13–23)

Built from HQ's Issue 001 Production Continuation, relayed by Nick 2026-12-14T03:04Z
(`../sprint-2026-12-13/directives/HQ_ISSUE_001_PRODUCTION_CONTINUATION_2026-12-14.md`). Starting checkpoints: PR #43 at
`e51571e`, PR #44 at `bb997ac`, closure register revision 7. Review candidate only: no visual, press-treatment, print or
publication approval, and no merge.

## What is in the candidate

| Page | Source of the candidate | HTML sha256 (fonts embedded) |
|---|---|---|
| 1 | `page-1-portland/v005/` from `templates/newspaper-pages/press_page1_v005.py` (v004 + Decisions 14, 16, 21) | `4dcd40fd8a5a6b56d2c3cb8ea3c10358432ddc2a8b89f326b75a823ed5fa008b` |
| 2 | `pages/…page_2_city_beat_candidate_hq20261214.html` (Decisions 17, 18, 20, 21) | `3967f2c6799070e37b4d5292f9dff451e69043085d697af11366ad9f8d090bf5` |
| 3 | `pages/…page_3_neighborhood_watch_candidate_hq20261214.html` (AD-P03-01 v003 R1 + Decisions 15, 16) | `810c5d51edb349b21189a424b74ca28c015140cca1bf979f175875fe0e786143` |
| 4 | unchanged: `page-4/issue_001_page_4_editorial_opinion.*` | (committed master) |
| 5 | `pages/…page_5_arts_music_entertainment_candidate_hq20261214.html` (AD-P05-01 v001; no copy change) | `0c66beb4f68c03330d139f2d9d3cb30c22c775dc9b7ef50a7d74b884cbe9ff6b` (identical to the UP-020 candidate) |
| 6 | `pages/…page_6_business_neighborhood_life_candidate_hq20261214.html` (AD-P06-01 v001 + Decision 19) | `c9cbaffb505b68641b200d8ff7f95b7e66093387c54d819bfe9788e24291d7a8` |
| 7 | `pages/…page_7_community_classifieds_candidate_hq20261214.html` (AD-P07-01 v001 + Decisions 20, 21) | `a739f6fb072d1cdf2d027052dcb880e594dc5dc163dcb05ce6890392bb17365b` |
| 8 | `puzzle-dojo/styled-v1/issue_001_page_8_puzzle_dojo_styled.html` rebuilt from data (Decision 23 clue only) | `6f7f6031049a61017a962b4f0055790740ef25c5e4affb493d23367871b2d65a` (was `c324c054…5483`) |
| 9 | unchanged styled Page 9 (Seagullotine still uncorrected: Acceptance 005 raster not received) | `aa4d4700669e14c5a589c6099deccf67e3db94342a1b90432aeb018e6e291cd0` |
| 10 | `pages/…page_10_back_page_candidate_hq20261214.html` (no change; live Page 10 copy stays as it is) | `e7c52dba279581985a8c696277b6d3c51e1617f169810a7f90bfd1308bc0df90` |

Builders: `templates/newspaper-pages/build_candidate_hq20261214.py [--html-only]` (Pages 2, 3, 5, 6, 7, 10),
`press_page1_v005.py [--html-only]`, `templates/puzzle-dojo/styled-v1/build_html.py`. Renders (PNG/PDF) and the ten-page
proof (`tools/build_sprint_proof.py proof-hq20261214`) need Playwright Chromium, which this cloud environment cannot
download; they run on the Windows workstation (`../sprint-2026-12-13/windows-render/`). Earlier candidates
(`sprint-2026-12-13/pages/*_up020*`, Front Page v001–v004) and the authoritative masters are not rewritten.

## Where each decision lives in the sources

Editorial layers are versioned overlays read by `templates/newspaper-pages/up018.py` after UP-018 and UP-019
(the originals stay on disk): `../hq-2026-12-14/revisions/`.

| # | Change | Source |
|---|---|---|
| 13 | `benchmark_sha256` → `page_one_execution_benchmark_sha256` (`07d4e833…3691`) + `golden_image_sha256` (`d424a288…f39d9`); both images unchanged | `design-system/issue-production-v1/page_contract.json`; consumers `tools/assemble_issue_proof.py`, `tools/validate_page1_candidate.py`; test `test_decision_13_contract_names_both_assets` |
| 14 | Page 1 dangling reference → "The newsroom has not confirmed that an organized group caused these incidents." Page 3 keeps its sentence, where the "Foot Clan" antecedent is printed. | `press_page1_v005.py` |
| 15 | Page 3 waterfront ledger entry → HQ's exact wording | `copy_edits.hq20261214.json` (neighborhood-watch) |
| 16 | "the black clothing matches" → "witnesses described similar dark clothing", still under Unconfirmed (Page 3 list, Page 1 box) | same file; `press_page1_v005.py` |
| 17 | Page 2 pencil note → "LOUDER IS NOT CLEARER." | `copy_edits.hq20261214.json` (city-beat) |
| 18 | Page 2 "details on Page One" → "Page 1" | same |
| 19 | Page 6 caption credit "— D. K." → "— A reader" | `credits_classifieds.hq20261214.json`; `press_pages_5_10.py` caption |
| 20 | Mending circle Wednesday; Soup exchange Sunday; Noticeboard refresh Monday; Listening Hour Thursday, early afternoon | `calendar.hq20261214.json`; `copy_edits.hq20261214.json` |
| 21 | Public collection point → "staffed press drop" (Page 1 and Page 2 RETURNED note; CLS-021 contact on Page 7). "Press drop workbench" and poll wording kept. | `copy_edits.hq20261214.json`, `press_page1_v005.py`, `credits_classifieds.hq20261214.json` |
| 22 | 7A BEAR kept with its provenance | no change |
| 23 | 25A LAMP clue → "Green ___ community room, listed in the City Beat calendar"; answer, letters, crossings, grid unchanged | `assets/puzzle-dojo/original-v1/data/crossword.json`, `tools/data/crossword_vocab.psv`, `puzzle-dojo/original-v1/CROSSWORD_PROVENANCE.md`, styled Page 8, playtest pack v2 (`puzzle-dojo/playtest-v2-2026-12-14/`) |

## Checks HQ asked for before implementing

- **Decision 15 (witness records).** No separate witness-record files exist in the repository; the authoritative
  accounts are the accepted newsroom copy. Each element is supported there: Page 3 body (shopkeeper: latch bent inward,
  two sets of steps, three muddy marks, nothing reported missing); Page 2 lead (two residents at the locked waterfront
  service entrance: "four people" against "maybe two"; neither saw faces). The uncertainty is kept: no count or identity
  is asserted.
- **Decision 19 (LTR-010 provenance).** The caption quote "Harbor Wrap & Roll wraps an Italian for travel." is the first
  sentence of `content/letters/revisions/LTR-010.up019.json`, verbatim. LTR-010 itself is not printed in Issue 001; its
  byline record ("D. K.") is unchanged. Only the Page 6 caption credit changes.
- **Decision 20 (rooms and weekdays).** After the moves, no room has two events at the same time:
  green-lamp community room: Sat one bell before noon, one bell after noon, two bells after noon (Page 2 fog-safety talk),
  closing time; Sun two bells after noon (soup); Mon evening (story circle); Wed evening (mending); Thu early afternoon
  (listening hour), evening (chorus). Press drop workbench: Tue early evening, Fri evening, Sun two bells after noon.
  Harbor Steps notice board: Sun first afternoon bell, Mon morning bell, Wed lamp-lighting. Weekdays now agree with the
  printed classifieds (CLS-018 "Sundays" soup pot; CLS-015 "Thursday rehearsal").
- **Decision 23.** The Page 2 calendar prints "Green-lamp community room" twice, so the new clue is answerable from the
  issue. The clue is 7 characters longer; its fit in the Page 8 clue column can only be judged on the Windows render.

## Not integrated at revision 8 (resolved by the art integration below)

- **HQ Art Acceptance 005 (AD-P09-01 Seagullotine, `dfc9ad16…8e71`).** No file with that SHA-256 exists in the uploads,
  the project files, the repository (all branches) or the Page 9 thread. Only the Art Desk's R1 patch (`a8c4c7f9…`) and
  the patch kit (PR #42) are on file; no R2–R4 patches or assembled `source_raster.png`. No approval record written,
  Page 9 not changed. Needs: the assembled raster, or the four final patches, sent to this project.
- **Acceptance 004 (AD-P10-01, `07321b51…b244`).** Text not recovered; no record written. AD-P10-01 v001, Collector's
  File r4, alpha channel, Sewer Cap No. 001 and the collector frame are untouched (PR #45, page 10 thread).

## Art integration (2026-12-14, HQ Art Acceptances 005 and 004, Collector's File r4)

Nick relayed HQ's "Artwork Handoff Recovered" on 2026-12-14T23:08Z with the Page 9 and Page 10 art packages and HQ's
authorization relay (`../sprint-2026-12-13/directives/HQ_ARTWORK_AUTHORIZATION_RELAY_2026-12-14.md`). This is a
separate versioned change on branch `issue-001/art-integration-2026-12-14`, stacked on PR #43 (`f4cb173`). Everything
above is unchanged; Pages 9 and 10 below replace the Page 9 and Page 10 rows for the current candidate.

| Page | Candidate | HTML sha256 (fonts embedded) |
|---|---|---|
| 9 | `pages/…page_9_puzzle_dojo_styled_candidate_art20261214.html`: the styled Page 9 with the Seagullotine panel showing AD-P09-01 v001 (`source_raster.png`, `dfc9ad16…8e71`) through `templates/newspaper-pages/components-art20261214/seagullotine-panel.ap005.svg` (`09302e44…0837`), same ink-matte panel as before | `79df178e395fb7880043ff70b4596bad890969e3b448fff009de69862bb335c8` |
| 10 | `pages/…page_10_back_page_candidate_art20261214.html`: candidate 2026-12-14 Page 10 with AD-P10-01 v001 (`cap-002.png`, `07321b51…b244`) in the collector-frame mat, alpha kept, tab unchanged, and Collector's File r4 (`../up-019/revisions/page10.r4.json`) | `7619865aee08d8798d9d8ddab847b608320c2fb1737405d7e99818c583a44a0b` |

Builder: `templates/newspaper-pages/build_candidate_art20261214.py [--html-only] [9 10]`, bound by
`ART_BINDINGS_P09_P10.json`: it refuses to build unless each art file has its accepted SHA-256 and an art-only
`approval.json` for that exact file. The styled Page 9 master and component, the earlier candidates and
`page10.up019.json` (r2) stay as they are.

What the sprint check `candidate_art20261214` proves (source level, no browser): both pages rebuild byte-identically;
the panel generator reproduces the committed styled Seagullotine component when given the original art, and Page 9
differs from the committed styled master only in that one panel reference; Page 10 differs from the candidate
2026-12-14 Page 10 only in the frame mat, the Collector's File text, the feature box title and the feature columns;
every r4 block is printed verbatim; "ARTWORK PENDING" is gone.

### Collector's File r4 mapping (for HQ proofing)

- Collector's File: r4 heading "#002 — PORTLAND HARBOR" (r4 has no full stop; r2 had one), r4's three opening
  paragraphs, then "Collect • clip • trade • do not feed to alligators." and the italic closing line "These caps are
  fictional collectibles, not copies of actual municipal hardware."
- Feature box: r4's three headed sections, verbatim. DESIGN HISTORY's two paragraphs run together, because each column
  is one paragraph. The page prints a full stop after each run-in heading, as it did for r2.
- Feature box title: r4 gives none, and r2's "FIELD NOTES: READING A HARBOR CAP" would repeat r4's "FIELD NOTES —
  WHAT TO LOOK FOR". The box uses r2's own approved label "COLLECTOR'S DESK". HQ confirmed "COLLECTOR'S DESK" as the
  production candidate's Page 10 feature-box title on 2026-12-15 (`../sprint-2026-12-13/directives/HQ_ISSUE_001_WINDOWS_PROOF_AUTHORIZATION_2026-12-15.md`);
  the page already prints it, so nothing changed.

### Records

- `art-desk/replacements/AD-P09-01/v001/`: the full Art Desk package (assembled raster, four final patches, earlier R1
  patch in `history/`, evidence, checksums), `note.md`, and `approval.json` for Acceptance 005. The correction masks,
  regions and patch kit are under `art-desk/corrections/AD-P09-01/` (from PR #42, unchanged). The original
  Seagullotine (`ffedc48b…`) in `assets/puzzle-dojo/art/` is unchanged.
- `art-desk/replacements/AD-P10-01/v001/`: the intake from PR #45 (`203cf70`), unchanged, plus `approval.json` for
  Acceptance 004.
- Both records say `approved_on: UNVERIFIED`; 2026-12-14 is the relay and recording date only, as the relay asks.

Renders, `art20261214_pixels` and the ten-page proof `tools/build_sprint_proof.py proof-art20261214` run on the Windows
workstation (`../sprint-2026-12-13/windows-render/`, steps 05c, 09c, 13b).

## Front Page v006 correction (2026-12-15, HQ Front Page v006 Correction Authorization)

The Windows run at `0f12444` stopped at step 05a: Front Page v005 overflowed AROUND THE BLOCK at the 8pt floor
(fill 1.02), because Decision 21's "staffed" adds one line (Windows Proof Defect 001;
`../sprint-2026-12-13/FRONT_PAGE_V006_CORRECTION_2026-12-15.md`). HQ authorized Front Page v006, and it replaces v005 as
the candidate's Page 1:

| Page | Source of the candidate | HTML sha256 (fonts embedded) |
|---|---|---|
| 1 | `page-1-portland/v006/` from `templates/newspaper-pages/press_page1_v006.py` (v005 + one scoped CSS rule) | `66d3d7fe9bf20cf915a82e2dc80ed2048c6b9a8b673901aa2aa3eb5ced796d3f` |

The rule is `.box[data-name='AROUND THE BLOCK'] .bd .it:last-child{margin-bottom:0}`. The v006 HTML is byte-for-byte the
v005 HTML with that rule added before `</style>` and the version in `<title>`; every word, the 8pt minimum, the box
geometry, fitting range, art, ads and banner are v005's. v001–v005 and the Golden Image are unchanged. Both ten-page
proofs (`proof-hq20261214`, `proof-art20261214`) place v006. Checks: `validate_page1_candidate.py --v006`, sprint check
`candidate_hq20261214` (`page_1_v006_rebuilds_identically`, `page_1_v006_is_v005_plus_scoped_rule_only`), and after the
render `tools/check_page1_v006_fit.py` (13 zones, 0 overflowing, AROUND THE BLOCK at or above 8pt).
