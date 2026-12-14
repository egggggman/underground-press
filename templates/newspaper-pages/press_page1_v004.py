#!/usr/bin/env python3
"""Portland Front Page CANDIDATE v004 (UP-020A): v003 with the yellow banner corrected.

HQ Issue 001 Completion Sprint (2026-12-13), section C: the v002/v003 banner printed the Pizza Cipher destination
("MEET BENEATH THE GREEN LAMP AT SEVEN.", CLS-016 copy), which discloses the puzzle answer on Page 1. v004 prints
"THREE MARKS ARE NOT THREE PEOPLE." instead (the v001 banner line, from the accepted Page 3 copy).

Derived from press_page1_v003 -> press_page1_v002 (both unchanged). v001, v002, v003 and the Golden Image are preserved.
The Pizza Cipher puzzle, its answer key and the CLS-016 source classified are not touched: only the Page 1 banner string changes.
No press treatment, print or publication approval.

    python press_page1_v004.py     # writes issues/issue_001/production/page-1-portland/v004/
"""
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import press_page1_v003  # noqa: F401  (applies the v003 lead-art binding to the shared v002 module; asserts the AD-P01-01 approval)
import press_page1_v002 as V2

OLD_BANNER = "Meet beneath the green lamp at seven."
NEW_BANNER = "Three marks are not three people."     # printed upper-case by the banner helper, as in v001
assert V2.TICKER == OLD_BANNER, "v002 banner source changed; re-check UP-020A before building v004"
V2.TICKER = NEW_BANNER
V2.VER = "v004"
V2.OUT = V2.P.PROD / "page-1-portland" / "v004"
V2.NAME = "issue_001_page_1_portland_candidate_v004"

if __name__ == "__main__":
    sys.exit(V2.main())
