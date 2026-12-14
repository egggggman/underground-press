# Issue 001 art integration report (2026-12-14): Acceptances 004 and 005, Collector's File r4

Directive: HQ "Artwork Handoff Recovered", relayed by Nick 2026-12-14T23:08Z
(`directives/HQ_ARTWORK_HANDOFF_RECOVERED_2026-12-14.md`) with `AD-P09-01-v001.zip`, `AD-P10-01-v001.zip` and
`directives/HQ_ARTWORK_AUTHORIZATION_RELAY_2026-12-14.md` (byte copy, sha256 `8d27f208…c389`).
Starting checkpoints: PR #43 `f4cb173` (candidate 2026-12-14), PR #44 `59a7599` (closure register revision 8),
PR #42 `d4ccc89`, PR #45 `203cf70`. Branch: `issue-001/art-integration-2026-12-14`, stacked on PR #43, draft.
No merge, no publication, no new artwork, no proofing or print approval. Physical Prototype 001 not started.

## A. Integrity (from the original uploads)

| Item | Result |
|---|---|
| `AD-P09-01-v001.zip` (`d373ec20…9926`), 22 entries | zip test OK; every file matches the package `SHA256SUMS.txt` |
| `AD-P10-01-v001.zip` (`ff274c29…8022`), 7 entries | zip test OK; every file matches the package `SHA256SUMS.txt` |
| Page 9 `assembled/source_raster.png` | `dfc9ad16972dd09e1b6addbcc526e5838985463e705ffffec4d72985e1c78e71` = Acceptance 005 |
| Page 10 `cap-002.png` | `07321b51fc4cdf7bab2a55b5e4294ceb041ad93919acc575cff72c00499ab244` = Acceptance 004; byte-identical to the PR #45 intake |
| Collector's File r4 source in PR #45 | `bad98c5926ff1f956c3b553c55c210be17a32a73cfab09edacefe355d4de4050` = the relay; byte-identical |
| Page 9 independent reassembly | `tools/ad_p09_01_patch_kit.py assemble` from the original Seagullotine (`ffedc48b…`, unchanged) and the four final patches: PASS; 98,372 authorized pixels; 1,474,492 protected pixels, 0 changed; all four regions changed; result byte-identical to the delivered raster. Repeated from the committed copies: same. |

Art files were committed from the uploads, never from shared-folder copies.

## B. Records (one each, no duplicates)

- `art-desk/replacements/AD-P09-01/v001/approval.json`: Acceptance 005, art only, `dfc9ad16…`.
- `art-desk/replacements/AD-P10-01/v001/approval.json`: Acceptance 004, art only, `07321b51…`; carries the
  Collector's File r4 binding (`bad98c59…`).
- Both: `approved_on: UNVERIFIED`, `recorded_on: 2026-12-14`. The relay gives no original authorization date and says
  not to infer one. (The 2026-12-14T03:04Z continuation said Acceptance 005 was "originally issued December 13, 2026";
  the original record has not been seen, so that date is noted in the record, not used.)
- Accepted deviations and HQ's review conditions are copied into each record. Neither record approves placement,
  press treatment, physical print or publication.
