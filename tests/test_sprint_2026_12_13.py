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


# ---- HQ Windows Proof Defect 002 correction (2026-12-15): historical UP-020 isolation and checksum guard -------------
UP020 = ["3", "5", "6", "7"]
DEC14_WORDING = {   # approved HQ 2026-12-14 wording (Decisions 17, 20, 21) that the 2026-12-13 candidates must NOT carry
    "3": ["Separate witness accounts give conflicting counts.", "Witnesses described similar dark clothing."],
    "6": ["&mdash; A reader</i>"],
    "7": ["staffed press drop", " Wednesday, after the evening bell.", " Sunday, two bells after noon.",
          " Monday, morning bell."],
}


def _real_fonts(monkeypatch):
    """Other tests blank press_pages.font_css (sprint tool convention); the checksum guard needs the real page bytes."""
    import importlib.util
    sys.path.insert(0, str(ROOT / "templates/newspaper-pages"))
    import press_pages as P
    spec = importlib.util.spec_from_file_location("_press_pages_fonts", ROOT / "templates/newspaper-pages/press_pages.py")
    fresh = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(fresh)
    monkeypatch.setattr(P, "font_css", fresh.font_css)
    import press_pages_art_up020 as A
    return A


def _sha(b):
    import hashlib
    return hashlib.sha256(b).hexdigest()


def test_up020_historical_pages_reproduce_committed_bytes_and_recorded_checksums(monkeypatch):
    A = _real_fonts(monkeypatch)
    for k in UP020:
        h = A.OUT / f"{A.NAMES[k]}_art_candidate_up020.html"
        first, second = A.build_historical(k)[0].encode(), A.build_historical(k)[0].encode()
        assert first == second, f"page {k}: repeated historical builds differ"
        assert first == h.read_bytes(), f"page {k}: historical build differs from the committed HTML"
        assert _sha(first) == A.recorded_sha256(h), f"page {k}: historical build differs from the recorded checksum"
        for w in DEC14_WORDING.get(k, []):
            assert w not in first.decode(), f"page {k}: 2026-12-14 wording leaked into the 2026-12-13 candidate: {w!r}"


def test_up020_historical_build_restores_the_current_layer(monkeypatch):
    A = _real_fonts(monkeypatch)
    import up018 as U
    import press_pages_5_10 as Q
    cal, edits, credits, cls = U.CAL, U.COPY_EDITS, U.CAPTION_CREDITS, {c: Q.CLS[c] for c in U.CLS_OVERRIDES}
    A.build_historical("7")
    assert (U.CAL, U.COPY_EDITS, U.CAPTION_CREDITS) == (cal, edits, credits)
    assert {c: Q.CLS[c] for c in U.CLS_OVERRIDES} == cls
    current = A.build("7")[0]   # build() reads the current layer: the 2026-12-14 candidates are made from it
    assert all(w in current for w in DEC14_WORDING["7"])


def test_up020_main_leaves_tracked_html_untouched_and_is_repeatable():
    import subprocess
    files = sorted(S.SPRINT.glob("pages/*_art_candidate_up020.html"))
    assert len(files) == 4
    before = {f: (f.read_bytes(), f.stat().st_mtime_ns) for f in files}
    cmd = [sys.executable, str(ROOT / "tools/lf_run.py"), str(ROOT / "templates/newspaper-pages/press_pages_art_up020.py"),
           "--html-only"]
    for _ in range(2):
        r = subprocess.run(cmd, cwd=ROOT, capture_output=True, text=True, env={**__import__("os").environ,
                                                                               "PYTHONDONTWRITEBYTECODE": "1"})
        assert r.returncode == 0, r.stderr
        assert r.stdout.count("(checksum verified)") == 4, r.stdout
        assert {f: (f.read_bytes(), f.stat().st_mtime_ns) for f in files} == before


def _guard_setup(tmp_path, monkeypatch):
    import shutil
    A = _real_fonts(monkeypatch)
    real = {f.name: A.recorded_sha256(f) for f in S.SPRINT.glob("pages/*_art_candidate_up020.html")}
    for f in S.SPRINT.glob("pages/*_art_candidate_up020.html"):
        shutil.copy2(f, tmp_path / f.name)
    monkeypatch.setattr(A, "OUT", tmp_path)
    before = {f.name: f.read_bytes() for f in tmp_path.iterdir()}
    return A, real, before


