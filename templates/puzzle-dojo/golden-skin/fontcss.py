"""Shared embedded faces (SIL OFL) for page furniture, boxes and comic art.

Components load as SVG images and cannot reach external files, so faces ride along as data URIs.
The faces are the git-ignored `*-latin.woff` subsets (Latin plus common punctuation, a superset of the legacy ASCII subsets)
produced by `templates/newspaper-pages/fetch_fonts.py` (RPR-001: the legacy ASCII-only subset files were never reproducible)."""
import base64
from pathlib import Path

HERE = Path(__file__).resolve().parent


def font_file(name: str) -> Path:
    """Path of an embedded face; fails early with the exact acquisition command instead of a bare FileNotFoundError."""
    p = HERE / "fonts" / name
    if not p.is_file():
        raise SystemExit(f"missing font subset {p.name}: run `python templates/newspaper-pages/fetch_fonts.py` (SIL OFL sources from google/fonts) to create it")
    return p


FACES = {  # family -> (file, css extras)
    "Bangers": ("Bangers-Regular-latin.woff", ""),
    "Bebas Neue": ("BebasNeue-Regular-latin.woff", ""),
    "PT Serif": ("PTSerif-Regular-latin.woff", ""),
    "PT Serif Italic": ("PTSerif-Italic-latin.woff", ""),
    "PT Sans Narrow": ("PTSansNarrow-Regular-latin.woff", ""),
    "PT Sans Narrow Bold": ("PTSansNarrow-Bold-latin.woff", ""),
}
HEAD = "Bangers,Impact,'Arial Narrow Bold',sans-serif"   # page titles, box headers, comic lettering
STRIP = "'Bebas Neue','Arial Narrow',sans-serif"          # header strip, footer, small labels
SERIF = "'PT Serif',Georgia,serif"                        # body text
SERIF_I = "'PT Serif Italic','PT Serif',Georgia,serif"    # italic body (own face: SVG-as-image keeps it simple)
ALL = ("Bangers", "Bebas Neue", "PT Serif", "PT Serif Italic")  # default page-furniture set


def css(*families: str) -> str:
    return "".join(
        f"@font-face{{font-family:'{f}';src:url(data:font/woff;base64,{base64.b64encode(font_file(FACES[f][0]).read_bytes()).decode()}) format('woff');}}"
        for f in (families or ALL))


def style(*families: str) -> str:
    return f"<style>{css(*families)}</style>"
