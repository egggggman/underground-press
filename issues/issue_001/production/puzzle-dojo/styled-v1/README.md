# Puzzle Dojo styled-v1 (UP-011) - CANDIDATE ONLY

Styled Pages 8-9 built on the validated original-v1 puzzles. Page One (Golden Image) untouched.
**Not visually approved, not print approved, not approved for publication.** Human playtesting still pending.

Pipeline: `templates/puzzle-dojo/styled-v1/{build_html,render_layers,compose_press}.py`. Background layer gets the full press treatment (profile "stronger"); solving ink gets only a light treatment; final = BG x INK. Approved ad art is protected pixel-faithful. Paper tone is estimated from side margins only.

Validation: `python3 tools/validate_puzzle_styled.py` -> 33/33 (DOM facts, legibility gates, overflow, decor-vs-ink, OCR of the printed raster for Sudoku/word search/crossword numbers/clues/ciphertext, ink IoU 0.89, plus the 39 original solution checks). OCR notes: tesseract cannot read a lone "I" or the detached Q tail, so those use glyph-shape checks (D2, D5b). Automated checks do not replace human review.

Files: HTML masters and previews tracked; `_generated/` (PNG, PDFs, 10-page proof) git-ignored and delivered separately. `functional_vs_styled_page8.jpg`, `golden_image_comparison_*.png` for editorial review. Press-treatment values are provisional pending editorial acceptance of the Golden comparison.

Open: Seagullotine art shows NYC signage (canon conflict); printed v0.1 Page 8/9 art has the old ciphertext; panel-header tags are degraded by the treatment (decorative only); ink #171812 is lighter than Page One; ad placement pending editorial; art desk briefs owed; ERLE/EDH/GORT clue rewording (UP-009); physical proof and print approval.

## UP-012A refinements (still candidate only; no approval of any kind)
- Panel-header tags (ACROSS - DOWN, ONE SOLUTION - NO GUESSING, 16 WORDS - 1 SECRET, CAESAR - SHIFT 3, THE UNDERGROUND CROSSWORD) now sit on cream pills with dark solving ink instead of cream-on-colour text, so the press treatment can no longer erode them. The pill backgrounds stay in the treated background layer; the lettering is in the ink layer.
- Solving ink darkened from #171812 to #0b0b08 and its edge softening reduced slightly; contrast (WCAG ratio, paper vs ink) is 11.8-16.6:1 across categories (clue text 8.9 before, 13.5 now).
- Validator is now 38 checks: new F1 contrast >= 10:1, F2 header-tag OCR, F3 active Pizza Cipher decode, F4 wheel A-Z order and equal spacing, F5 wheel letters OCR. Tesseract cannot read a lone I, the detached Q tail or tiny 7.6 pt numbers reliably, so those use best-of-variants OCR plus glyph-shape checks and a documented similarity threshold; they are legibility smoke tests, not a substitute for human review.
- Page 9 was not changed (its art is approved components); its Seagullotine panel correction is commissioned in `issues/issue_001/art-desk/packets/AD-P09-01.md`.
