"""Issue 001 Completion Sprint (2026-12-13): the art-integration candidates change only their Art Desk slot, Front Page
v004 changes only the banner text, bindings hold their intake checksums, no approval record was invented, and protected
assets are untouched. Source level only (fonts left out of the comparison); pixel checks run in the sprint tool once
pages are rendered."""
import json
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
