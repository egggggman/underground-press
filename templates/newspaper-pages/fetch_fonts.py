#!/usr/bin/env python3
"""Regenerate the embedded font subsets used by the newspaper page builders.

The woff subsets are build output and are git-ignored (see docs/DECISIONS.md D-006). This script downloads the
SIL OFL source fonts from github.com/google/fonts (sparse git clone; raw.githubusercontent.com is not on every allowlist), keeps Latin + common punctuation (curly quotes, dashes, bullets,
arrows, check marks) and writes <Family>-<Style>-latin.woff into templates/puzzle-dojo/golden-skin/fonts/.
Licences are already stored beside them (OFL-*.txt).

    python fetch_fonts.py [path-to-existing-google-fonts-checkout]
"""
import io
import os
import subprocess
import sys
import tempfile
from pathlib import Path

from fontTools import subset
from fontTools.ttLib import TTFont

OUT = Path(__file__).resolve().parents[1] / "puzzle-dojo/golden-skin/fonts"
SRC = {
    "Bangers-Regular": "bangers/Bangers-Regular.ttf",
    "BebasNeue-Regular": "bebasneue/BebasNeue-Regular.ttf",
    "PTSerif-Regular": "ptserif/PT_Serif-Web-Regular.ttf",
    "PTSerif-Bold": "ptserif/PT_Serif-Web-Bold.ttf",
    "PTSerif-Italic": "ptserif/PT_Serif-Web-Italic.ttf",
    "PTSansNarrow-Regular": "ptsansnarrow/PT_Sans-Narrow-Web-Regular.ttf",
    "PTSansNarrow-Bold": "ptsansnarrow/PT_Sans-Narrow-Web-Bold.ttf",
}
UNICODES = list(range(0x20, 0x7F)) + list(range(0xA0, 0x100)) + [
    0x2013, 0x2014, 0x2018, 0x2019, 0x201C, 0x201D, 0x2022, 0x2026, 0x2713, 0x2714, 0x2192, 0x25B8, 0x2610, 0x2611]


def fonts_repo(arg):
    if arg:
        return Path(arg)
    dest = Path(os.environ.get("GOOGLE_FONTS_DIR", Path(tempfile.gettempdir()) / "google-fonts-sparse"))
    if not (dest / ".git").exists():
        env = dict(os.environ, GIT_LFS_SKIP_SMUDGE="1")
        subprocess.run(["git", "clone", "--depth", "1", "--filter=blob:none", "--sparse", "https://github.com/google/fonts", str(dest)], check=True, env=env)
        subprocess.run(["git", "-C", str(dest), "sparse-checkout", "set", "ofl/bangers", "ofl/bebasneue", "ofl/ptserif", "ofl/ptsansnarrow"], check=True, env=env)
    return dest


def main() -> int:
    repo = fonts_repo(sys.argv[1] if len(sys.argv) > 1 else None)
    OUT.mkdir(parents=True, exist_ok=True)
    for name, path in SRC.items():
        dest = OUT / f"{name}-latin.woff"
        if dest.exists():
            continue
        data = (repo / "ofl" / path).read_bytes()
        opts = subset.Options()
        opts.flavor = "woff"
        opts.layout_features = ["kern", "liga"]
        font = TTFont(io.BytesIO(data))
        sub = subset.Subsetter(opts)
        sub.populate(unicodes=UNICODES)
        sub.subset(font)
        font.flavor = "woff"
        font.save(dest)
        print("wrote", dest.name, dest.stat().st_size, "bytes")
    return 0


if __name__ == "__main__":
    sys.exit(main())
