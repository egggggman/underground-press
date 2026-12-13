# Portland Front Page candidate v004 (UP-020A banner correction)

Derived from v003 by `templates/newspaper-pages/press_page1_v004.py` (the v002 and v003 builders are unchanged). The only
change is the text of the yellow pencil banner (`.note` strip at 14, 1104 pt, 764 x 52 pt):

| | Banner text |
|---|---|
| v002, v003 | MEET BENEATH THE GREEN LAMP AT SEVEN. (classified CLS-016: the stated source of the Pizza Cipher answer and of 25-Across LAMP) |
| v004 | THREE MARKS ARE NOT THREE PEOPLE. (the incident-ledger pencil note in `neighborhood-watch/COPY.md`; v001 carried the same line) |

The build asserts the old banner text before replacing it, and keeps the AD-P01-01 v001 art binding of v003 (its
approval checksum is asserted at build time). The Pizza Cipher, its answer key and the classified inventory entry
CLS-016 are not changed. No other page prints the CLS-016 contact line, so after this change the line appears nowhere
in the issue.

Evidence (`tools/sprint_2026_12_13_checks.py`):
- `v004_html`: the v004 HTML differs from a fresh v003 build in exactly two places, the `<title>` (v003 -> v004) and the
  banner text; the fresh v003 build is byte-identical to the committed v003 HTML.
- `v004_pixels`: v004 against a v003 rendered in the same session; every changed pixel must sit inside the banner strip.
  The difference between that fresh v003 render and the committed v003 PNG is reported on its own line as environment
  and press-grain variation, so it is never counted as part of the banner change.
- `protected`: Golden Image sha256 `d424a288…f39d9` unchanged; v001, v002, v003, the ad library, puzzle data and answer
  keys, and the classifieds inventory have no changes since `091bbcb`.

Not approved: visual, press treatment, print, publication. v001, v002, v003 and the Golden Image are preserved.

## 2026-12-13 update

- `issue_001_page_1_portland_candidate_v004.html` is built with the committed font subsets (SHA-256
  `3cdc5ad8dcdb577d0b9ca387c6a566e35836aff3916f4ed347efbebc170da19f`). A fresh v003 build in the same environment is
  byte-identical to the committed v003, and v004 differs from it only in the page title (v003 -> v004) and the banner text.
- The PNG, PDF and pixel difference evidence are not made yet: Chromium cannot be downloaded in this environment (see
  `../../sprint-2026-12-13/RENDER_ENVIRONMENT.md`).
