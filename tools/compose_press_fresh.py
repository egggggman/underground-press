"""Fresh press composition of the styled Puzzle Dojo pages without touching the historical previews
(HQ Windows Proof Defect 003, 2026-12-15).

templates/puzzle-dojo/styled-v1/compose_press.py writes its preview JPEG next to the page masters
(`styled-v1/issue_001_page_{8,9}_puzzle_dojo_styled.preview.jpg`). Those two files are committed historical previews
inside the protected paths, so a fresh render (runner step 07) rewrote them and the protected-file check failed. This
wrapper runs the same compose_press.build, unchanged, but sends every preview it writes to the run's git-ignored
`_generated/` folder; the masters it reads and every other output are exactly as before. It also records the committed
previews' SHA-256 before the build and stops with exit status 2 if any of them changed afterwards. compose_press.py
itself (a protected file) is not modified, and the previews stay protected.

    python tools/compose_press_fresh.py [--profile stronger] [--pages 8,9]
"""
import argparse
import hashlib
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "templates/puzzle-dojo/styled-v1"))


def sha(p: Path) -> str:
    return hashlib.sha256(p.read_bytes()).hexdigest()


def _redirecting(out: Path, gen: Path) -> Path:
    """A path for compose_press.OUT that resolves '<name>.preview.jpg' inside gen and everything else inside out."""
    base = type(out)

    class PreviewsToGenerated(base):
        def __truediv__(self, name):
            if str(name).endswith(".preview.jpg"):
                return gen / name
            return base(self) / name

    return PreviewsToGenerated(out)


def historical_previews(out: Path) -> dict:
    return {p: sha(p) for p in sorted(out.glob("*.preview.jpg"))}


def changed(before: dict) -> list:
    return [str(p) for p, h in before.items() if not p.exists() or sha(p) != h]


def build_fresh(pages, profile="stronger", C=None):
    if C is None:
        import compose_press as C
    out, gen = C.OUT, C.GEN
    before = historical_previews(out)
    C.OUT = _redirecting(out, gen)
    try:
        for pg in pages:
            C.build(pg, profile)
            print("page", pg, profile, "done (preview ->", (gen / f"{C.NAMES[pg]}.preview.jpg").name, "in _generated)")
    finally:
        C.OUT = out
    return changed(before)


def main(argv=None) -> int:
    ap = argparse.ArgumentParser()
    ap.add_argument("--profile", default="stronger")
    ap.add_argument("--pages", default="8,9")
    a = ap.parse_args(argv)
    bad = build_fresh([int(x) for x in a.pages.split(",")], a.profile)
    if bad:
        print("HISTORICAL PREVIEW CHANGED - protected files were rewritten:\n  " + "\n  ".join(bad), file=sys.stderr)
        return 2
    print("historical previews unchanged")
    return 0


if __name__ == "__main__":
    sys.exit(main())
