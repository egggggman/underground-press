#!/usr/bin/env python3
"""Portland Front Page CANDIDATE v003 (UP-019): v002 with the HQ-accepted AD-P01-01 v001 art in the lead slot.
Derived from press_page1_v002 (unchanged); v001, v002 and the Golden Image are preserved. No press treatment; not print approved.
The art file is referenced in place, bound to replacements/AD-P01-01/v001/approval.json (sha256 verified at build time)."""
import hashlib, json, sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent)); sys.path.insert(0, str(Path(__file__).resolve().parents[2] / "tools"))
import press_page1_v002 as V2

ROOT = Path(__file__).resolve().parents[2]
ART = ROOT / "issues/issue_001/art-desk/replacements/AD-P01-01/v001/art.png"
APPR = json.loads((ART.parent / "approval.json").read_text())
assert hashlib.sha256(ART.read_bytes()).hexdigest() == APPR["sha256"] and APPR["art_approved"] and APPR["scope"] == "art-only", "AD-P01-01 art is not approved or checksum changed"
V2.VER = "v003"; V2.OUT = V2.P.PROD / "page-1-portland" / "v003"; V2.NAME = "issue_001_page_1_portland_candidate_v003"
V2.stand_in = lambda: ("<img src='" + V2.Q.RELPATH + "issues/issue_001/art-desk/replacements/AD-P01-01/v001/art.png' "
                       "alt='Fog at the waterfront service door' style='display:block;width:100%;height:100%;object-fit:cover'>")
if __name__ == "__main__":
    sys.exit(V2.main())
