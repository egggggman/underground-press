#!/usr/bin/env python3
"""Portland Front Page CANDIDATE v005: v004 with the HQ 2026-12-14 editorial authorizations that touch Page 1.

HQ Issue 001 Production Continuation (2026-12-14), section A:
  Decision 14  the Page 1 dangling reference ("such a group ... or that the name identifies a real organization at all",
               whose antecedent, the "Foot Clan" name, is on Page 3 only) becomes the HQ sentence below. Page 3 keeps its
               sentence, where the antecedent is printed.
  Decision 16  "the black clothing matches" becomes "witnesses described similar dark clothing", still under Unconfirmed
               (same wording as the edited Page 3 copy).
  Decision 21  "missing from the press drop" becomes "missing from the staffed press drop" (public collection point).
Everything else is v004: banner "THREE MARKS ARE NOT THREE PEOPLE.", AD-P01-01 v001 art, ads, index, polls.
Derived from press_page1_v004 -> v003 -> v002 (all unchanged); v001-v004 and the Golden Image are preserved.
No press treatment, print or publication approval.

    python press_page1_v005.py              # HTML, PNG, PDF (needs Playwright Chromium)
    python press_page1_v005.py --html-only  # HTML only
"""
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import press_page1_v004  # noqa: F401  (applies v003 art binding and the v004 banner to the shared v002 module)
import press_page1_v002 as V2

OLD_14 = "The newsroom has not confirmed that such a group caused these incidents—or that the name identifies a real organization at all."
NEW_14 = "The newsroom has not confirmed that an organized group caused these incidents."
OLD_16, NEW_16 = "the black clothing matches;", "witnesses described similar dark clothing;"
OLD_21, NEW_21 = "missing from the press drop", "missing from the staffed press drop"

i = [n for n, (_, t) in enumerate(V2.STORY) if t == OLD_14]
assert len(i) == 1, "v002 story source changed; re-check HQ Decision 14 before building v005"
V2.STORY[i[0]] = ("hq-decision-14", NEW_14)
assert V2.KNOW[1].count(OLD_16) == 1, "Decision 16 source changed"
V2.KNOW = (V2.KNOW[0], V2.KNOW[1].replace(OLD_16, NEW_16))
j = [n for n, x in enumerate(V2.NOTES) if x[0] == "RETURNED"]
assert len(j) == 1 and V2.NOTES[j[0]][2].count(OLD_21) == 1, "Decision 21 source changed"
V2.NOTES[j[0]] = (*V2.NOTES[j[0]][:2], V2.NOTES[j[0]][2].replace(OLD_21, NEW_21))
assert V2.TICKER == "Three marks are not three people."
V2.VER = "v005"
V2.OUT = V2.P.PROD / "page-1-portland" / "v005"
V2.NAME = "issue_001_page_1_portland_candidate_v005"
HQ_TEXT = {"hq-decision-14": NEW_14}   # sentences printed on HQ's own wording, not copied from Page 2 / Page 3 copy


def build() -> str:
    V2.Q.RELPATH = "../" * 5   # page-1-portland/v005/ depth; other builders sharing the module may have changed it
    return V2.build()


def html_only() -> int:
    V2.OUT.mkdir(parents=True, exist_ok=True)
    (V2.OUT / f"{V2.NAME}.html").write_text(build(), encoding="utf-8")
    print("wrote", V2.OUT / f"{V2.NAME}.html")
    return 0


if __name__ == "__main__":
    sys.exit(html_only() if "--html-only" in sys.argv else V2.main())
