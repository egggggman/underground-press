#!/usr/bin/env python3
"""Run a repository script so that every text file it writes uses LF line endings.

On Windows, Python's text mode turns each "\\n" into "\\r\\n" unless a newline argument is given. The page builders
write their HTML, fit.json and evidence JSON in text mode without one, so on Windows they would change committed files
byte for byte (and the HTML checksums recorded in render_environment.json would stop matching) although nothing visible
changed. This wrapper makes text-mode writes default to newline="\\n" and then runs the script unchanged. On Linux and
macOS it changes nothing, because "\\n" is already the line ending there.

Usage (from the repository root):
    python tools/lf_run.py templates/newspaper-pages/press_page1_v004.py
    python tools/lf_run.py tools/build_sprint_proof.py evidence
"""
from __future__ import annotations

import builtins
import io
import runpy
import sys
from pathlib import Path

_ORIGINAL_OPEN = builtins.open


def lf_newline(mode: str, newline):
    """Return the newline argument to use: LF for text-mode writes that did not choose one, else unchanged."""
    if newline is None and "b" not in mode and any(c in mode for c in "wax"):
        return "\n"
    return newline


def lf_open(file, mode="r", buffering=-1, encoding=None, errors=None, newline=None, closefd=True, opener=None):
    return _ORIGINAL_OPEN(file, mode, buffering, encoding, errors, lf_newline(mode, newline), closefd, opener)


def install():
    builtins.open = lf_open
    io.open = lf_open


def main(argv):
    if not argv:
        print(__doc__)
        return 2
    script = Path(argv[0]).resolve()
    if not script.is_file():
        raise SystemExit(f"no such script: {argv[0]}")
    install()
    sys.argv = [str(script), *argv[1:]]
    sys.path.insert(0, str(script.parent))
    runpy.run_path(str(script), run_name="__main__")
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
