"""F2 label-interior OCR preprocessing (HQ Issue 001: F2 Diagnostic Disposition, 2026-12-16).

The Windows run at dedfb71 failed F2 on "16 WORDS · 1 SECRET" (best 0.846 < 0.900).  These tests use the Windows
evidence committed unchanged under evidence/f2_dedfb71_windows: they rebuild the exact OCR inputs Windows used, check
that the new preprocessing paints only border/panel rows white and never touches lettering, and prove that the
threshold, the confusable folds and the crop set are unchanged (no substitution, no relaxed score).
"""
import difflib, hashlib, importlib.util, json, re
from pathlib import Path

import numpy as np
import pytest
from PIL import Image

ROOT = Path(__file__).resolve().parent.parent
EV = ROOT / "issues/issue_001/production/sprint-2026-12-13/evidence/f2_dedfb71_windows"
DIAG = EV / "up-f2-diagnosis"
SRC = ROOT / "tools/validate_puzzle_styled.py"


@pytest.fixture(scope="module")
def V():
    spec = importlib.util.spec_from_file_location("validate_puzzle_styled_f2", SRC)
    m = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(m)
    return m


class Shifted:
    """Stands in for the final page raster, using the Windows 1:1 crop saved at (x - 8 pt, y - 4 pt)."""
    def __init__(self, im, ox, oy):
        self.im, self.ox, self.oy = im, ox, oy

    def crop(self, b):
        return self.im.crop((b[0] - self.ox, b[1] - self.oy, b[2] - self.ox, b[3] - self.oy))


def tags():
    return json.loads((DIAG / "f2_diagnosis.json").read_text(encoding="utf-8"))["tags"]


def finals(V):
    for i, t in enumerate(tags()):
        x, y, w, h = t["box_pt"]
        yield i, t, Shifted(Image.open(DIAG / "crops" / f"tag{i}_1to1.png"), int((x - 8) * V.S), int((y - 4) * V.S))


def raw(V, fin, box, ex, ey):
    x, y, w, h = box
    return fin.crop((int((x - ex) * V.S), int((y - ey) * V.S), int((x + w + ex) * V.S), int((y + h + ey) * V.S))).convert("L")


def test_red_evidence_preserved_byte_for_byte():
    lines = [ln for ln in (EV / "MANIFEST.sha256").read_text(encoding="utf-8").splitlines() if ln and not ln.startswith("#")]
    assert len(lines) == 45
    for ln in lines:
        digest, name = ln.split("  ", 1)
        assert hashlib.sha256((EV / name).read_bytes()).hexdigest() == digest, name
    out = (EV / "11_puzzle_styled.out.log").read_text(encoding="utf-8")
    assert "bad=['16 WORDS · 1 SECRET']" in out and "37/38 checks passed" in out


def test_current_f2_inputs_rebuild_exactly_as_windows(V):
    n = 0
    for i, t, fin in finals(V):
        for ci, (ex, ey, sc) in enumerate(V.F2_CROPS):
            cur = V.f2_crop(fin, t["box_pt"], ex, ey, sc, interior=False)
            win = Image.open(DIAG / "crops" / f"tag{i}_crop{ci}.png")
            assert cur.size == win.size and np.array_equal(np.asarray(cur), np.asarray(win)), (t["text"], ci)
            n += 1
    assert n == 30


def test_label_interior_paints_only_border_and_panel_rows(V):
    for i, t, fin in finals(V):
        for ex, ey, sc in V.F2_CROPS:
            c = raw(V, fin, t["box_pt"], ex, ey)
            a, m = np.asarray(c), np.asarray(V.f2_label_interior(c))
            painted = np.where((a != m).any(axis=1))[0]
            kept = np.setdiff1d(np.arange(a.shape[0]), painted)
            dark = (a < V.F2_DARK_LEVEL).mean(axis=1)
            assert 7 <= len(painted) <= 10, (t["text"], len(painted))
            assert painted.max() == a.shape[0] - 1 and np.all(np.diff(painted) == 1)    # one run, at the bottom edge
            assert np.all(m[painted] == 255)
            assert np.array_equal(a[kept], m[kept])                                      # lettering rows untouched
            assert dark[painted].min() >= 0.8 and dark[kept].max() <= 0.52               # separation measured on Windows


