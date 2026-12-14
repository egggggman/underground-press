"""UP-017: versioned intake and art-only approval logic of tools/art_replacement_intake.py (runs in a temp dir; touches no repository art)."""
import hashlib, json, sys
from pathlib import Path
from PIL import Image

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "tools"))
import art_replacement_intake as A


def slot(sid="AD-P03-01"):
    return next(s for s in A.SLOTS if s["id"] == sid)


def put(tmp, sid, ver, size, name="art.png", note=True):
    d = tmp / sid / ver; d.mkdir(parents=True)
    Image.new("RGB", size, (200, 190, 160)).save(d / name)
    if note: (d / "note.md").write_text("source: test\n")
    return d / name


def approval(f, **over):
    j = dict(commission=f.parent.parent.name, version=f.parent.name, file=f.name, sha256=hashlib.sha256(f.read_bytes()).hexdigest(), art_approved=True, scope="art-only", approved_by="Editor", approved_on="2026-12-11")
    j.update(over); (f.parent / "approval.json").write_text(json.dumps(j))


def test_eight_slots_and_exact_specs():
    ids = [s["id"] for s in A.SLOTS]
    assert ids == ["AD-P01-01", "AD-P02-01", "AD-P03-01", "AD-P05-01", "AD-P06-01", "AD-P07-01", "AD-P09-01", "AD-P10-01"]
    assert slot("AD-P09-01")["slot_pt"] == (22, 676, 476, 248) and slot("AD-P10-01")["slot_pt"] == (19.5, 283.5, 289, 303)
    assert slot("AD-P02-01")["slot_pt"] == (14, 278, 468, 296)
    assert slot("AD-P01-01")["slot_pt"] == (238, 430, 324, 226) and slot("AD-P01-01")["target_px"] == (1350, 942)


def test_recovered_fog_source_checksum():
    s = slot("AD-P02-01"); r = s["recovered_source"]
    assert A.sha(A.ROOT / r["path"]) == r["sha256"]


def test_intake_and_approval(tmp_path, monkeypatch):
    monkeypatch.setattr(A, "RP", tmp_path); s = slot()
    assert A.check(s)["state"] == "AWAITING ART"
    f = put(tmp_path, s["id"], "v001", (1958, 1250), note=False)
    assert "fails intake" in A.check(s)["state"]                      # note.md missing
    (f.parent / "note.md").write_text("source")
    assert "passes intake (NOT approved)" in A.check(s)["state"]
    approval(f); r = A.check(s)
    assert "ART APPROVED (art only)" in r["state"] and "NOT approved" in r["approval"]
    f.write_bytes(f.read_bytes() + b"x")                              # file changed after approval -> stale
    Image.new("RGB", (1958, 1250), (1, 2, 3)).save(f)
    assert "APPROVAL INVALID" in A.check(s)["state"]
    approval(f, scope="art-and-print"); assert "APPROVAL INVALID" in A.check(s)["state"]
    approval(f, publication_approved=True); assert "APPROVAL INVALID" in A.check(s)["state"]


def test_latest_version_wins_and_old_untouched(tmp_path, monkeypatch):
    monkeypatch.setattr(A, "RP", tmp_path); s = slot()
    v1 = put(tmp_path, s["id"], "v001", (1958, 1250)); approval(v1)
    v2 = put(tmp_path, s["id"], "v002", (1000, 600))                  # new candidate, too small, not approved
    r = A.check(s)
    assert r["state"].startswith("v002") and "fails intake" in r["state"] and r["versions"] == 2
    assert (v1.parent / "approval.json").exists()



def test_unverified_approval_date_needs_a_recording_date(tmp_path, monkeypatch):
    # An HQ acceptance that states no approval date is recorded as approved_on "UNVERIFIED" plus recorded_on;
    # "UNVERIFIED" alone, or any other non-date, stays invalid.
    monkeypatch.setattr(A, "RP", tmp_path); s = slot()
    f = put(tmp_path, s["id"], "v001", (1958, 1250))
    approval(f, approved_on="UNVERIFIED", recorded_on="2026-12-13")
    assert "ART APPROVED (art only)" in A.check(s)["state"]
    approval(f, approved_on="UNVERIFIED"); assert "APPROVAL INVALID" in A.check(s)["state"]
    approval(f, approved_on="soon", recorded_on="2026-12-13"); assert "APPROVAL INVALID" in A.check(s)["state"]
