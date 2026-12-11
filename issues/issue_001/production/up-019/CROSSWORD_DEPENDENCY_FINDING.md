# Crossword dependency finding (UP-019 sec.4)

**Finding: no puzzle change is needed or proposed. The crossword is unchanged.**

- The Great Lost Bear feature on Page 6 was replaced by "The Table After the Meeting" (The Wandering Gull Tap). The historical Great Lost Bear records are preserved.
- The only live Great Lost Bear reference in the printed grid is **7-Across BEAR, "Great Lost ___ (restaurant and bar)"** (`issues/issue_001/assets/puzzle-dojo/original-v1/data/crossword.json`, `CROSSWORD_PROVENANCE.md`, `ANSWER_KEYS.md`, styled `p8.facts.json`).
- The clue names a real Portland, Maine establishment as a trivia answer and makes no claim about it that depends on the removed feature. Independent public sources confirm the establishment exists: the Great Lost Bear, a bar and restaurant at 540 Forest Avenue, Portland, Maine, established 1979 (Wikipedia, Food Network, VisitMaine and visitportland.com all list it). The clue is therefore independently supported and stands on its own.
- Other Great Lost Bear / Quality Shop clues (RANCH "Great Lost Bear's legendary dressing"; SHAMOS, ITALIAN, SANDWICH, QUALITYSHOP) exist only in the unused vocabulary list `tools/data/crossword_vocab.psv`, not in the printed grid. They are untouched. **Caution for any future grid:** they carry real-business claims and should be re-sourced before use.
- Answer, grid, crossings, difficulty and solving experience are untouched; protected puzzle files are byte-identical (validators below). A puzzle correction would need separate HQ approval and full validation; none is requested.

Observation for HQ (not acted on): the approved ad "The Gull & Ladle" sits on Page 6 near "The Wandering Gull Tap"; Page 2 notes say "Zory's Donuts" while the approved ad is "Tony's Donuts".
