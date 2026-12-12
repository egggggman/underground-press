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


def test_ltr010_superseded_by_up019():
    t = (PAGES / "pages-5-10/issue_001_page_6_business_neighborhood_life.html").read_text(encoding="utf-8")
    # UP-019 replaced the held quotation with fictional Harbor Wrap & Roll copy; the hold is preserved in the historical v001/UP-018 evidence
    assert "Quality Shop wraps an Italian for travel." not in t and "Harbor Wrap &amp; Roll wraps an Italian for travel." in t.replace("&amp;amp;", "&amp;") and "D. K." in t


def test_up018_register_preserved_and_er10_closed_in_up019():
    d = {x["id"]: x for x in json.loads((PAGES / "up-018/editorial_decisions.json").read_text())["decisions"]}
    assert len(d) == 16 and d["ER-10"]["resolved"] is False       # the UP-018 record is historical and never rewritten
    u = json.loads((PAGES / "up-019/editorial_decisions.json").read_text())
    assert u["er_updates"][0]["id"] == "ER-10" and u["er_updates"][0]["resolved"] is True and len(u["decisions"]) == 7


def test_candidate_validator_passes():
    r = subprocess.run([sys.executable, str(ROOT / "tools/validate_page1_candidate.py")], capture_output=True, text=True)
    assert r.returncode == 0, r.stdout + r.stderr
