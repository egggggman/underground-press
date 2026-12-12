# Human playtest checklist (gate G7) - Puzzle Dojo functional-v1

Automated checks prove structure, uniqueness, key consistency, printed-content fidelity and type size. They cannot prove that a
person can enjoy and complete a puzzle on paper. Do this on a **real print at 11 x 17 in** (or 100% on a proof), with a pencil, no answer key.
Record results in STATUS.json (`human_playtest`: PENDING -> PASSED/FAILED). A single fresh solver per puzzle is the minimum; two is better.

For every puzzle
- [ ] Can the solver start without asking what to do? (instructions complete)
- [ ] Is every printed character readable at arm's length, without squinting?
- [ ] Is there enough room to write letters/digits/answers in the grid or lines?
- [ ] Time taken: ______  Did they get stuck? Where? ______
- [ ] Solver's result matches ANSWER_KEYS.md.

Crossword
- [ ] Each clue leads to its answer; note any clue the solver finds unfair or wrong (watch: 14A, 43A, 60A, 19D ERLE, 31D IDLE).
- [ ] The ETH/EDH point at 42A: does the solver recover via 32D ROAD?
- [ ] Square numbers readable (6.2 pt).

Sudoku
- [ ] Reaches the single solution with logic alone (no guessing).

Neighborhood Search
- [ ] All 16 words found; list words readable (7.7 pt).
- [ ] Circled cells read left to right, top to bottom spell FOUNDYOURWAY.
- [ ] Editorial: is it acceptable that the circles are visible before the words are found?

Pizza Cipher
- [ ] Solver understands the wheel and direction without help; decodes MEET ME BELOW / CANAL STREET.
- [ ] Solver notices or ignores the Page 9 pointer (note which).

Sign-off (separate from this checklist): visual approval and print approval are different statuses and are not implied by a pass here.