def test_up020_checksum_mismatch_is_rejected_before_any_overwrite(tmp_path, monkeypatch, capsys):
    A, real, before = _guard_setup(tmp_path, monkeypatch)
    bad = "0" * 64   # a deliberately wrong recorded checksum for page 6 only
    monkeypatch.setattr(A, "recorded_sha256", lambda h: bad if "page_6_" in h.name else real[h.name])
    (tmp_path / f"{A.NAMES['7']}_art_candidate_up020.html").unlink()   # page 7 would be written first if guard were late
    with pytest.raises(SystemExit) as e:
        A.main(["--html-only"])
    assert e.value.code == 2
    assert "CHECKSUM MISMATCH" in capsys.readouterr().err
    after = {f.name: f.read_bytes() for f in tmp_path.iterdir()}
    assert {k: v for k, v in before.items() if "page_7_" not in k} == after   # nothing written, page 7 not recreated


def test_up020_guard_catches_the_original_defect(tmp_path, monkeypatch, capsys):
    """Reintroduce Defect 002 (the 2026-12-14 layer leaking into the historical build): the guard must stop it."""
    A, real, before = _guard_setup(tmp_path, monkeypatch)
    import up018 as U
    monkeypatch.setattr(U, "CAL_UP019", U.CAL)
    monkeypatch.setattr(U, "COPY_EDITS_UP019", U.COPY_EDITS)
    monkeypatch.setattr(A, "recorded_sha256", lambda h: real[h.name])
    with pytest.raises(SystemExit) as e:
        A.main(["--html-only"])
    assert e.value.code == 2
    err = capsys.readouterr().err
    assert "page 3" in err and "page 7" in err
    assert {f.name: f.read_bytes() for f in tmp_path.iterdir()} == before


def test_dec14_candidates_keep_the_approved_wording(monkeypatch):
    _real_fonts(monkeypatch)
    import build_candidate_hq20261214 as C
    for k, words in DEC14_WORDING.items():
        f = S.CAND / f"{C.NAMES[k]}{C.SUFFIX}.html"
        committed = f.read_text(encoding="utf-8")
        assert all(w in committed for w in words), k
        assert C.build(k).encode() == f.read_bytes(), f"page {k}: 2026-12-14 candidate no longer rebuilds identically"


# HQ Windows Proof Continuation (2026-12-15): PR #48 is the controlling checkpoint. The Windows run must show that the
# final ten-page proof uses Front Page v006 and that no committed HTML was overwritten.

def test_final_ten_page_proof_uses_front_page_v006():
    import build_sprint_proof as B
    rows = B.pages_art20261214()
    assert [r[0] for r in rows] == list(range(1, 11))
    assert rows[0][2].relative_to(ROOT).as_posix() == "issues/issue_001/production/page-1-portland/v006/issue_001_page_1_portland_candidate_v006.png"
    assert "v006" in rows[0][3]


def _manifest(tmp_path, source, digest):
    m = tmp_path / "PROOF_MANIFEST.json"
    m.write_text(json.dumps({"pages": [{"page": 1, "source": source, "sha256": digest}]}))
    return m


