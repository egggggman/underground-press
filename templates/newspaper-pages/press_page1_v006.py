#!/usr/bin/env python3
"""Portland Front Page CANDIDATE v006: v005 plus one scoped style rule (HQ Front Page v006 Correction Authorization,
2026-12-15, reference Windows Proof Defect 001).

Windows run at 0f12444 (step 05a): AROUND THE BLOCK overflowed at the 8pt floor (fill 1.02), because Decision 21's
"staffed" adds one line to the RETURNED item. HQ authorized only this rule, which removes the empty bottom margin under
the box's last paragraph (it sits below the last line of text and prints nothing):

    .box[data-name='AROUND THE BLOCK'] .bd .it:last-child{margin-bottom:0}

Everything else is v005: every approved word (Decisions 14, 16, 21), the 8pt minimum type size, page geometry, fitting
thresholds, AD-P01-01 v001 art, ads and banner. v001-v005 and the Golden Image are preserved.
No press treatment, print or publication approval.

    python press_page1_v006.py              # HTML, PNG, PDF (needs Playwright Chromium)
    python press_page1_v006.py --html-only  # HTML only
"""
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import press_page1_v005 as V5   # applies v004 banner, AD-P01-01 art and Decisions 14, 16, 21 to the shared v002 module
import press_page1_v002 as V2

RULE = ".box[data-name='AROUND THE BLOCK'] .bd .it:last-child{margin-bottom:0}"
HQ_TEXT = V5.HQ_TEXT
VER, NAME = "v006", "issue_001_page_1_portland_candidate_v006"
OUT = V2.P.PROD / "page-1-portland" / VER
_BUILD_V002 = V2.build   # the shared module is not left re-pointed: v005 and earlier still rebuild in the same process


def _v006(fn):
    saved = (V2.VER, V2.OUT, V2.NAME, V2.build)
    V2.VER, V2.OUT, V2.NAME, V2.build = VER, OUT, NAME, build
    try:
        return fn()
    finally:
        V2.VER, V2.OUT, V2.NAME, V2.build = saved


def build() -> str:
    def go():
        V2.Q.RELPATH = "../" * 5   # page-1-portland/v006/ depth; other builders sharing the module may have changed it
        return _BUILD_V002()
    saved = (V2.VER, V2.OUT, V2.NAME)
    V2.VER, V2.OUT, V2.NAME = VER, OUT, NAME
    try:
        h = go()
    finally:
        V2.VER, V2.OUT, V2.NAME = saved
    assert h.count("</style>") == 1 and "data-name='AROUND THE BLOCK'" in h, "v005 page structure changed; re-check before building v006"
    return h.replace("</style>", RULE + "</style>", 1)


def html_only() -> int:
    OUT.mkdir(parents=True, exist_ok=True)
    (OUT / f"{NAME}.html").write_text(build(), encoding="utf-8")
    print("wrote", OUT / f"{NAME}.html")
    return 0


if __name__ == "__main__":
    sys.exit(html_only() if "--html-only" in sys.argv else _v006(V2.main))
