"""The committed-font restore tool must reproduce exactly the subsets embedded in the committed pages."""
import hashlib
import importlib.util
import json
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
spec = importlib.util.spec_from_file_location("rcfs", ROOT / "tools/restore_committed_font_subsets.py")
rcfs = importlib.util.module_from_spec(spec)
spec.loader.exec_module(rcfs)

PAGES = sorted((ROOT / "issues/issue_001/production").glob("page-1-portland/v00*/issue_001_page_1_portland_candidate_v00*.html")) + \
    sorted((ROOT / "issues/issue_001/production/sprint-2026-12-13/pages").glob("*_art_candidate_up020.html"))


def test_recorded_hashes_cover_all_seven_faces():
    assert set(rcfs.expected()) == set(rcfs.FACES.values())


def test_v003_embeds_the_recorded_subsets():
    got = rcfs.decode(rcfs.SOURCE)
    assert {n: hashlib.sha256(d).hexdigest() for n, d in got.items()} == rcfs.expected()


def test_every_sprint_page_embeds_the_same_subsets():
    want = rcfs.expected()
    assert PAGES
    for p in PAGES:
        got = rcfs.decode(p)
        assert {n: hashlib.sha256(d).hexdigest() for n, d in got.items()} == want, p.name
