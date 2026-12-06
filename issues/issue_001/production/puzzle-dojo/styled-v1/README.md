# Puzzle Dojo styled-v1 (UP-011) - CANDIDATE ONLY

Styled Pages 8-9 built on the validated original-v1 puzzles. Page One (Golden Image) untouched.
**Not visually approved, not print approved, not approved for publication.** Human playtesting still pending.

Pipeline: `templates/puzzle-dojo/styled-v1/{build_html,render_layers,compose_press}.py`. Background layer gets the full press treatment (profile "stronger"); solving ink gets only a light treatment; final = BG x INK. Approved ad art is protected pixel-faithful. Paper tone is estimated from side margins only.

Validation: `python3 tools/validate_puzzle_styled.py` -> 33/33 (DOM facts, legibility gates, overflow, decor-vs-ink, OCR of the printed raster for Sudoku/word search/crossword numbers/clues/ciphertext, ink IoU 0.89, plus the 39 original solution checks). OCR notes: tesseract cannot read a lone "I" or the detached Q tail, so those use glyph-shape checks (D2, D5b). Automated checks do not replace human review.

Files: HTML masters and previews tracked; `_generated/` (PNG, PDFs, 10-page proof) git-ignored and delivered separately. `functional_vs_styled_page8.jpg`, `golden_image_comparison_*.png` for editorial review. Press-treatment values are provisional pending editorial acceptance of the Golden comparison.

Open: Seagullotine art shows NYC signage (canon conflict); printed v0.1 Page 8/9 art has the old ciphertext; panel-header tags are degraded by the treatment (decorative only); ink #171812 is lighter than Page One; ad placement pending editorial; art desk briefs owed; ERLE/EDH/GORT clue rewording (UP-009); physical proof and print approval.
