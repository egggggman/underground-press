"""Tests for tools/lf_run.py (LF-only text writes, for Windows renders) and tools/render_preflight.py."""
import _pyio
import os
import subprocess
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "tools"))
import lf_run  # noqa: E402


def test_newline_choice():
    assert lf_run.lf_newline("w", None) == "\n"
    assert lf_run.lf_newline("a", None) == "\n"
    assert lf_run.lf_newline("x", None) == "\n"
    assert lf_run.lf_newline("w", "") == ""          # an explicit choice is kept (csv writers)
    assert lf_run.lf_newline("wb", None) is None     # binary untouched
    assert lf_run.lf_newline("r", None) is None      # reads untouched


def test_windows_translation_is_prevented(tmp_path, monkeypatch):
    # The pure-Python io reads os.linesep, so it can stand in for Windows text mode.
    monkeypatch.setattr(os, "linesep", "\r\n")
    plain, fixed = tmp_path / "plain.html", tmp_path / "fixed.html"
    with _pyio.open(plain, "w", encoding="utf-8") as f:
        f.write("<p>\n</p>\n")
    with _pyio.open(fixed, "w", encoding="utf-8", newline=lf_run.lf_newline("w", None)) as f:
        f.write("<p>\n</p>\n")
    assert plain.read_bytes() == b"<p>\r\n</p>\r\n"
    assert fixed.read_bytes() == b"<p>\n</p>\n"


def test_runs_script_with_args_and_exit_code(tmp_path):
    script = tmp_path / "s.py"
    out = tmp_path / "o.txt"
    script.write_text(
        "import sys, io, builtins\nfrom pathlib import Path\n"
        "assert builtins.open.__name__ == 'lf_open' and io.open.__name__ == 'lf_open'\n"
        "Path(sys.argv[1]).write_text('a\\nb\\n', encoding='utf-8')\n"
        "sys.exit(int(sys.argv[2]))\n", encoding="utf-8")
    r = subprocess.run([sys.executable, str(ROOT / "tools/lf_run.py"), str(script), str(out), "3"])
    assert r.returncode == 3
    assert out.read_bytes() == b"a\nb\n"


def test_preflight_reports_without_changing_anything():
    before = subprocess.run(["git", "-C", str(ROOT), "status", "--porcelain"], capture_output=True, text=True).stdout
    r = subprocess.run([sys.executable, str(ROOT / "tools/render_preflight.py")], capture_output=True, text=True)
    assert "sprint HTML matches recorded SHA-256" in r.stdout and r.returncode in (0, 1)
    after = subprocess.run(["git", "-C", str(ROOT), "status", "--porcelain"], capture_output=True, text=True).stdout
    assert before == after
