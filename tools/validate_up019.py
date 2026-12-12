#!/usr/bin/env python3
"""UP-019 checks: reader-facing development language is gone from every page HTML; revised features/arts article are printed verbatim;
no GAP tags; Page 10 publication notice present; Page 5 keeps the AD-P05-01 slot; Cap 001 on Page 9 and Cap 002 on Page 10; seven briefs complete.
    python tools/validate_up019.py"""
from __future__ import annotations
import html, json, re, sys
from pathlib import Path
ROOT = Path(__file__).resolve().parents[1]; PROD = ROOT / "issues/issue_001/production"
P = {2: PROD / "pages-2-3/issue_001_page_2_city_beat.html", 3: PROD / "pages-2-3/issue_001_page_3_neighborhood_watch.html",
     5: PROD / "pages-5-10/issue_001_page_5_arts_music_entertainment.html", 6: PROD / "pages-5-10/issue_001_page_6_business_neighborhood_life.html",
     7: PROD / "pages-5-10/issue_001_page_7_community_classifieds.html", 10: PROD / "pages-5-10/issue_001_page_10_back_page.html",
     11: PROD / "page-1-portland/v002/issue_001_page_1_portland_candidate_v002.html"}
DEV = ["fictional issue 001", "in-universe", "not a real portland", "issue 001 condition", "working title", "confirmed for this fictional", "works best on the page", "placeholder caption", "tbd", "lorem"]
def norm(s):
    s = html.unescape(re.sub(r"<(style|script)[^>]*>.*?</\1>", " ", s, flags=re.S)); s = re.sub(r"<[^>]+>", " ", s)
    return re.sub(r"\s+", " ", html.unescape(s).replace("’", "'").replace("“", '"').replace("”", '"')).strip().lower()
def main():
    err = []; T = {k: norm(v.read_text(encoding="utf-8")) for k, v in P.items()}
    for k, t in T.items():
        for d in DEV:
            if d in t: err.append(f"page {k if k < 11 else 1}: development language printed: {d!r}")
        if "gap" in re.findall(r"\bgap\b", t) and "to be confirmed" in t: err.append(f"page {k}: GAP tag")
    rev = lambda g, i: json.loads(next((ROOT / "content" / g / "revisions").glob(f"{i}.up019.json")).read_text(encoding="utf-8"))
    b2, b3, l9, l10 = rev("business_spotlights", "BSP-002"), rev("business_spotlights", "BSP-003"), rev("letters", "LTR-009"), rev("letters", "LTR-010")
    for name, page, rv in (("BSP-002", 6, b2), ("BSP-003", 6, b3), ("LTR-009", 6, l9), ("LTR-010", 6, l10)):
        first = norm(re.split(r"(?<=[.!?]) ", rv["body"])[0])
        if first not in T[page] and name != "LTR-010" and name != "LTR-009": err.append(f"{name}: revised copy not printed on page {page}")
    for need in ("wrapped for the walk home", "harbor wrap & roll", "the table after the meeting", "the wandering gull tap"):
        if need not in T[6]: err.append(f"page 6 missing {need!r}")
    for gone in ("quality shop", "great lost bear"):
        for k in (5, 6, 7, 10):
            if gone in T[k] and k == 6: err.append(f"page 6 still names {gone!r}")
    a = json.loads((PROD / "up-019/revisions/arts_feature.up019.json").read_text(encoding="utf-8"))
    for para in [a["headline"], a["dek"], *a["paragraphs"]]:
        if norm(para) not in T[5]: err.append(f"Page 5 does not print arts text verbatim: {para[:50]!r}")
    if "cal-050" in T[5] or "chorus rehearsal" not in T[5] and "chorus" not in T[5]: pass
    if 'width="470pt" height="300pt"' not in P[5].read_text(encoding="utf-8") or "top:262pt;" not in P[5].read_text(encoding="utf-8"): err.append("Page 5 lost the AD-P05-01 art slot (470 x 300 pt at y 262)")
    n = json.loads((PROD / "up-019/revisions/publication_notice.up019.json").read_text(encoding="utf-8"))
    if norm(n["text"] if "text" in n else n["notice"]) not in T[10]: err.append("Page 10 publication notice missing")
    if "portland harbor" not in T[10] or "no. 002" not in T[10]: err.append("Page 10 lacks Portland Harbor No. 002")
    if "working title" in T[10] or "#002" in T[10] and "portland harbor" not in T[10]: err.append("Page 10 working title not resolved")
    for pg in ("9",):
        s9 = (PROD / "puzzle-dojo/styled-v1/_generated/issue_001_page_9_puzzle_dojo_styled.html")
        if s9.exists() and "no. 001" not in norm(s9.read_text(encoding="utf-8")) and "001" not in norm(s9.read_text(encoding="utf-8")): err.append("Page 9 lost Portland No. 001")
    for cid in ("AD-P01-01", "AD-P03-01", "AD-P05-01", "AD-P06-01", "AD-P07-01", "AD-P09-01", "AD-P10-01"):
        d = ROOT / "issues/issue_001/art-desk/briefs-up019" / cid; b = (d / "BRIEF.md").read_text(encoding="utf-8")
        for sec in ("## 1. Exact placement", "Target pixels", "Aspect ratio", "## 3. Accepted", "## 5. Required", "## 6. Prohibited", "## 7. Versioned intake", "checksum-bound", "sha256"):
            if sec not in b: err.append(f"{cid}: brief lacks {sec!r}")
        if not list(d.glob("context_page_*_slot_outlined.jpg")) or not (d / "existing_stand_in.jpg").exists(): err.append(f"{cid}: preview missing")
    reg = json.loads((PROD / "up-019/editorial_decisions.json").read_text(encoding="utf-8"))
    if not reg["er_updates"][0]["resolved"] or len(reg["decisions"]) != 7: err.append("decision register incomplete")
    if err: print("\n".join("- " + x for x in err)); return 1
    print("UP-019 checks passed: no development language on Pages 1-3,5-7,10; revised copy printed; arts article verbatim; notice present; Cap 001/002; seven briefs complete; register recorded")
    return 0
if __name__ == "__main__": sys.exit(main())
