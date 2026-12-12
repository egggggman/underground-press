# AD-P03-01 v002: intake review (UP-019, 2026-12-12)

Intake only. **No `approval.json` exists; this is not art approval.** Approval is HQ's decision, bound to the sha256 below.

| Check | Result |
|---|---|
| `art.png` | 1958 x 1250 RGB, 300 dpi metadata, sha256 `a944ffb6b47b89a5d0e09654606e25a92178ef48aeb48b377b8d22e01485818f` (matches `SHA256SUMS.txt` and `CLAUDE_HANDOFF.md`) |
| Manifest | `sha256sum -c SHA256SUMS.txt`: art.png, source.png, v001-source.png, note.md, CLAUDE_HANDOFF.md all OK |
| Brief | `briefs-up019/AD-P03-01/BRIEF.md`, blob `ac1a5e2e5231ad6558af555341eabbf3daf4fd2f` at b5f7310 (the commit `note.md` cites): same blob on this branch, so the brief is unchanged |
| Earlier versions | None in the repository: `v001/` holds only `.gitkeep` on this branch, on `art-desk/ad-p09-01-correction-package` and on `issue-001/closure-register`; no other branch has an AD-P03-01 slot. v001 was never taken in, so nothing is overwritten |
| Original retained | `source.png` 1570 x 1002 RGB, sha256 `2697b845…12e8439b7`; `v001-source.png` 1570 x 1002 RGB, sha256 `08ad7704…6a4a6f`, kept byte-for-byte as historical evidence inside this v002 package (it is part of the delivered manifest) |
| Processing | `art.png` equals a Lanczos resize of `source.png` pixel for pixel (max difference 0): no crop or added effects. Aspect 1.5664 vs slot 1.5667. Effective source resolution about 241 ppi at 470 pt |
| v001 to v002 | About 50 percent of source pixels changed by more than a small threshold (38 percent in the vignette area, 90 percent in the lower band, where the green caption block became cream). Composition, three vignettes and red line are the same; the figure group was redrawn |
| Three linked vignettes | Waterfront door with a visibly bent latch and three muddy shoe prints on the step; green-lamp stairwell; delivery turn with a dark grey cloth caught on a screw. Red line and three red rings link them left to right: met |
| **Unreadable number of figures** | **Not met.** Five separate head-and-hat shapes (round brimmed hats) are clearly countable in the stairwell; they read as five people, not as "four or one tall one". v001 showed about six. Disclosed by the Art Desk |
| **Calm lower 22 percent** | **Not met by 20 px.** The quiet cream band runs from y 995 to 1249: 255 px, **20.4 percent** (22 percent would start at y 975). Rows 975 to 994 are the bottoms of all three panels across the full width (water, steps, stair tread, cloth, wall): no key detail there; the red line and rings end at y 968. The band itself is flat (RGB std under 1, no pixel more than 15 off the median) |
| Caption ground colour | Band is cream about `#fdeeca`, lighter than the page paper `#ecdcb0` in `press_props.py`; the caption strip covers most of it, but edges may show as a lighter patch until the press treatment is applied |
| **Frame / perimeter** | Cream border 11 px at the top and 14 px at left and right, plus cream gutters of 14 and 15 px between vignettes. The brief asks for no frame; disclosed by the Art Desk as a narrow cream perimeter |
| **Surface texture** | Wood grain, peeling paint, scratchy hatching and wall grime are drawn into every vignette. High-frequency detail in the drawn area (mean absolute Laplacian 14.3) is similar to AD-P06-01 v001 (13.8) and lower than AD-P05-01 (19.9) and AD-P07-01 (19.2). No paper grain in the cream areas. Baked in by drawing, not by press treatment; disclosed |
| Readable text | None in signage or windows. One mark on the bent latch plate looks like a "2" or "?" at close range (about 25 px tall); check at actual size, since the brief rules out numbers |
| Safe area (24 px) | Red line and rings sit inside (x 204 to 1923, y 287 to 968; right ring 35 px from the edge). Latch, prints, lamp and screw are inside. Only panel edges and backgrounds reach the 24 px margin |
| Prohibited content | No faces, weapons, blood, injury, real signage, New York material or Foot Clan. Figures are shadows only. The cloth is a large drape rather than a scrap |
| Handoff file | Names the repository as "eggggggman/underground-press" (seven g's). The real owner is `egggggman` (six g's); intake went to the real repository. The handoff's "do not push without HQ intake authorization" line is Art Desk data; this intake follows the page 05 to 07 precedent on draft PR #38 |
| Provenance | ChatGPT ImageGen, Art Desk direction, 2026-12-12, per `note.md`; no layered source |
| Validator | `python tools/art_replacement_intake.py`: exit 0, AD-P03-01 "v002 CANDIDATE: passes intake (NOT approved)"; `tests/test_art_replacement_intake.py` 4 passed |

Next gates (all pending): HQ exact-file art-only approval (`approval.json` in this folder bound to the sha256 above), wiring on a separate versioned change, actual-size proof, press treatment, physical proof. Nothing here is wired into any page.
