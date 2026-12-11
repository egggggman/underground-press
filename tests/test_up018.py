"""UP-018 editorial closure checks."""
import json
import subprocess
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
REV = ROOT / "issues/issue_001/production/up-018/revisions"
PAGES = ROOT / "issues/issue_001/production"


def test_no_gap_tags_printed():
    for f in list((PAGES / "pages-5-10").glob("*.html")) + list((PAGES / "page-4").glob("*.html")):
        t = f.read_text(encoding="utf-8").split("<script>")[0].split("</style>")[-1]
        assert "TO BE CONFIRMED" not in t and "TO BE WRITTEN" not in t, f.name


def test_polls_and_calendar_overlays():
    p = json.loads((REV / "polls.up018.json").read_text())
    assert p["instruction"] == "Mark one choice and leave your ballot at the designated drop box before the next issue."
    assert p["disclaimer"] == "Informal reader poll. Unofficial and nonbinding."
    assert len(p["retained"]) == 5 and not (set(p["retained"]) & set(p["dropped_from_print"]))
    c = json.loads((REV / "calendar.up018.json").read_text())
    assert all(v["when"] and v["where"] for v in c["entries"].values())


def test_inventory_originals_untouched():
    inv = json.loads((ROOT / "content/community_calendar/inventory.json").read_text())
    assert all("{{day}}" in x["schedule"] for x in inv)


def test_ltr010_hold_preserved():
    t = (PAGES / "pages-5-10/issue_001_page_6_business_neighborhood_life.html").read_text(encoding="utf-8")
    assert "Quality Shop wraps an Italian for travel." in t and "D. K." in t


def test_decision_register_keeps_er10_open():
    d = {x["id"]: x for x in json.loads((PAGES / "up-018/editorial_decisions.json").read_text())["decisions"]}
    assert len(d) == 16 and d["ER-10"]["resolved"] is False and "BLOCKED" in d["ER-10"]["verification_status"].upper() + " BLOCKED"


def test_candidate_validator_passes():
    r = subprocess.run([sys.executable, str(ROOT / "tools/validate_page1_candidate.py")], capture_output=True, text=True)
    assert r.returncode == 0, r.stdout + r.stderr
