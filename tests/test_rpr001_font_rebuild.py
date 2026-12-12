"""RPR-001: golden-skin components rebuild from the reproducible `*-latin.woff` subsets and match the committed components
once embedded font blobs are ignored. Skips only if the git-ignored subsets have not been generated (fetch_fonts.py)."""
import re
import subprocess
import sys
from pathlib import Path

import pytest

ROOT = Path(__file__).resolve().parents[1]
GS = ROOT / "templates/puzzle-dojo/golden-skin"
BLOB = re.compile(r"base64,[A-Za-z0-9+/=]+")
NEEDED = ["Bangers-Regular", "BebasNeue-Regular", "PTSerif-Regular", "PTSerif-Italic", "PTSansNarrow-Regular", "PTSansNarrow-Bold"]


def test_no_ascii_woff_dependency():
    for f in (GS / "fontcss.py", ROOT / "templates/puzzle-dojo/typeset-v2/typeset_v2.py"):
        assert "-ascii.woff" not in f.read_text(encoding="utf-8"), f.name


@pytest.mark.skipif(not all((GS / "fonts" / f"{n}-latin.woff").exists() for n in NEEDED), reason="run templates/newspaper-pages/fetch_fonts.py")
def test_components_rebuild_identically_ignoring_font_blobs(tmp_path):
    r = subprocess.run([sys.executable, "build_components.py", "issue_001_furniture.json", str(tmp_path)], cwd=GS, capture_output=True, text=True)
    assert r.returncode == 0, r.stderr
    names = ["masthead-p8.svg", "masthead-p9.svg", "footer-p8.svg", "footer-p9.svg", "scorecard.svg"]
    for n in names:
        a = BLOB.sub("base64,X", (tmp_path / n).read_text(encoding="utf-8"))
        b = BLOB.sub("base64,X", (GS / "components" / n).read_text(encoding="utf-8"))
        assert a == b, n


def test_missing_font_gives_actionable_error(monkeypatch, tmp_path):
    sys.path.insert(0, str(GS))
    import fontcss
    monkeypatch.setattr(fontcss, "HERE", tmp_path)
    with pytest.raises(SystemExit) as e:
        fontcss.font_file("Bangers-Regular-latin.woff")
    assert "fetch_fonts.py" in str(e.value)