def test_label_interior_removes_the_dark_bar_from_every_failing_input(V):
    for i, t, fin in finals(V):
        new = np.asarray(V.f2_crop(fin, t["box_pt"], 2, 0, 2))[25:-25, 25:-25]
        old = np.asarray(V.f2_crop(fin, t["box_pt"], 2, 0, 2, interior=False))[25:-25, 25:-25]
        assert (old[-10:] < 90).mean() > 0.6                                             # current input ends in a black bar
        assert (new[-10:] < 90).mean() < 0.05


def _paper(h=36, w=200):
    return np.full((h, w), 230, np.uint8)


def test_clean_label_is_unchanged(V):
    a = _paper()
    a[6:26, 10:190:12] = 10                                                              # strokes, no border
    assert np.array_equal(np.asarray(V.f2_label_interior(Image.fromarray(a))), a)


def test_all_dark_or_tall_dark_run_is_left_unchanged(V):
    a = np.full((36, 200), 20, np.uint8)
    assert np.array_equal(np.asarray(V.f2_label_interior(Image.fromarray(a))), a)
    b = _paper()
    b[15:] = 20                                                                          # 21 of 36 rows: over the 40% limit
    assert np.array_equal(np.asarray(V.f2_label_interior(Image.fromarray(b))), b)
    c = _paper()
    c[21:] = 20                                                                          # 15 of 36 rows: just over 40%
    assert np.array_equal(np.asarray(V.f2_label_interior(Image.fromarray(c))), c)


def test_heavy_lettering_row_stops_the_paint(V):
    a = _paper()
    a[26:] = 20                                                                          # border + panel
    a[25, :110] = 10                                                                     # 55% dark glyph row touching it
    m = np.asarray(V.f2_label_interior(Image.fromarray(a)))
    assert np.array_equal(m[:26], a[:26]) and np.all(m[26:] == 255)


def test_top_band_is_painted_symmetrically(V):
    a = _paper()
    a[:4] = 20
    a[10:20, 20:180:10] = 10
    m = np.asarray(V.f2_label_interior(Image.fromarray(a)))
    assert np.all(m[:4] == 255) and np.array_equal(m[4:], a[4:])


def test_threshold_folds_and_crops_unchanged(V):
    s = SRC.read_text(encoding="utf-8")
    assert 'conf = str.maketrans("ILGOSZ", "11605 2".replace(" ", ""))' in s
    assert 'norm_t = lambda t: re.sub(r"[^A-Z0-9]", "", t.upper()).translate(conf)' in s
    assert s.count("norm_t(e[\"text\"])).ratio() >= 0.9:") == 1
    assert V.F2_CROPS == ((2, 0, 2), (1, 0, 2), (2, 0, 3), (3, -1, 3), (1.5, 0, 2.5), (2.5, 0, 2))
    assert "for ex, ey, sc in F2_CROPS:" in s and "ocr(f2_crop(final, (x, y, w, h), ex, ey, sc), None, 7)" in s


@pytest.mark.parametrize("read", ["SWORDS SECRET", "AS WORDS SECRET", "bb WORDS SECRET", "Ab WORDS SECRET", "oS WORDS SECRET", "16 VVORDS · 1 SECRET"])
def test_wrong_reads_still_fail_at_0_9(read):
    conf = str.maketrans("ILGOSZ", "116052")
    norm = lambda t: re.sub(r"[^A-Z0-9]", "", t.upper()).translate(conf)
    assert difflib.SequenceMatcher(None, norm(read), norm("16 WORDS · 1 SECRET")).ratio() < 0.9


def test_existing_tolerance_recorded():
    """Unchanged 0.9 rule, recorded for HQ: up to two dropped glyphs of this 14-character tag still pass; the
    Windows read (16 read as S and the lone 1 dropped: three character errors) does not."""
    conf = str.maketrans("ILGOSZ", "116052")
    norm = lambda t: re.sub(r"[^A-Z0-9]", "", t.upper()).translate(conf)
    want = norm("16 WORDS · 1 SECRET")
    assert difflib.SequenceMatcher(None, norm("16 WORDS SECRET"), want).ratio() >= 0.9
    assert difflib.SequenceMatcher(None, norm("6 WORDS SECRET"), want).ratio() >= 0.9
    assert difflib.SequenceMatcher(None, norm("SWORDS SECRET"), want).ratio() < 0.9


def test_correct_read_passes():
    conf = str.maketrans("ILGOSZ", "116052")
    norm = lambda t: re.sub(r"[^A-Z0-9]", "", t.upper()).translate(conf)
    assert difflib.SequenceMatcher(None, norm("16 WORDS 1 SECRET"), norm("16 WORDS · 1 SECRET")).ratio() == 1.0
