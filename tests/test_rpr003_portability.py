"""RPR-003: tracked styled-v1 HTML masters carry no machine-specific paths and render identically when relocated."""
import subprocess
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]


def test_portable_html_masters():
    r = subprocess.run([sys.executable, str(ROOT / "tools/check_html_portability.py")], capture_output=True, text=True)
    assert r.returncode == 0, r.stdout + r.stderr