def test_windows_run_integrity_check(tmp_path, monkeypatch):
    import check_windows_run_integrity as I
    stand_in = "issues/issue_001/production/page-1-portland/v006/issue_001_page_1_portland_candidate_v006.html"
    monkeypatch.setattr(I, "V006_PNG", stand_in)     # the v006 PNG is rendered on Windows; any committed file stands in
    good = _manifest(tmp_path, stand_in, I.sha(ROOT / stand_in))
    monkeypatch.setattr(I, "VALIDATION", _validation(tmp_path))   # step 08's report is written on Windows
    rows = I.checks(manifest=good, changed_html=[], validation=I.VALIDATION)
    assert all(r["ok"] for k, r in rows.items() if k != "checked_out_commit"), rows
    assert len([k for k in rows if k.startswith("up020_unchanged:")]) == 4
    # a final proof whose Page 1 is not v006, or a stale v006 sha, fails
    v005 = "issues/issue_001/production/page-1-portland/v005/issue_001_page_1_portland_candidate_v005.png"
    assert not I.checks(manifest=_manifest(tmp_path, v005, "0" * 64), changed_html=[])["final_proof_page_1_is_v006"]["ok"]
    assert not I.checks(manifest=_manifest(tmp_path, stand_in, "0" * 64), changed_html=[])["final_proof_page_1_is_v006"]["ok"]
    # any tracked HTML changed by the run fails
    bad = I.checks(manifest=good, changed_html=["issues/issue_001/production/sprint-2026-12-13/pages/x.html"])
    assert not bad["no_tracked_html_changed"]["ok"]
    # a different checked-out commit fails
    assert not I.checks(expect_commit="0" * 40, manifest=good, changed_html=[])["checked_out_commit"]["ok"]


# HQ Windows Proof Defects 003 and 004 (2026-12-15; Windows run-20261215-203013 at 63baf65 stopped at step 08)

STYLED = ROOT / "issues/issue_001/production/puzzle-dojo/styled-v1"
PREVIEW_SHA = {8: "6696e4fc20829609aa4d0c5e63040d39b31b81543f79f923a3072d39dd184b36",
               9: "e482830ee2bba0c6d205bbb1fdd91bdcfc861c07cbda34612f4c0df1e2cc0089"}
PANEL9 = (22, 676, 476, 248)


def _px(box):
    x, y, w, h = box
    k = S.PT2PX
    return int(x * k), int(y * k), int((x + w) * k), int((y + h) * k)


def _page_layer():
    """A realistic full-size page layer: the committed Page 4 render (a stand-in; Chromium is not available here)."""
    from PIL import Image
    return Image.open(ROOT / "issues/issue_001/production/page-4/issue_001_page_4_editorial_opinion.png").convert("RGB")


def _invert_box(img, box):
    import numpy as np
    from PIL import Image
    a = np.asarray(img).copy()
    x0, y0, x1, y1 = _px(box)
    a[y0:y1, x0:x1] = 255 - a[y0:y1, x0:x1]
    return Image.fromarray(a)


def test_historical_styled_previews_are_committed_unchanged():
    for n, want in PREVIEW_SHA.items():
        assert S.sha(STYLED / f"issue_001_page_{n}_puzzle_dojo_styled.preview.jpg") == want


def test_compose_press_fresh_redirects_only_previews(tmp_path):
    import compose_press_fresh as F
    out, gen = tmp_path / "styled", tmp_path / "styled" / "_generated"
    r = F._redirecting(out, gen)
    assert r / "issue_001_page_9_puzzle_dojo_styled.preview.jpg" == gen / "issue_001_page_9_puzzle_dojo_styled.preview.jpg"
    assert r / "issue_001_page_9_puzzle_dojo_styled.html" == out / "issue_001_page_9_puzzle_dojo_styled.html"
    assert type(r / "x.html") is type(out)


def _fake_styled(tmp_path, monkeypatch):
    """compose_press pointed at a copy of the styled folder, with the Chromium render replaced by a fixed page layer."""
    import shutil
    import compose_press as C
    out, gen = tmp_path / "styled-v1", tmp_path / "styled-v1" / "_generated"
    out.mkdir()
    shutil.copy2(STYLED / "issue_001_page_9_puzzle_dojo_styled.preview.jpg", out)
    layer = _page_layer()

    def render(html, pref):
        layer.save(f"{pref}.bg.png")
        layer.save(f"{pref}.ink.png")
        return {"stand_in": str(html)}
    monkeypatch.setattr(C.RL, "render", render)
    monkeypatch.setattr(C, "OUT", out)
    monkeypatch.setattr(C, "GEN", gen)
    return C, out, gen


