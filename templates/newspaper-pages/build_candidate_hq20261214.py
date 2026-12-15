#!/usr/bin/env python3
"""Issue 001 production candidate 2026-12-14: Pages 2, 3, 5, 6, 7 and 10 with the HQ 2026-12-14 editorial authorizations.

Same builders as the UP-020 art candidates (press_pages_art_up020.build for Pages 3, 5, 6, 7: accepted Art Desk raster in
the Art Desk slot, checksum-bound) plus Pages 2 and 10 from their authoritative builders, all reading the current
editorial layers in up018.py (UP-018, UP-019, then hq-2026-12-14/revisions: Decisions 15-21).
Page 1 is press_page1_v006.py (v005 + the HQ 2026-12-15 AROUND THE BLOCK rule); Pages 8-9 are templates/puzzle-dojo/styled-v1/build_html.py (Decision 23); Page 4 is
unchanged. Earlier candidates (sprint-2026-12-13/pages/*_up020*) and the authoritative masters are not rewritten.
No press treatment, print or publication approval.

    python build_candidate_hq20261214.py [--html-only] [2 3 5 6 7 10]
"""
import json
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import press_pages as P
import press_pages_5_10 as Q
import press_pages_art_up020 as A

ROOT = Path(__file__).resolve().parents[2]
OUT = P.PROD / "candidate-2026-12-14" / "pages"
GEN = OUT / "_generated"          # full-size PNG/PDF renders (git-ignored); HTML is tracked
REL = "../" * 5                   # same depth as sprint-2026-12-13/pages/
NAMES = {"2": "issue_001_page_2_city_beat", "10": "issue_001_page_10_back_page", **A.NAMES}
SUFFIX = "_candidate_hq20261214"


def build(k: str) -> str:
    if k == "2":
        html = P.page2(P.parse_copy(P.PROD / "city-beat/COPY.md"))
        old = "src='../../assets/art-style-studies/"
        assert html.count(old) == 1, "Page 2 lead-art path changed"
        return html.replace(old, "src='../../../assets/art-style-studies/")
    prev = Q.RELPATH   # restored afterwards: Page 1 builders share this module setting
    try:
        if k == "10":
            Q.RELPATH = REL
            return Q.PAGES["10"]()[0]
        html, b, approved = A.build(k)
    finally:
        Q.RELPATH = prev
    if b["acceptance"]["status"] != "ACCEPTED_ON_FILE" or not approved:
        raise SystemExit(f"{b['commission']}: art not accepted on file; not building a production candidate")
    return html


def main(argv) -> int:
    html_only = "--html-only" in argv
    pages = [a for a in argv if not a.startswith("--")] or ["2", "3", "5", "6", "7", "10"]
    OUT.mkdir(parents=True, exist_ok=True)
    bad = 0
    for k in pages:
        name = NAMES[k] + SUFFIX
        h = OUT / f"{name}.html"
        h.write_text(build(k), encoding="utf-8")
        print(k, "->", h.relative_to(ROOT))
        if html_only:
            continue
        import build_pages_5_10 as B
        GEN.mkdir(parents=True, exist_ok=True)
        png, pdf = GEN / f"{name}.png", GEN / f"{name}.pdf"
        if k in ("2", "3"):
            r = P.render(h, png, pdf)
            over = [f for f in r["fit"] if f["overflow_px"] > 1 or f["widthOverflow_px"] > 1]
            (OUT / f"{name}.fit.json").write_text(json.dumps(r, indent=1) + "\n")
        else:
            rep, cov = B.render(h, png, pdf)
            over = [x for x in rep if x["over"]]
            (OUT / f"{name}.fit.json").write_text(json.dumps({"page": k, "metrics": cov, "fit": rep}, indent=1) + "\n")
        from PIL import Image
        Image.open(png).convert("RGB").resize((1056, 1632), Image.LANCZOS).save(OUT / f"{name}.preview.jpg", quality=88)
        print(f"   overflowing zones: {len(over)}")
        bad += len(over)
    return 1 if bad else 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
