"""UP-016C: accepted Figma decorative changes for Pages 8-9 (D2/D3 from UP-016B).

Derives the four masthead/footer component SVGs from the committed golden-skin components,
changing only:
  * the lower (thin, 0.8 pt) masthead rule stroke  #171812 -> #8C2118
  * the 748x30 footer strip fill                   #171812 -> #143F2C
The 2.4 pt upper rule and the red 30x30 footer corner squares are untouched.
golden-skin/components stay as the historical originals; this writes to
templates/puzzle-dojo/styled-v1/components/, which build_html.comp() prefers.
Each edit is asserted to hit exactly one occurrence, so builder drift fails loudly.
"""
import json, sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[3]
GOLD = ROOT / "templates/puzzle-dojo/golden-skin/components"
OUT = ROOT / "templates/puzzle-dojo/styled-v1/components"
THIN_OLD = '<path d="M0 49.5H748" stroke="#171812" stroke-width="0.8"/>'
THIN_NEW = '<path d="M0 49.5H748" stroke="#8C2118" stroke-width="0.8"/>'
STRIP_OLD = '<rect width="748" height="30" fill="#171812"/>'
STRIP_NEW = '<rect width="748" height="30" fill="#143F2C"/>'
EDITS = {"masthead-p8.svg": (THIN_OLD, THIN_NEW), "masthead-p9.svg": (THIN_OLD, THIN_NEW),
         "footer-p8.svg": (STRIP_OLD, STRIP_NEW), "footer-p9.svg": (STRIP_OLD, STRIP_NEW)}


def main():
    OUT.mkdir(parents=True, exist_ok=True)
    for name, (old, new) in EDITS.items():
        text = (GOLD / name).read_text(encoding="utf-8")
        assert text.count(old) == 1, f"{name}: expected exactly one {old!r}"
        (OUT / name).write_text(text.replace(old, new), encoding="utf-8")
        print(OUT / name)


if __name__ == "__main__":
    main()