def test_compose_press_fresh_keeps_historical_preview(tmp_path, monkeypatch):
    import compose_press_fresh as F
    C, out, gen = _fake_styled(tmp_path, monkeypatch)
    hist = out / "issue_001_page_9_puzzle_dojo_styled.preview.jpg"
    assert F.build_fresh([9], C=C) == []
    assert S.sha(hist) == PREVIEW_SHA[9]
    assert (gen / "issue_001_page_9_puzzle_dojo_styled.preview.jpg").exists()
    assert (gen / "issue_001_page_9_puzzle_dojo_styled.png").exists()
    assert C.OUT == out                                   # compose_press restored
    assert S.sha(STYLED / "issue_001_page_9_puzzle_dojo_styled.preview.jpg") == PREVIEW_SHA[9]


def test_plain_compose_press_overwrites_the_preview_and_the_guard_catches_it(tmp_path, monkeypatch):
    """Deliberate failure (the Defect 003 writer): compose_press.build alone rewrites the historical preview."""
    import compose_press_fresh as F
    C, out, gen = _fake_styled(tmp_path, monkeypatch)
    before = F.historical_previews(out)
    C.build(9, "stronger")
    assert F.changed(before) == [str(out / "issue_001_page_9_puzzle_dojo_styled.preview.jpg")]


def test_press_treatment_is_whole_page_so_treated_pages_cannot_isolate_the_panel():
    """Defect 004 root cause, reproduced: a change inside the Page 9 panel only moves pixels all over the treated page
    (whole-page paper grading, vignette fit and seeded noise), while the untreated layers differ inside the panel only."""
    import numpy as np
    base = _page_layer()
    cand = _invert_box(base, PANEL9)
    allow = np.zeros((base.height, base.width), bool)
    x, y, w, h = PANEL9
    x0, y0, x1, y1 = _px((x - 6, y - 6, w + 12, h + 12))
    allow[max(y0, 0):y1, max(x0, 0):x1] = True

    def outside(p, q):
        m = (np.asarray(p).astype(int) != np.asarray(q).astype(int)).any(axis=2)
        return int((m & ~allow).sum())
    assert outside(base, cand) == 0
    assert outside(S._treat9(base), S._treat9(cand)) > 1_000_000
    assert outside(S._treat9(base), S._treat9(base)) == 0     # deterministic for the same input


def test_page9_press_parameters_match_compose_press():
    import inspect
    import compose_press as C
    src = inspect.getsource(C.build)
    assert "seed=1990 + page" in src and S.P9_SEED == 1999
    assert "zones = [(10, 270, 50, 3000), (2062, 270, 2102, 3000)]" in src and S.P9_ZONES == [(10, 270, 50, 3000), (2062, 270, 2102, 3000)]
    assert 'PT.treat(bg, profile, seed=1990 + page, rects=rects, paper_zones=zones)' in src


def _pixel_case(tmp_path, monkeypatch, cand_layer, tamper=False):
    from PIL import Image, ImageOps
    styled, cand = tmp_path / "styled", tmp_path / "cand"
    (cand / "_generated").mkdir(parents=True)
    styled.mkdir()
    monkeypatch.setattr(S, "STYLED_GEN", styled)
    monkeypatch.setattr(S, "CAND", cand)
    monkeypatch.setattr(S, "_treat9", lambda im: ImageOps.posterize(im.convert("RGB"), 4))   # cheap deterministic stand-in
    base = Image.new("RGB", (2112, 3264), (230, 220, 200))
    base.save(styled / "p9.bg.png")
    S._treat9(base).save(styled / "issue_001_page_9_puzzle_dojo_styled.png")
    cand_layer(base).save(cand / "_generated/p9.bg.png")
    t = S._treat9(Image.open(cand / "_generated/p9.bg.png"))
    if tamper:
        t.putpixel((5, 5), (0, 0, 0))
    t.save(cand / "_generated/issue_001_page_9_puzzle_dojo_styled_candidate_art20261214.png")
    return S.check_art20261214_pixels()


def test_page9_pixel_check_passes_a_panel_only_change(tmp_path, monkeypatch):
    ok, rows = _pixel_case(tmp_path, monkeypatch, lambda b: _invert_box(b, PANEL9))
    assert ok is True, rows
    assert rows[0]["changed_px"] > 0 and rows[0]["changed_outside_allowed_px"] == 0


