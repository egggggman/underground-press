#!/usr/bin/env python3
"""Restore the exact font subsets that the committed Issue 001 pages embed, so a fresh build reproduces them.

Why: `templates/newspaper-pages/fetch_fonts.py` subsets today's upstream Google Fonts files, and those subsets differ
from the ones embedded in every committed production page (checked 2026-12-13: all 13 committed production HTML files
agree with each other, 91 of 91 font entries). Rebuilding with today's subsets changes type rendering, so pixel
comparisons against committed pages fail for a reason that has nothing to do with the change under review.

This tool decodes the @font-face data URLs from one committed page (Front Page v003 by default), checks each subset
against the SHA-256 recorded in the sprint's render_environment.json, and writes them to
templates/puzzle-dojo/golden-skin/fonts/ (git-ignored build input, docs/DECISIONS.md D-006). Nothing is downloaded.

    python3 tools/restore_committed_font_subsets.py            # restore and verify
    python3 tools/restore_committed_font_subsets.py --check    # only verify what is in the fonts folder now
    python3 tools/restore_committed_font_subsets.py --source <committed page html>

Exit 0 only when all seven subsets are present with the recorded SHA-256.
"""
import base64
import hashlib
import json
import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
FONTS = ROOT / "templates/puzzle-dojo/golden-skin/fonts"
SOURCE = ROOT / "issues/issue_001/production/page-1-portland/v003/issue_001_page_1_portland_candidate_v003.html"
RECORD = ROOT / "issues/issue_001/production/sprint-2026-12-13/render_environment.json"
# (family, weight, style) -> file name, the same table as templates/newspaper-pages/press_pages.py FACES
FACES = {("Bangers", "normal", "normal"): "Bangers-Regular-latin.woff",
         ("Bebas Neue", "normal", "normal"): "BebasNeue-Regular-latin.woff",
         ("PT Serif", "normal", "normal"): "PTSerif-Regular-latin.woff",
         ("PT Serif", "bold", "normal"): "PTSerif-Bold-latin.woff",
         ("PT Serif", "normal", "italic"): "PTSerif-Italic-latin.woff",
         ("PT Sans Narrow", "normal", "normal"): "PTSansNarrow-Regular-latin.woff",
         ("PT Sans Narrow", "bold", "normal"): "PTSansNarrow-Bold-latin.woff"}
FACE_RE = re.compile(r"@font-face\{font-family:'([^']+)';font-weight:(\w+);font-style:(\w+);"
                     r"src:url\(data:font/woff;base64,([A-Za-z0-9+/=]+)\)")


def expected():
    return json.loads(RECORD.read_text(encoding="utf-8"))["fonts"]["sha256"]


def decode(html: Path):
    out = {}
    for fam, w, s, b64 in FACE_RE.findall(html.read_text(encoding="utf-8")):
        name = FACES.get((fam, w, s))
        if name is None:
            continue
        data = base64.b64decode(b64)
        if name in out and out[name] != data:
            raise SystemExit(f"{html.name}: two different embeddings of {name}")
        out[name] = data
    return out


def check(want):
    bad = []
    for name, sha in want.items():
        p = FONTS / name
        got = hashlib.sha256(p.read_bytes()).hexdigest() if p.exists() else None
        print(f"{'OK  ' if got == sha else 'FAIL'} {name} {got or 'missing'}")
        if got != sha:
            bad.append(name)
    return bad


def main(argv):
    want = expected()
    if "--check" not in argv:
        src = Path(argv[argv.index("--source") + 1]) if "--source" in argv else SOURCE
        got = decode(src)
        missing = sorted(set(want) - set(got))
        if missing:
            raise SystemExit(f"{src.name} does not embed: {', '.join(missing)}")
        for name, data in got.items():
            if hashlib.sha256(data).hexdigest() != want[name]:
                raise SystemExit(f"{name} in {src.name} does not match the recorded SHA-256; nothing written")
        FONTS.mkdir(parents=True, exist_ok=True)
        for name, data in got.items():
            (FONTS / name).write_bytes(data)
    bad = check(want)
    return 1 if bad else 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
