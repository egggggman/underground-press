"""UP-019: reader-facing immersion, revised features, briefs and register."""
import subprocess, sys
from pathlib import Path
ROOT = Path(__file__).resolve().parents[1]

def run(tool, *a):
    r = subprocess.run([sys.executable, str(ROOT / "tools" / tool), *a], capture_output=True, text=True); return r.returncode, r.stdout + r.stderr

def test_up019_validator():
    assert run("validate_up019.py")[0] == 0

def test_front_page_v002_and_v001_validate():
    assert run("validate_page1_candidate.py")[0] == 0 and run("validate_page1_candidate.py", "--v001")[0] == 0

def test_v001_preserved():
    assert (ROOT / "issues/issue_001/production/page-1-portland/v001/issue_001_page_1_portland_candidate.html").is_file()