def test_page9_pixel_check_rejects_a_change_outside_the_panel(tmp_path, monkeypatch):
    ok, rows = _pixel_case(tmp_path, monkeypatch, lambda b: _invert_box(_invert_box(b, PANEL9), (600, 100, 40, 40)))
    assert ok is False and rows[0]["changed_outside_allowed_px"] > 0


def test_page9_pixel_check_rejects_a_change_just_beyond_the_6pt_margin(tmp_path, monkeypatch):
    x, y, w, h = PANEL9
    ok, rows = _pixel_case(tmp_path, monkeypatch, lambda b: _invert_box(b, (x + w + 6.5, y, 2, 2)))
    assert ok is False and rows[0]["changed_outside_allowed_px"] > 0


def test_page9_pixel_check_rejects_a_treated_page_not_made_from_its_layer(tmp_path, monkeypatch):
    ok, rows = _pixel_case(tmp_path, monkeypatch, lambda b: _invert_box(b, PANEL9), tamper=True)
    assert ok is False
    assert [r["treated_reproduces_from_layer"] for r in rows if "image" in r] == [True, False]


def test_compose_press_fresh_exits_2_when_a_preview_changed(monkeypatch, capsys):
    import compose_press_fresh as F
    monkeypatch.setattr(F, "build_fresh", lambda pages, profile="stronger": ["styled-v1/x.preview.jpg"])
    assert F.main(["--pages", "9"]) == 2
    assert "HISTORICAL PREVIEW CHANGED" in capsys.readouterr().err


def test_windows_runner_step_07_uses_the_preview_safe_wrapper():
    ps1 = (ROOT / "issues/issue_001/production/sprint-2026-12-13/windows-render/render_issue001.ps1").read_text(encoding="utf-8")
    line = next(l for l in ps1.splitlines() if l.startswith('Invoke-Step "07_pages8_9_press"'))
    assert "tools\\compose_press_fresh.py" in line and "styled-v1\\compose_press.py" not in line


# HQ Defects 003 and 004 methodology acceptance (2026-12-16): the Windows gate must fail closed on missing inputs

GATE_INPUTS = ["p9_base_layer", "p9_base_treated", "p9_cand_layer", "p9_cand_treated", "p10_base", "p10_cand"]


def _gate_case(tmp_path, monkeypatch, have, require):
    from PIL import Image, ImageOps
    styled, cand = tmp_path / "styled", tmp_path / "cand"
    g = cand / "_generated"
    g.mkdir(parents=True)
    styled.mkdir(parents=True)
    monkeypatch.setattr(S, "STYLED_GEN", styled)
    monkeypatch.setattr(S, "CAND", cand)
    monkeypatch.setattr(S, "_treat9", lambda im: ImageOps.posterize(im.convert("RGB"), 4))
    b9, b10 = Image.new("RGB", (2112, 3264), (230, 220, 200)), Image.new("RGB", (1584, 2448), (230, 220, 200))
    files = {"p9_base_layer": (styled / "p9.bg.png", b9),
             "p9_base_treated": (styled / "issue_001_page_9_puzzle_dojo_styled.png", S._treat9(b9)),
             "p9_cand_layer": (g / "p9.bg.png", b9),
             "p9_cand_treated": (g / "issue_001_page_9_puzzle_dojo_styled_candidate_art20261214.png", S._treat9(b9)),
             "p10_base": (g / "issue_001_page_10_back_page_candidate_hq20261214.png", b10),
             "p10_cand": (g / "issue_001_page_10_back_page_candidate_art20261214.png", b10)}
    for k in have:
        files[k][1].save(files[k][0])
    return S.check_art20261214_pixels(require=require)


def test_windows_gate_passes_only_with_all_six_inputs(tmp_path, monkeypatch):
    ok, rows = _gate_case(tmp_path, monkeypatch, GATE_INPUTS, require=True)
    assert ok is True, rows
    assert not [r for r in rows if r.get("missing_inputs")]


@pytest.mark.parametrize("gone", GATE_INPUTS)
def test_windows_gate_fails_when_any_one_input_is_missing(tmp_path, monkeypatch, gone):
    ok, rows = _gate_case(tmp_path, monkeypatch, [k for k in GATE_INPUTS if k != gone], require=True)
    assert ok is False, rows
    assert any(r.get("missing_inputs") for r in rows)


