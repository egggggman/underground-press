# UP-017 production reproducibility issues

Tracked, not fixed: each fix changes build output or a provisional treatment and needs HQ's go-ahead. Foundation: UP-016C `3132c11`. Nothing below alters any approved advertisement, protected puzzle geometry or page content.

## RPR-001 — golden-skin builders reference font files no script produces
- **Symptom.** `python3 templates/puzzle-dojo/golden-skin/build_components.py …` fails with `FileNotFoundError: …/golden-skin/fonts/Bangers-Regular-ascii.woff`. Hit during UP-016C; worked around by deriving the overlay from the committed component SVGs.
- **Cause.** `golden-skin/fontcss.py` (and `typeset-v2/typeset_v2.py`) name `*-ascii.woff` subsets. `*.woff` is git-ignored (D-006: font binaries are not stored). The only generator, `templates/newspaper-pages/fetch_fonts.py`, writes `*-latin.woff`. No script or commit ever produced the `-ascii` names, so a clean checkout cannot rebuild masthead/footer/scorecard components, and neither can `typeset_v2`.
- **Evidence.** In-memory test (no files written): with the names mapped to `-latin.woff`, the builder output for `masthead-p8/p9`, `footer-p8/p9` and `scorecard` equals the committed SVGs after the embedded font blobs are removed (all five identical); only the blobs differ because the subsets differ.
- **Impact.** Components cannot be regenerated on a clean machine; the committed SVGs (which embed their fonts) keep every current render reproducible, so no page is affected today.
- **Proposed fix (needs approval).** Map `FACES` and `typeset_v2` to the `-latin` files that `fetch_fonts.py` produces, add a preflight check that fails with a clear message and the `fetch_fonts.py` command when a face is missing, and add a test that rebuilds the five components and compares them to the committed ones ignoring font blobs. Regenerated components would carry different font bytes, so they would ship as a new versioned overlay, not overwrite golden-skin.
- **Status.** Open. Owner: production tooling. Blocks: component regeneration only.

## RPR-002 — press treatment is not spatially stable (content-dependent grain)
- **Symptom.** Changing a few thin bands of the clean Page 8 layer (UP-016C: the masthead rule and the footer strip, 137,097 changed pixels) changed 6,836,949 of 6,893,568 pixels of the treated page, with a maximum difference of 209/255. The same input gives identical output every time, so the treatment is deterministic but not local.
- **Cause (isolated).** `templates/newspaper-pages/press_treatment.py` draws the paper-flattening sample with `rng.choice(len(ys), size=min(len(ys), 150000), replace=False)`. The number of bare-paper pixels (`len(ys)`) depends on global percentile masks, so any edit that shifts those percentiles changes how much of the shared random stream that call consumes, and every grain, wear and misregistration field drawn afterwards from `rng` is re-rolled.
- **Evidence.** In-memory experiment on the UP-016C before/after layers: giving that one call its own generator (`default_rng(seed + 7919)`) cut the changed treated pixels from 6,836,949 to 430,405 (about 94% fewer), the remainder being filter spread and global normalisations (`_unit`, paper-tone median, percentile masks). A 4×4-pixel edit that does not change the paper mask changed only 37 pixels, so the problem appears only when an edit changes the paper-mask pixel count.
- **Impact.** Every Page 8-9 content change re-rolls the grain over the whole page, so before/after comparison of the composite needs block-averaging (as in UP-016C) and press-treated proofs cannot be diffed pixel by pixel. Protected ink and ad regions are unaffected because they are composed outside the treated layer.
- **Proposed fix (after the paper/ink calibration, since B2 and "stronger" are provisional).** Give each noise field its own generator via `np.random.SeedSequence(seed).spawn(n)`; keep the paper-flatten sample on its own stream; replace per-image statistics used for normalisation with fixed constants where practical; add a regression test: treat an image and a locally edited copy, assert the treated difference is confined to the edit plus a blur margin.
- **Status.** Open. Changing the treatment changes the look of every treated page, so it must not happen before editor acceptance of the treatment.

## RPR-003 — tracked Puzzle Dojo HTML contains machine-specific absolute paths
- **Symptom.** `issues/issue_001/production/puzzle-dojo/styled-v1/issue_001_page_{8,9}_puzzle_dojo_styled.html` reference components as `file:///home/claude/underground-press/templates/…`. The tracked HTML renders only at that path and diffs differently on any other checkout.
- **Cause.** `styled-v1/build_html.comp()` uses `Path.as_uri()` for absolute URIs.
- **Proposed fix.** Emit paths relative to the HTML file, or normalise to a placeholder resolved at render time; verify with the styled validator and the ink/background pixel comparison used in UP-016C.
- **Status.** Open, low risk. Not fixed here because it rewrites tracked masters.

## Resolved during UP-017
- `placement.json` for the six commissions pointed `existing_art_reference` at `packets/AD-Pnn-01.existing.jpg`, which never existed; the real files are `packets/pNN_00.existing.jpg` (`p09_05` for Page 9). References corrected; slot rectangles, target pixels and every other field are unchanged.
