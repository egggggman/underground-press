# AD-P03-01 v003 (R1 reconciled): intake review (2026-12-12)

Intake only. **No `approval.json` exists; this is not art approval.** Approval is HQ's decision, bound to the sha256 below.

| Check | Result |
|---|---|
| `art.png` | 1958 x 1250 RGB, 300 dpi metadata, sha256 `96f438c56c0b82d4b55d2e91daf72c8140c75e2a1e0c47a21fcdaa30b10835f7` (matches `SHA256SUMS.txt` and `CLAUDE_HANDOFF.md`) |
| Manifest | `sha256sum -c SHA256SUMS.txt`: all ten files OK (art, source, edit-source, authorized-region, difference-mask, note, handoff, v001-source, v002-art, v002-source) |
| Earlier versions | v001 evidence and v002 untouched. `v002-art.png` and `v002-source.png` here are byte-identical to `v002/art.png` and `v002/source.png`; `v001-source.png` is byte-identical to `v002/v001-source.png` |
| Earlier v003 zip | The note and handoff say an earlier v003 zip exists and is superseded for intake only. **The newsroom never received it**; nothing from it is in the repository |
| Authorized region | `authorized-region.png` is byte-identical to `corrections/AD-P03-01/masks/R1_central_shadow_group.png` (sha256 `d3720ead…27845175`, 229,070 px) |
| **Correction check** | `python tools/ad_p03_01_correction.py verify .../v003/art.png`: **PASS**. 0 pixels changed outside R1; 186,864 of 229,070 changed inside (81.6 percent), bbox x 708 to 1291, y 219 to 773. Report: `correction_check.json`. Matches the Art Desk's figures |
| `difference-mask.png` | Equals the set of pixels that differ from v002 (186,864 px) |
| `source.png` | The earlier v003 composite at 1958 x 1250 (sha256 `073cff11…4d2dfc`): identical to `art.png` inside R1 and changed 2,186 pixels outside it (x 702 to 1076, y 432 to 774, along the mask edge). Those pixels are restored to v002 in `art.png` |
| `edit-source.png` | The generated edit, 1570 x 1002. `source.png` is not a plain Lanczos resize of it (differences up to 132 inside R1), so some blending was done at production scale |
| Validator | `python tools/art_replacement_intake.py`: exit 0, AD-P03-01 "v003 CANDIDATE: passes intake (NOT approved)". Tests: `test_ad_p03_01_correction.py` 6 passed, `test_art_replacement_intake.py` 4 passed |
| **Shadow ambiguity** | Improved. No hats, faces, necks or separate shoulders remain; the group reads as one smeared, overlapping mass. Its top edge has four or five soft rounded bumps (about x 880 to 1230, y 245 to 310). They have no hats and run together, but they are the one place a reader looking for heads could try to tally. Judge at actual size |
| Residual shadow outside R1 | The v002 shadow of the right-hand figure's body is still visible between the railing posts (about x 1240 to 1300, y 440 to 560). It was protected by design. It has no head, but its rounded top sits just under the rail |
| **Seams at the mask edge** | Measured as the colour jump across the edge, v003 against v002 at the same place (median / 90th percentile): left edge 20 / 63 vs 8 / 81, so a faint vertical seam shows about 12 px inside the panel's left border (x about 708, y 500 to 770); along the red line 8 / 20 vs 3 / 11, slight; along the railing 10 / 26 vs 7 / 25, close to the original; top edge and around the railing cap unchanged (the edit did not reach them) |
| Unchanged | Lamp, pipes, railing, red line and rings, stairs, waterfront, delivery passage, cream border, gutters and caption area: pixel-identical to v002 |
| Handoff file | Again names "eggggggman/underground-press" (seven g's). The real owner is `egggggman`. Intake went to the real repository, on the correction-package branch (draft PR #41) |

Next gates (all pending): HQ editorial review of the shadows, HQ exact-file art-only approval (`approval.json` bound to the sha256 above), wiring on a separate versioned change, actual-size proof (including the latch scratch from v002), press treatment, physical proof. Nothing here is wired into any page.