- Preserved: the Page 9 original, masks, regions and patch kit (`art-desk/corrections/AD-P09-01/`, from PR #42), the
  earlier R1 patch (`a8c4c7f9…`, in `v001/history/`), the four final patches and evidence; the Page 10 intake, its
  evidence, the r3 and r4 drafts and the live r2 copy.

## C. Integration (separate versioned change)

`templates/newspaper-pages/build_candidate_art20261214.py`, bound by
`candidate-2026-12-14/ART_BINDINGS_P09_P10.json`. Details and the r4 field mapping:
`../candidate-2026-12-14/README.md` section "Art integration".

| Page | Change | HTML sha256 |
|---|---|---|
| 9 | Seagullotine panel shows the accepted raster (same ink-matte panel; new component `templates/newspaper-pages/components-art20261214/seagullotine-panel.ap005.svg`); nothing else | `79df178e395fb7880043ff70b4596bad890969e3b448fff009de69862bb335c8` |
| 10 | cap-002 in the collector-frame mat (alpha kept, tab unchanged); Collector's File and Collector's Desk from r4 | `7619865aee08d8798d9d8ddab847b608320c2fb1737405d7e99818c583a44a0b` |

Decisions 13–23 are unchanged; the new art does not touch them. Advertisements, puzzle geometry, Sewer Cap No. 001, the
collector frame and all historical evidence are unchanged (sprint check `protected` passes).

For HQ in proofing: the feature box title (r4 gives none; the box uses r2's approved label "COLLECTOR'S DESK"), the
r4 heading without a full stop, and DESIGN HISTORY's two paragraphs printed as one column paragraph.

## D. Validation (cloud computer)

| Check | Result |
|---|---|
| `tools/validate_repo.py` | passed |
| pytest | 88 passed, 1 failed (`test_rpr003_portability`: needs Chromium). New: 13 Page 9 correction and patch-kit tests, 3 art-integration tests |
| `tests/test_press_treatment.py` | 8/8 passed (inside the pytest run) |
| `tools/sprint_2026_12_13_checks.py` | bindings, art_html, v004_html, protected, candidate_hq20261214, candidate_art20261214 PASS; pixel checks need renders |
| `validate_pages_5_10_content.py` | passed (masters), `--candidate` and `--candidate-art` |
| `validate_page1_candidate.py` | v003 and v005 valid |
| `validate_up019`, `validate_editorial_inventory`, `validate_page_4_selection`, `validate_puzzle_dojo` | passed |
| `validate_puzzle_functional` / `validate_puzzle_original` | 67/67, 39/39 |
| `art_replacement_intake.py` | AD-P09-01 and AD-P10-01 v001: ART APPROVED (art only), dimensions and format OK |
| `render_preflight.py` | recorded HTML checksums 16/16 match, LF, fonts 7/7; fails only on Chromium and tesseract (environment) |

The `protected` check had failed at `f4cb173` because the playtest pack v2 (HQ: "Prepare the corrected Puzzle Dojo
playtest pack") was not on its list of authorized changes; it is now listed and the check passes.

Not run here: every render, `art20261214_pixels`, `validate_puzzle_styled.py` and the ten-page proofs (Chromium
blocked by the environment, accepted by HQ on 2026-12-13).

## E. Windows rendering package

`windows-render/render_issue001.ps1` adds steps 05c (Pages 9 and 10 art candidate), 09c (`--candidate-art`) and 13b
(`proof-art20261214`, all ten pages with accepted art). `RENDER_WINDOWS.md` and `RENDER_HANDOFF.md` section 0 name the
branch, commands, expected outputs and pass conditions, including HQ's actual-size review conditions.
`render_environment.json` records the new HTML and component SHA-256 values for the preflight.

## F. Branch reconciliation plan (no merges here)

Merge order when HQ authorizes merging: #38 → #40 → #41 → #43 → this branch; #44 (register) last. This branch
already carries every file that PRs #39 (11 files), #42 (24) and #45 (20) add or change, byte-identical (checked
file by file against their heads), except `art-desk/replacements/STATUS.md`, which the intake tool regenerates here
with both approvals. So #39, #42 and #45 can be closed without merging once this branch merges, or merged first;
merging them first would only conflict on that generated STATUS.md, which is regenerated. All PRs stay draft.

## G. Status for physical proofing

READY for the Windows render and then physical proofing, with nothing missing in the sources: all ten pages have
accepted art bound by checksum, Decisions 13–23 and Collector's File r4 are in place, and every check that can run
here passes. Not yet done, and needed before physical proofing: the Windows render (steps 05c, 09c, 13b and the pixel
checks), then the human Puzzle Dojo playtest; physical print acceptance and publication authorization stay with HQ.
