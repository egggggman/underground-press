"""Issue 001 Completion Sprint (2026-12-13): the art-integration candidates change only their Art Desk slot, Front Page
v004 changes only the banner text, bindings hold their intake checksums, no approval record was invented, and protected
assets are untouched. Source level only (fonts left out of the comparison); pixel checks run in the sprint tool once
pages are rendered."""
import json

import pytest
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "tools"))
import sprint_2026_12_13_checks as S


def test_bindings_hold_intake_checksums_and_no_invented_approvals():
    ok, rows = S.check_bindings()
    assert ok, rows
    for r in rows:
        if r["acceptance"] != "ACCEPTED_ON_FILE":
            assert not r["approval_json_present"], r


def test_art_candidates_change_only_the_slot():
    ok, rows = S.check_art_html()
    assert ok, rows
    assert {r["page"] for r in rows} == {"3", "5", "6", "7"}


def test_front_page_v004_changes_only_the_banner():
    ok, d = S.check_v004_html()
    assert ok, d
    assert d["fresh_v003_identical_to_committed"]


def test_protected_assets_untouched():
    ok, d = S.check_protected()
    assert ok, d
    assert d["golden_image_sha256"] == S.GOLD_SHA


def test_pending_candidates_refuse_without_flag(tmp_path, monkeypatch):
    sys.path.insert(0, str(ROOT / "templates/newspaper-pages"))
    import press_pages as P
    monkeypatch.setattr(P, "font_css", lambda: "")
    import press_pages_art_up020 as A
    monkeypatch.setattr(A, "OUT", tmp_path)
    b = json.loads((S.SPRINT / "ART_BINDINGS.json").read_text())
    if any(x["acceptance"]["status"] != "ACCEPTED_ON_FILE" for x in b["bindings"] if str(x["page"]) == "5"):
        try:
            A.main(["--html-only", "5"])
        except SystemExit as e:
            assert "not on file" in str(e)
        else:
            raise AssertionError("built a pending-acceptance candidate without --pending-acceptance")
        assert A.main(["--html-only", "--pending-acceptance", "5"]) == 0
        assert list(tmp_path.glob("*_PENDING_ACCEPTANCE.html"))


def test_approval_drafts_are_unsigned():
    for f in (S.SPRINT / "approval-drafts").glob("*.DRAFT.json"):
        d = json.loads(f.read_text())
        assert d["art_approved"] != True and "<FROM DIRECTIVE" in d["approved_by"], f.name


def test_accepted_bindings_have_checksum_bound_art_only_approvals():
    import hashlib
    b = json.loads((S.SPRINT / "ART_BINDINGS.json").read_text())
    for x in b["bindings"]:
        if x["acceptance"]["status"] != "ACCEPTED_ON_FILE":
            continue
        art = ROOT / x["file"]
        a = json.loads((art.parent / "approval.json").read_text())
        assert a["scope"] == "art-only" and a["art_approved"] is True, x["commission"]
        assert a["sha256"] == x["sha256"] == hashlib.sha256(art.read_bytes()).hexdigest(), x["commission"]
        d = ROOT / a["directive_record"]
        assert hashlib.sha256(d.read_bytes()).hexdigest() == a["directive_record_sha256"], x["commission"]
        assert x["sha256"] in d.read_text(), x["commission"]  # the checksum HQ quoted
        assert not any(a.get(k) for k in ("print_approved", "publication_approved", "press_treatment_approved"))


def test_decision_13_contract_names_both_assets():
    """HQ Decision 13 (2026-12-14): the contract labels the Golden Image and the Page One execution benchmark separately."""
    import json
    c = json.loads((ROOT / "design-system/issue-production-v1/page_contract.json").read_text())
    assert "benchmark_sha256" not in c
    assert c["golden_image_sha256"] == "d424a2885e763f6bd42e84603004b039931b9576df667eeb720bd996b95f39d9"
    assert c["page_one_execution_benchmark_sha256"] == "07d4e8332880a23b947d49ea4ea813ae558f4ada220529d63e5d37cd5bc43691"
    assert c["golden_image_sha256"] == S.GOLD_SHA
    gi = ROOT / "design-system/references/the-underground-press-golden-image.png"
    import hashlib
    assert hashlib.sha256(gi.read_bytes()).hexdigest() == c["golden_image_sha256"]


def test_hq_2026_12_14_candidate_rebuilds_and_carries_decisions_14_to_23():
    S.check_art_html()   # same module state as the sprint tool (fonts left out)
    ok, rows = S.check_candidate_hq20261214()
    assert ok, rows


