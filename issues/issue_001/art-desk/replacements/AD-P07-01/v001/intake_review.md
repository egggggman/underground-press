# AD-P07-01 v001: intake review (UP-019, 2026-12-12)

Intake only. **No `approval.json` exists; this is not art approval.** Approval is HQ's decision.

| Check | Result |
|---|---|
| `art.png` | 1958 x 1250 RGB, 300 dpi metadata, sha256 `4c40cad462c33094eb5b428fd0d51981908a84279c904f7b8aa1cd8b997a0b10` (matches `SHA256SUMS.txt` and `CLAUDE_HANDOFF.md`) |
| Manifest | `sha256sum -c SHA256SUMS.txt`: art.png, source.png, note.md, CLAUDE_HANDOFF.md all OK |
| Brief | `briefs-up019/AD-P07-01/BRIEF.md`, blob `1c1c551fbe027b6ed8f68019199b5d6f5e673e90` at b5f7310: same blob on this branch, so the brief is unchanged |
| Original retained | `source.png` 1570 x 1002 RGB, sha256 `09c1a8be…c79c3c`, byte-identical to the Art Desk original |
| Processing | `art.png` equals a Lanczos resize of `source.png` pixel for pixel (max difference 0): no crop or added effects. Aspect 1.5664 vs slot 1.5667. Effective source resolution about 241 ppi at 470 pt |
| Six category cards | Six cards of equal weight in a 3 x 2 grid, headers as colour bands only (red, green, mustard; each colour used twice): met |
| Other required details | layered older papers, tear-off tabs (one card), coloured thumbtacks, rubber-banded stack (left edge), feather in the top-left corner as the Seagullotine nod: present |
| **Fresh card pinned square on top** | Not distinguishable. All six cards look equally fresh; none reads as the one new card on top. Disclosed by the Art Desk; editorial call or revision |
| Readable text | None. Card bodies are zigzag scribbles plus simple icons (star burst, sunrise, guitar pick, pizza slice). Some zigzags could be read as Z or W at a glance but form no words or numbers |
| Quiet right side | Plain cork from about x 1532 (78 percent) to the right edge, so about 22 percent is clear of objects: meets the 18 percent |
| Quote contrast | Cork mean relative luminance 0.26. Near-black ink #171812 on it: about 5.2:1 (above 4.5:1). Paper cream #f2e6c0: about 2.8:1, too low for a quote |
| Deviation: cork speckle | Dark flecks cover the quiet panel; its edge density (0.085) is close to the busy board (0.104). Baked in, not press treatment; disclosed. Check a pull-quote over it at actual size |
| Safe area (24 px) | Pins, scraps and the rubber-banded stack are cropped at the top, left and bottom edges by design; the six cards and the feather sit inside the safe area |
| Handoff file | Names the repository as "eggggggman/underground-press" (seven g's). The real owner is `egggggman` (six g's); intake went to the real repository |
| Provenance | ChatGPT ImageGen, generation bad87924-0f4b-46bb-b917-35c4ed2df267, per `note.md`; no layered source |

Next gates (all pending): HQ exact-file art-only approval (`approval.json` bound to the sha256 above), wiring on a separate versioned change, actual-size proof, press treatment, physical proof. Nothing here is wired into any page.
