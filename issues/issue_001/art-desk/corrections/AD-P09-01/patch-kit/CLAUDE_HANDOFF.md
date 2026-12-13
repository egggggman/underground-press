# CLAUDE_HANDOFF: AD-P09-01 Seagullotine patch delivery

For the newsroom intake. The Art Desk fills in the delivery section and sends this file with the four patches and the `assembled/` folder.

## Delivery (Art Desk fills in)

- Version: v001 (or next unused vNNN)
- Date:
- Author / tool:
- Patch SHA-256s (from `assembled/assembly_report.json`): R1 … R2 … R3 … R4 …
- Candidate `assembled/source_raster.png` SHA-256:
- Assembly result: acceptance PASS/FAIL; changed protected pixels; all_four_regions_changed
- Deliberate choices and assumptions (one paragraph):

## Fixed facts (do not edit)

- Original: `issues/issue_001/assets/puzzle-dojo/art/seagullotine-issue-001.png`, 1536 x 1024 RGB, sha256 `ffedc48bf4eae625daf1df85edefd2fc87a31b9129750f2c72c9772e98773759`. Never overwritten.
- Official masks: `issues/issue_001/art-desk/corrections/AD-P09-01/masks/` (PR #39), checksums in its `manifest.json`. Union 98,372 px authorized; 1,474,492 px protected.
- Regions: R1 CANAL STREET sign → PORTLAND BELOW; R2 Tony's poster → CLIP & SAVE coupon; R3 plaque lettering → UP turtle-shell mark; R4 subway-style map → fictional Portland utility-tunnel map. Mystery Chamber headline retained.

## Newsroom intake steps

1. Put the four patches in a clean folder and re-run the assembly yourself: `python tools/ad_p09_01_patch_kit.py assemble --patches <dir> --out <out>`. Check that the candidate SHA-256 matches the one above (assembly is deterministic) and that acceptance is PASS with 0 changed protected pixels and all four regions changed.
2. Place the candidate as a NEW file at `issues/issue_001/art-desk/replacements/AD-P09-01/vNNN/source_raster.png` with `vNNN/note.md` (source, tool, date, author, choices) on its own branch; earlier versions are never overwritten.
3. Run `python tools/ad_p09_01_correction.py verify` on the placed file and `python tools/art_replacement_intake.py` for identity, dimensions and checksum.
4. Hand to HQ for art-only review. Approval, if given, is HQ's `vNNN/approval.json` (scope "art-only", checksum-bound). The newsroom does not write approvals.
5. No wiring, press treatment, print or publication from this handoff. PR #38 and PR #39 stay draft.
