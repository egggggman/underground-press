#!/usr/bin/env python3
"""Validate the UP-018 Portland Front Page candidate (v001) and the Golden Image lock.

Checks: no New York / non-Portland terms; Issue 001 / First Edition / 50¢ and no printed calendar date; index equals the real
ten-page map; story sentences are verbatim from accepted Page 2 / Page 3 copy; the Page 2 'Page One' reference is supported
by the candidate; approved ads referenced are untouched approved library files; Golden Image checksum unchanged.

    python tools/validate_page1_candidate.py
"""
from __future__ import annotations

import hashlib
import html
import json
import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
PROD = ROOT / "issues/issue_001/production"
H1 = PROD / "page-1-portland/v001/issue_001_page_1_portland_candidate.html"
H3 = PROD / "page-1-portland/v003/issue_001_page_1_portland_candidate_v003.html"
H2 = PROD / "page-1-portland/v002/issue_001_page_1_portland_candidate_v002.html"
GOLD = ROOT / "design-system/references/the-underground-press-golden-image.png"
GOLD_SHA = "d424a2885e763f6bd42e84603004b039931b9576df667eeb720bd996b95f39d9"   # blob committed in 85c3246 "Establish visual Golden Image" (never modified since). NOTE: page_contract.json benchmark_sha256 (07d4e833...) names a different artifact; flagged for HQ in UP-018 report.
BAD = ["new york", "manhattan", "brooklyn", "canal street", "franklin street", "con edison", "east river", "riverside park", "columbus park",
       "midtown", "walker gallery", "five boroughs", "subway", "lower manhattan", "212", "tony's pizza", "1991", "may 13"]
MAP = [("City Beat", "2"), ("Crime & Neighborhood Watch", "3"), ("Editorial & Opinion", "4"), ("Arts, Music & Entertainment", "5"),
       ("Business & Neighborhood Life", "6"), ("Community & Classifieds", "7"), ("Puzzle Dojo", "8-9"), ("Back Page", "10")]


def norm(s: str) -> str:
    s = html.unescape(re.sub(r"<[^>]+>", " ", s)).replace("’", "'").replace("“", '"').replace("”", '"')
    return re.sub(r"\s+", " ", s).strip().lower()


def edited(name: str) -> str:
    """COPY.md text with the UP-019 reader-facing copy edits applied (the file on disk stays the original)."""
    sys.path.insert(0, str(ROOT / "templates/newspaper-pages"))
    import up018
    text = (PROD / name / "COPY.md").read_text(encoding="utf-8")
    for old, new in up018.COPY_EDITS.get(name, []):
        pat = (r"\s+" if old.startswith(" ") else "") + r"\s+".join(re.escape(w) for w in old.split())
        text, n = re.subn(pat, lambda m, r=new: r, text, count=1)
        assert n == 1, old
    return text


def main() -> int:
    v3 = "--v003" in sys.argv
    v2 = "--v001" not in sys.argv
    H = H3 if v3 else (H2 if v2 else H1)
    err = []
    raw = H.read_text(encoding="utf-8")
    page = norm(raw.split("</style>")[-1].split("<script>")[0])
    for b in BAD:
        if b in page:
            err.append(f"non-Portland / dated term printed: {b!r}")
    for need in ("issue 001", "first edition", "50¢", "first edition!", "portland above / portland below"):
        if norm(need) not in page:
            err.append(f"missing publication identity: {need!r}")
    if re.search(r"\b(19|20)\d\d\b", page) or re.search(r"\b(jan|feb|mar|apr|may|jun|jul|aug|sep|oct|nov|dec)[a-z]* \d{1,2}\b", page):
        err.append("a calendar date appears to be printed")
    if "gap" in re.findall(r"class='([^']*)'", raw.split("<script>")[0].split("</style>")[-1]) or "TO BE CONFIRMED" in raw:
        err.append("GAP / placeholder tags printed")
    for name, p in MAP:
        if not re.search(re.escape(norm(name)) + r"\s+" + re.escape(p) + r"\b", page):
            err.append(f"index entry missing/mismatched: {name} {p}")
    sys.path.insert(0, str(ROOT / "templates/newspaper-pages"))
    if v2:
        import press_page1_v002 as P1
        if v3:
            sys.path.insert(0, str(ROOT / "tools"))
            ap = json.loads((ROOT / "issues/issue_001/art-desk/replacements/AD-P01-01/v001/approval.json").read_text())
            art = ROOT / "issues/issue_001/art-desk/replacements/AD-P01-01/v001/art.png"
            if hashlib.sha256(art.read_bytes()).hexdigest() != ap["sha256"] or ap["scope"] != "art-only" or not ap["art_approved"]:
                err.append("AD-P01-01 approval/checksum mismatch")
            if "AD-P01-01/v001/art.png" not in raw:
                err.append("v003 does not reference the approved AD-P01-01 v001 art")
        src = {"city-beat": norm(edited("city-beat")), "neighborhood-watch": norm(edited("neighborhood-watch"))}
        for dev in ("fictional issue 001", "in-universe", "not a real", "working title", "placeholder", "confirmed for this"):
            if dev in page:
                err.append(f"production-only language printed: {dev!r}")
        if "sewer-cap.svg" not in raw and "golden-skin/components/sewer-cap" not in raw:
            err.append("Front Page cap preview does not use the approved Page 9 component")
        if "quick steps at the" not in page or "waterfront door" not in page:
            err.append("v002 headline missing")
        if re.search(r"\b(four|three|two|five|six) (people|figures|men|women)\b", norm(P1.DEK + " " + P1.CAPTION)) and "maybe two" not in norm(P1.DEK):
            err.append("figure count asserted in dek/caption")
        pairs = P1.STORY + [P1.KNOW, P1.WEATHER, *P1.TRANSIT, P1.PULL, P1.ADVICE, P1.FOGLINE]
    else:
        import press_page1 as P1
        src = {"city-beat": norm((PROD / "city-beat/COPY.md").read_text(encoding="utf-8")), "neighborhood-watch": norm((PROD / "neighborhood-watch/COPY.md").read_text(encoding="utf-8"))}
        pairs = P1.STORY + [P1.KNOW, P1.WEATHER, *P1.TRANSIT]
    for k, t in pairs:
        if norm(t) not in src[k]:
            err.append(f"not verbatim from {k} copy: {t[:60]!r}")
    if "waterfront service entrance" not in page or "maybe two" not in page:
        err.append("Page 2 'details on Page One' reference unsupported by candidate")
    for aid in ("crust-bucket", "tonys-donuts"):
        if f"approved/{aid}.png" not in raw and f"approved_v2/{aid}-v2.png" not in raw:
            err.append(f"approved ad not referenced from library: {aid}")
    if hashlib.sha256(GOLD.read_bytes()).hexdigest() != GOLD_SHA:
        err.append("GOLDEN IMAGE CHECKSUM CHANGED")
    if err:
        print("\n".join("- " + x for x in err)); return 1
    print(f"Portland Front Page candidate {'v003' if v3 else 'v002' if v2 else 'v001'} valid; Golden Image checksum unchanged; index matches the ten-page map; no date; no GAP tags")
    return 0


if __name__ == "__main__":
    sys.exit(main())