@pytest.mark.parametrize("have", [[], ["p10_base", "p10_cand"], GATE_INPUTS[:4]])
def test_windows_gate_fails_with_no_page_9_or_no_page_10_or_nothing(tmp_path, monkeypatch, have):
    ok, rows = _gate_case(tmp_path, monkeypatch, have, require=True)
    assert ok is False, rows


def test_without_the_gate_flag_a_partial_render_was_accepted(tmp_path, monkeypatch):
    """The 7917bde behaviour HQ asked about, kept for local runs without Chromium: a missing Page 9 is skipped."""
    ok, _ = _gate_case(tmp_path, monkeypatch, ["p10_base", "p10_cand"], require=False)
    assert ok is True
    ok, _ = _gate_case(tmp_path / "empty", monkeypatch, [], require=False)
    assert ok is None


def test_sprint_checks_main_fails_closed_with_the_gate_flag(tmp_path, monkeypatch):
    calls = []
    def fake(require=False):
        calls.append(require)
        return (False, [{"page": "9", "missing_inputs": ["x"]}]) if require else (None, "not rendered")
    passing = lambda: (True, [])
    for name in ["check_bindings", "check_art_html", "check_v004_html", "check_protected", "check_candidate_hq20261214",
                 "check_candidate_art20261214", "check_v004_pixels", "check_art_pixels"]:
        monkeypatch.setattr(S, name, passing)
    monkeypatch.setattr(S, "check_art20261214_pixels", fake)
    assert S.main([]) == 0                              # local run: skipped
    assert S.main([S.REQUIRE_FLAG]) == 1                # Windows gate: missing input fails
    assert calls == [False, True]


def test_windows_runner_step_08_requires_the_art20261214_inputs():
    ps = (ROOT / "issues/issue_001/production/sprint-2026-12-13/windows-render/render_issue001.ps1").read_text(encoding="utf-8")
    line = next(l for l in ps.splitlines() if l.startswith('Invoke-Step "08_sprint_checks"'))
    assert '"--require-art20261214"' in line and S.REQUIRE_FLAG == "--require-art20261214"


def _validation(tmp_path, rows=None, passed=True, name="validation.json"):
    if rows is None:
        rows = [{"page": "9", "changed_px": 10, "changed_outside_allowed_px": 0, "pass": True},
                {"page": "10", "changed_px": 10, "changed_outside_allowed_px": 0, "pass": True},
                {"page": "9", "image": "baseline", "treated_reproduces_from_layer": True, "differing_px": 0},
                {"page": "9", "image": "candidate", "treated_reproduces_from_layer": True, "differing_px": 0}]
    v = tmp_path / name
    v.write_text(json.dumps({"art20261214_pixels": {"pass": passed, "detail": rows}}), encoding="utf-8")
    return v


def test_integrity_requires_a_complete_art20261214_result(tmp_path):
    import check_windows_run_integrity as I
    assert I.art20261214_complete(_validation(tmp_path))["ok"] is True
    full = json.loads(_validation(tmp_path).read_text())["art20261214_pixels"]["detail"]
    bad = {"missing_report": tmp_path / "absent.json",
           "skipped": _validation(tmp_path, rows="not rendered", passed=None, name="a.json"),
           "failed": _validation(tmp_path, passed=False, name="b.json"),
           "no_page_10": _validation(tmp_path, [r for r in full if r["page"] != "10"], name="c.json"),
           "no_page_9_untreated": _validation(tmp_path, [r for r in full if not (r["page"] == "9" and "pass" in r)], name="d.json"),
           "no_baseline_reconstruction": _validation(tmp_path, [r for r in full if r.get("image") != "baseline"], name="e.json"),
           "candidate_not_reconstructed": _validation(tmp_path, full[:3] + [dict(full[3], treated_reproduces_from_layer=False)], name="f.json"),
           "missing_input_row": _validation(tmp_path, full + [{"page": "10", "pass": False, "missing_inputs": ["x"]}], name="g.json")}
    for why, v in bad.items():
        assert I.art20261214_complete(v)["ok"] is False, why

