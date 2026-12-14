#!/usr/bin/env python3
"""Prove that Pages 5, 6, 7, 10 (and the Page 4 ALT) print their selected inventory copy verbatim.

For every content id recorded in each page's *.fit.json the matching inventory item is looked up and its words must appear
in the page's HTML master. Partial uses are explicit: business-spotlight items print only their reported sentences (the
editorial-instruction sentences are never printed), calendar items print title plus a generic invitation line and a GAP tag
(day/date/time/place are unfilled inventory placeholders), EDT-010 prints its last two sentences, LTR-010 its first sentence.
The pages must also never leak a raw {{placeholder}} or [[FIELD]].

    python tools/validate_pages_5_10_content.py              # authoritative masters (pages-5-10/), UP-019 state
    python tools/validate_pages_5_10_content.py --candidate  # candidate-2026-12-14/pages/, with the HQ 2026-12-14 layer
    python tools/validate_pages_5_10_content.py --candidate-art  # same, Page 10 from the art-integration candidate
"""
from __future__ import annotations

import html
import json
import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
PAGES = ROOT / "issues/issue_001/production/pages-5-10"


_P = json.loads((ROOT / "issues/issue_001/production/up-018/revisions/polls.up018.json").read_text(encoding="utf-8"))
UP18_POLL = [_P["instruction"], _P["drop_box"], _P["disclaimer"]]


sys.path.insert(0, str(ROOT / "templates/newspaper-pages"))
import up018 as _U   # merged UP-018 + UP-019 calendar/poll revisions (single source of truth)
CANDIDATE_ART = "--candidate-art" in sys.argv   # Page 10 from the art-integration candidate (Acceptance 004, r4)
CANDIDATE = "--candidate" in sys.argv or CANDIDATE_ART
CAND = ROOT / "issues/issue_001/production/candidate-2026-12-14/pages"
# masters were built before the HQ 2026-12-14 layer; the candidate is built with it (Decisions 19, 20, 21)
_CAL = _U.CAL if CANDIDATE else _U.CAL_UP019


def norm(s: str) -> str:
    s = html.unescape(re.sub(r"<[^>]+>", " ", s))
    s = s.replace("’", "'").replace("‘", "'").replace("“", '"').replace("”", '"')
    return re.sub(r"\s+", " ", s).strip().lower()


def sentences(t: str) -> list[str]:
    return [x.strip() for x in re.split(r"(?<=[.!?])\s+", t) if x.strip()]


def load() -> dict:
    inv = {}
    for d in (ROOT / "content").iterdir():
        f = d / "inventory.json"
        if f.is_file():
            for x in json.loads(f.read_text(encoding="utf-8")):
                inv[x["id"]] = x
    for r in sorted((ROOT / "content").glob("*/revisions/*.json")):   # UP-016 versioned copy revisions (originals stay in inventory.json)
        rv = json.loads(r.read_text(encoding="utf-8")); inv[rv["id"]] = dict(inv[rv["id"]], **{k: rv[k] for k in ("body", "headline", "byline", "related_business", "dek") if k in rv})
    if CANDIDATE:   # HQ 2026-12-14 Decision 21 classified overrides (inventory.json unchanged)
        for k, v in _U.CLS_OVERRIDES.items():
            inv[k] = dict(inv[k], **v)
    return inv


def required(item: dict, page_html: str) -> list[str]:
    i = item["id"]
    if i == "EDT-010":
        return sentences(item["body"])[-2:]
    if i == "LTR-010":   # Page 6 caption; HQ Decision 19 credits it "A reader" in the candidate
        return sentences(item["body"])[:1] + [_U.CAPTION_CREDITS["P06-LTR-010"] if CANDIDATE else item["byline"]]
    if i.startswith("BSP"):
        return [item["headline"], *sentences(item["body"])[:2]]
    if i.startswith("CAL"):
        return [item["title"], *_CAL[i].values()]
    if i.startswith("POL"):
        return [item["prompt"], *item["options"], *UP18_POLL]   # UP-018: shared instruction/drop box/disclaimer replace the original method/disclaimer
    if i.startswith("CLS"):
        return [item["copy"]] + ([item["contact"]] if norm(item["contact"]) in page_html else [])
    out = sentences(item["body"])  # sentence by sentence: a lead may be split into dek and body zones
    for k in ("headline", "byline"):
        if item.get(k):
            out.append(item[k].replace("The Seagullotine: ", ""))  # the column name is the box title
    return out


def main() -> int:
    inv = load()
    errors, count = [], 0
    for fit in sorted(PAGES.glob("*.fit.json")):
        meta = json.loads(fit.read_text(encoding="utf-8"))
        src = (CAND / fit.name.replace(".fit.json", "_candidate_hq20261214.html")) if CANDIDATE else (PAGES / fit.name.replace(".fit.json", ".html"))
        if CANDIDATE_ART and (CAND / fit.name.replace(".fit.json", "_candidate_art20261214.html")).exists():
            src = CAND / fit.name.replace(".fit.json", "_candidate_art20261214.html")
        if CANDIDATE and not src.exists():
            continue   # Page 4 ALT is not part of the candidate
        page_html = norm(src.read_text(encoding="utf-8").split("<script>")[0].split("</style>")[-1])
        for leak in ("{{", "}}", "[[", "]]"):
            if leak in page_html:
                errors.append(f"page {meta['page']}: raw placeholder text {leak!r} printed")
        for cid in meta["content_ids"]:
            if cid not in inv:
                errors.append(f"page {meta['page']}: unknown id {cid}")
                continue
            if inv[cid].get("status") != "approved-inventory":
                errors.append(f"page {meta['page']}: {cid} is not approved-inventory")
            for need in required(inv[cid], page_html):
                if norm(need) not in page_html:
                    errors.append(f"page {meta['page']}: {cid} text not printed verbatim: {need[:60]!r}")
            count += 1
    if errors:
        print("\n".join(f"- {e}" for e in errors))
        return 1
    print(f"verbatim check passed{' (candidate 2026-12-14' + (', art integration' if CANDIDATE_ART else '') + ')' if CANDIDATE else ''}: {count} inventory item uses across {len(list(PAGES.glob('*.fit.json')))} page records; no raw placeholders printed")
    return 0


if __name__ == "__main__":
    sys.exit(main())
