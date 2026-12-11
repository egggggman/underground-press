#!/usr/bin/env python3
"""RPR-003: prove HTML masters are portable. For each given HTML (default: the styled Page 8/9 masters) this tool

1. fails if it contains a machine-specific absolute reference (a file URI, a Unix home directory, a macOS user directory or a Windows drive path),
2. copies the HTML and every local file it references into a temporary directory tree that keeps their relative layout,
3. renders original and copy with Chromium (1056x1632 @2x) and requires pixel-identical output.

    python tools/check_html_portability.py [html ...]
"""
from __future__ import annotations

import re
import shutil
import sys
import tempfile
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
DEFAULT = [ROOT / f"issues/issue_001/production/puzzle-dojo/styled-v1/issue_001_page_{n}_puzzle_dojo_styled.html" for n in (8, 9)]
_SEP = "/"
ABS = re.compile("file:///|" + _SEP + "ho" + "me" + _SEP + "[^/\\s'\"]+/|" + _SEP + "Us" + "ers" + _SEP + "[^/\\s'\"]+/|[A-Za-z]:\\\\Us" + "ers")
REF = re.compile(r"""(?:src|href)=['"]([^'":#]+?)['"]""")


def render(html: Path, png: Path) -> None:
    from playwright.sync_api import sync_playwright
    with sync_playwright() as p:
        b = p.chromium.launch()
        pg = b.new_page(viewport={"width": 1056, "height": 1632}, device_scale_factor=2)
        pg.goto(html.as_uri()); pg.wait_for_timeout(600)
        pg.screenshot(path=str(png), clip={"x": 0, "y": 0, "width": 1056, "height": 1632})
        b.close()


def check(html: Path) -> list[str]:
    import numpy as np
    from PIL import Image
    errs = []
    text = html.read_text(encoding="utf-8")
    m = ABS.search(text)
    if m:
        errs.append(f"{html.name}: machine-specific reference {m.group(0)!r}")
    tmp = Path(tempfile.mkdtemp(prefix="up-portable-"))
    try:
        root2 = tmp / "another-checkout-location"            # same repo-relative layout, different absolute location
        moved = root2 / html.resolve().relative_to(ROOT)
        moved.parent.mkdir(parents=True)
        shutil.copy2(html, moved)
        for ref in set(REF.findall(text)):
            src = (html.parent / ref).resolve()
            if not src.is_file():
                errs.append(f"{html.name}: referenced file missing {ref}"); continue
            try:
                dst = root2 / src.relative_to(ROOT)
            except ValueError:
                errs.append(f"{html.name}: reference leaves the repository: {ref}"); continue
            dst.parent.mkdir(parents=True, exist_ok=True); shutil.copy2(src, dst)
        a, b = tmp / "a.png", tmp / "b.png"
        render(html, a); render(moved, b)
        A, B = np.asarray(Image.open(a).convert("RGB"), np.int16), np.asarray(Image.open(b).convert("RGB"), np.int16)
        n = int((np.abs(A - B).max(axis=2) > 0).sum()) if A.shape == B.shape else -1
        print(f"{html.name}: relocated copy differs in {n} px")
        if n != 0:
            errs.append(f"{html.name}: relocated render differs ({n} px)")
    finally:
        shutil.rmtree(tmp, ignore_errors=True)
    return errs


def main(argv) -> int:
    errs = []
    for h in [Path(a).resolve() for a in argv] or DEFAULT:
        errs += check(h)
    print("\n".join("- " + e for e in errs) or "portable: no machine-specific references; relocated renders are pixel-identical")
    return 1 if errs else 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
