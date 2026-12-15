#!/usr/bin/env python3
"""Focused check of Front Page v006 after it is rendered (HQ Front Page v006 Correction Authorization, 2026-12-15).

Windows acceptance criteria checked from page-1-portland/v006/issue_001_page_1_portland_candidate_v006.fit.json:
  13 fitted zones; zero overflowing zones; AROUND THE BLOCK at or above the 8pt minimum.
With --v005-fit PATH (the fit.json of the failed Windows v005 run, kept as evidence), it also checks that every zone
other than AROUND THE BLOCK fitted to the same size and fill as in v005 (no unintended change to neighbouring content).
Wording, art and ads are checked by validate_page1_candidate.py --v006 and sprint_2026_12_13_checks.py.

    python tools/check_page1_v006_fit.py [--v005-fit PATH]
"""
import json
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
FIT = ROOT / "issues/issue_001/production/page-1-portland/v006/issue_001_page_1_portland_candidate_v006.fit.json"
ZONE, FLOOR, ZONES = "AROUND THE BLOCK", 8.0, 13


def main(argv) -> int:
    if not FIT.exists():
        print(f"not rendered yet: {FIT.relative_to(ROOT)} (run press_page1_v006.py first)")
        return 1
    fit = json.loads(FIT.read_text(encoding="utf-8"))["fit"]
    err = []
    if len(fit) != ZONES:
        err.append(f"fitted zones {len(fit)}, expected {ZONES}")
    over = [r["t"] or "(unnamed)" for r in fit if r["over"]]
    if over:
        err.append(f"overflowing zones: {over}")
    atb = [r for r in fit if r["t"] == ZONE]
    if len(atb) != 1:
        err.append(f"{ZONE} zone found {len(atb)} times")
    elif atb[0]["size"] < FLOOR:
        err.append(f"{ZONE} at {atb[0]['size']}pt, below the {FLOOR}pt minimum")
    if "--v005-fit" in argv:
        old = json.loads(Path(argv[argv.index("--v005-fit") + 1]).read_text(encoding="utf-8"))["fit"]
        if len(old) != len(fit):
            err.append(f"v005 has {len(old)} zones, v006 {len(fit)}")
        else:
            for a, b in zip(old, fit):
                if a["t"] != b["t"]:
                    err.append(f"zone order differs: {a['t']!r} vs {b['t']!r}")
                elif a["t"] != ZONE and (a["size"], a["fill"]) != (b["size"], b["fill"]):
                    err.append(f"neighbouring zone changed: {a['t'] or '(unnamed)'} {a['size']}/{a['fill']} -> {b['size']}/{b['fill']}")
    if err:
        print("\n".join("- " + e for e in err))
        return 1
    print(f"Front Page v006 fit: {len(fit)} zones, 0 overflowing, {ZONE} {atb[0]['size']:.2f}pt (fill {atb[0]['fill']})"
          + ("; other zones identical to v005" if "--v005-fit" in argv else ""))
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