def test_decision_23_keeps_answer_and_geometry():
    xw = json.loads((ROOT / "issues/issue_001/assets/puzzle-dojo/original-v1/data/crossword.json").read_text(encoding="utf-8"))
    lamp = [e for e in xw["entries"] if e["answer"] == "LAMP"]
    bear = [e for e in xw["entries"] if e["answer"] == "BEAR"]
    assert len(lamp) == 1 and lamp[0]["clue"] == "Green ___ community room, listed in the City Beat calendar"
    assert (lamp[0]["number"], lamp[0]["dir"], lamp[0]["row"], lamp[0]["col"]) == (25, "A", 13, 8)
    assert len(bear) == 1 and (bear[0]["number"], bear[0]["dir"]) == (7, "A")   # Decision 22: kept
    vocab = (ROOT / "tools/data/crossword_vocab.psv").read_text(encoding="utf-8")
    assert "LAMP|Green ___ community room, listed in the City Beat calendar|lore" in vocab
    assert "Green one marks" not in vocab


def test_art_candidate_2026_12_14_pages_9_and_10():
    S.check_art_html()   # same module state as the sprint tool (fonts left out)
    ok, rows = S.check_candidate_art20261214()
    assert ok, rows


def test_art_candidate_refuses_unbound_art(tmp_path, monkeypatch):
    import build_candidate_art20261214 as A
    b = json.loads(json.dumps(A.BIND))
    b["bindings"][0]["sha256"] = "0" * 64
    monkeypatch.setattr(A, "BIND", b)
    with pytest.raises(SystemExit):
        A.build("9")


def test_acceptance_004_005_records_are_single_and_undated():
    for c, h in (("AD-P09-01", "dfc9ad16972dd09e1b6addbcc526e5838985463e705ffffec4d72985e1c78e71"),
                 ("AD-P10-01", "07321b51fc4cdf7bab2a55b5e4294ceb041ad93919acc575cff72c00499ab244")):
        d = ROOT / "issues/issue_001/art-desk/replacements" / c
        recs = list(d.rglob("approval.json"))
        assert len(recs) == 1, recs
        a = json.loads(recs[0].read_text())
        assert a["sha256"] == h and a["approved_on"] == "UNVERIFIED" and a["scope"] == "art-only"
        assert not any(a.get(k) for k in ("print_approved", "publication_approved", "press_treatment_approved"))


# Front Page v006 correction (HQ Front Page v006 Correction Authorization, 2026-12-15)
import subprocess

V6_FIT = ROOT / "issues/issue_001/production/page-1-portland/v006/issue_001_page_1_portland_candidate_v006.fit.json"


def test_front_page_v006_is_v005_plus_the_scoped_rule_only():
    ok, rows = S.check_candidate_hq20261214()
    assert ok, rows
    assert rows["page_1_v005_rebuilds_identically"] and rows["page_1_v006_rebuilds_identically"]
    assert rows["page_1_v006_is_v005_plus_scoped_rule_only"]
    r = subprocess.run([sys.executable, str(ROOT / "tools/validate_page1_candidate.py"), "--v006"], capture_output=True, text=True)
    assert r.returncode == 0, r.stdout + r.stderr
    sys.path.insert(0, str(ROOT / "templates/newspaper-pages"))
    import press_page1_v006 as P6
    assert P6.RULE == ".box[data-name='AROUND THE BLOCK'] .bd .it:last-child{margin-bottom:0}"


def _fit(path, atb_size=8.2, atb_over=False, extra=None):
    zones = [{"t": f"Z{i}", "size": 11, "fill": 1, "over": False} for i in range(12)]
    zones.insert(9, {"t": "AROUND THE BLOCK", "size": atb_size, "fill": 1.02 if atb_over else 1, "over": atb_over})
    if extra:
        zones[0] = extra
    path.write_text(json.dumps({"fit": zones}))
    return path


def test_v006_fit_check_applies_the_windows_acceptance_criteria(tmp_path, monkeypatch):
    import check_page1_v006_fit as F
    monkeypatch.setattr(F, "FIT", _fit(tmp_path / "v006.json"))
    old = _fit(tmp_path / "v005.json", atb_size=8, atb_over=True)
    assert F.main([]) == 0
    assert F.main(["--v005-fit", str(old)]) == 0
    monkeypatch.setattr(F, "FIT", _fit(tmp_path / "over.json", atb_size=8, atb_over=True))
    assert F.main([]) == 1
    monkeypatch.setattr(F, "FIT", _fit(tmp_path / "moved.json", extra={"t": "Z0", "size": 10.5, "fill": 1, "over": False}))
    assert F.main(["--v005-fit", str(old)]) == 1
    if not V6_FIT.exists():
        monkeypatch.setattr(F, "FIT", V6_FIT)
        assert F.main([]) == 1   # not rendered yet: the focused check refuses to pass
