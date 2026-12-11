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

def test_ad_p01_01_approval_bound_to_file_and_v003_valid():
    import hashlib, json
    d = ROOT / "issues/issue_001/art-desk/replacements/AD-P01-01/v001"
    a = json.loads((d / "approval.json").read_text())
    assert a["scope"] == "art-only" and a["art_approved"] is True and a["sha256"] == hashlib.sha256((d / "art.png").read_bytes()).hexdigest()
    assert not any(a.get(k) for k in ("print_approved", "publication_approved", "press_treatment_approved"))
    assert run("validate_page1_candidate.py", "--v003")[0] == 0
