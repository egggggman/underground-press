import json, os
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
D = os.path.join(ROOT, "issues/issue_001/assets/puzzle-dojo/functional-v1/data")


def test_corrections_overlay_matches_fixture_entries():
    base = {e["id"]: e for e in json.load(open(os.path.join(D, "crossword.json")))["entries"]}
    ov = json.load(open(os.path.join(D, "clue_corrections.json")))["corrections"]
    assert len(ov) == 4
    for c in ov:
        e = base[c["id"]]
        assert e["answer"] == c["answer"]
        assert e["clue"] == c["previous_clue"]           # overlay targets the unmodified historical clue
        assert c["corrected_clue"] != c["previous_clue"] and c["reason"]
        assert f"({e['length']})" not in c["corrected_clue"]  # length is added at print time
