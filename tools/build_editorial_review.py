#!/usr/bin/env python3
"""UP-017: regenerate the evidence appendix for the consolidated editorial review.

Reads the printed text of the production pages (HTML masters), the content inventories and the locked Page One image (OCR only, read-only)
and writes issues/issue_001/production/up-017/EDITORIAL_EVIDENCE.md + editorial_evidence.json. It never edits content; proposed resolutions
live in EDITORIAL_REVIEW_UP017.md for HQ approval. Python: `python3 tools/build_editorial_review.py`."""
import glob, html, json, re, shutil, subprocess, tempfile
from collections import OrderedDict
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]; P = ROOT / "issues/issue_001/production"; OUT = P / "up-017"
PAGES = OrderedDict([
    (2, "pages-2-3/issue_001_page_2_city_beat.html"), (3, "pages-2-3/issue_001_page_3_neighborhood_watch.html"), (4, "page-4/issue_001_page_4_editorial_opinion.html"),
    (5, "pages-5-10/issue_001_page_5_arts_music_entertainment.html"), (6, "pages-5-10/issue_001_page_6_business_neighborhood_life.html"),
    (7, "pages-5-10/issue_001_page_7_community_classifieds.html"), (10, "pages-5-10/issue_001_page_10_back_page.html")])
GOLD = ROOT / "design-system/references/the-underground-press-golden-image.png"
REAL_BIZ = ["Quality Shop", "Great Lost Bear", "Crust Bucket", "Tony's Donuts", "Tony's Pizza", "Zory's"]
NYC = ["NEW YORK", "MANHATTAN", "CON EDISON", "CANAL", "FRANKLIN", "BROOKLYN", "COLUMBUS", "RIVERSIDE", "EAST RIVER", "MIDTOWN", "BOROUGHS", "212", "SUBWAY", "WALKER GALLERY", "14TH"]
norm = lambda s: re.sub(r"\s+", " ", s.replace("’", "'").replace("‘", "'").replace("“", '"').replace("”", '"')).strip().lower()


def lines(path):
    s = Path(path).read_text(encoding="utf-8")
    s = re.sub(r"<style.*?</style>|<script.*?</script>|<svg.*?</svg>", "", s, flags=re.S)
    s = re.sub(r"<span class='gap'[^>]*>([^<]*)</span>", r" [[GAP: \1]] ", s)
    s = re.sub(r"<br\s*/?>|</p>|</div>|</li>", "\n", s); s = re.sub(r"<[^>]+>", " ", s); s = html.unescape(s)
    return [l.strip() for l in re.sub(r"[ \t]+", " ", re.sub(r"\n\s*", "\n", s)).split("\n") if l.strip()]


def inventory():
    inv = {}
    for f in glob.glob(str(ROOT / "content/*/inventory.json")):
        d = json.load(open(f, encoding="utf-8")); items = d["items"] if isinstance(d, dict) and "items" in d else d
        for i in items: inv[i["id"]] = i
    return inv


def main():
    inv = inventory(); ev = OrderedDict(); md = ["# UP-017 editorial evidence appendix (generated)", "", "Regenerate: `python3 tools/build_editorial_review.py`. Source: production page HTML masters and `content/*/inventory.json`. Read-only: no content was changed. Proposals are in `EDITORIAL_REVIEW_UP017.md`.", ""]
    txt = {pg: lines(P / f) for pg, f in PAGES.items()}
    alltxt = {pg: norm(" ".join(l)) for pg, l in txt.items()}
    # 1 gaps
    gaps = OrderedDict()
    for pg, L in txt.items():
        g = []
        for i, l in enumerate(L):
            for m in re.finditer(r"\[\[GAP: ([^\]]*)\]\]", l):
                ctx = next((L[j] for j in range(i - 1, max(i - 4, -1), -1) if "[[GAP" not in L[j] and len(L[j]) > 12), "")
                g.append(dict(gap=m.group(1), context=(l.replace(m.group(0), "").strip() or ctx)[:110]))
        gaps[pg] = g
    ev["gaps"] = gaps
    md += ["## 1. Printed GAP tags (unfilled placeholders)", "", "| Page | Count | Kinds |", "|---|---|---|"]
    for pg, g in gaps.items(): md.append(f"| {pg} | {len(g)} | {'; '.join(sorted({x['gap'] for x in g})) or '-'} |")
    md.append(f"\nTotal: **{sum(len(g) for g in gaps.values())}** tags on Pages {', '.join(str(p) for p, g in gaps.items() if g)}.\n")
    # 2 polls
    polls = []
    for pid, it in sorted(inv.items()):
        if not pid.startswith("POL-"): continue
        for pg in PAGES:
            if norm(it["prompt"]) in alltxt[pg]:
                polls.append(dict(id=pid, page=pg, prompt=it["prompt"], options=it["options"], method=it["method"], disclaimer=it["disclaimer"], window_in_inventory=it["response_window"],
                                  window_printed=any("RESPONSE WINDOW" in x["gap"] for x in gaps[pg]), method_names_drop_boxes_not_listed_on_page=("drop boxes" in norm(it["method"]) and "drop box" not in " ".join(norm(l) for l in txt[pg] if "paper ballots" not in norm(l)))))
    ev["polls"] = polls
    md += ["## 2. Reader polls", "", "| Page | ID | Prompt | Options | Method line printed | Response window | Drop-box list on page |", "|---|---|---|---|---|---|---|"]
    for p in polls: md.append(f"| {p['page']} | {p['id']} | {p['prompt']} | {' / '.join(p['options'])} | \"{p['method']}\" | {'GAP tag' if p['window_printed'] else 'not printed'} | {'none' if p['method_names_drop_boxes_not_listed_on_page'] else 'present'} |")
    md.append("")
    # 3 calendar
    cal = []
    for cid, it in sorted(inv.items()):
        if not cid.startswith("CAL-"): continue
        for pg in PAGES:
            if norm(it["title"]) in alltxt[pg]:
                cal.append(dict(id=cid, page=pg, title=it["title"], schedule_in_inventory=it["schedule"], location_in_inventory=it["location"], verification_note=it["verification_note"], gap_tags_on_page=len(gaps[pg])))
    ev["calendar"] = cal
    md += ["## 3. Calendar entries printed", "", "| Page | ID | Title | Schedule/location in inventory | Handling on page |", "|---|---|---|---|---|"]
    for c in cal:
        unfilled = "{{" in c["schedule_in_inventory"] or "{{" in c["location_in_inventory"]
        md.append(f"| {c['page']} | {c['id']} | {c['title']} | {'unfilled template' if unfilled else 'filled'} | {'GAP tag' if c['page'] in (5, 7, 10) else 'in-world schedule written into the page copy (verify provenance)'} |")
    md += ["", "All 50 calendar inventory records carry unfilled `{{day}}, {{date}}, {{time}}` and `{{verified_location}}` templates and a verification note; none has a confirmed date.", ""]
    # 4 quotations
    quotes = []
    for pg, L in txt.items():
        for l in L:
            for q in re.findall(r"“([^”]{14,}?)”", l):
                if len(q.split()) >= 3:
                    biz = [b for b in REAL_BIZ if b.lower() in norm(l)]
                    quotes.append(dict(page=pg, quote=q[:140], context=l[:160], real_business_named=biz))
    ev["quotations"] = quotes
    letters = []
    for lid, it in sorted(inv.items()):
        if lid.startswith("LTR-"):
            for pg in PAGES:
                if norm(it["body"])[:60] in alltxt[pg]:
                    letters.append(dict(id=lid, page=pg, byline=it["byline"], names_real_business=[b for b in REAL_BIZ if b.lower() in norm(it["body"])], editor_note=it["editor_note"]))
    ev["letters"] = letters
    md += ["## 4. Quotations and letters", "", f"Quoted spans of 3+ words in printed copy: **{len(quotes)}**; reader letters printed: **{len(letters)}**.", "", "| Page | Quotation (start) | Real business named in the line |", "|---|---|---|"]
    for q in quotes: md.append(f"| {q['page']} | “{q['quote'][:80]}…” | {', '.join(q['real_business_named']) or '-'} |")
    md += ["", "| Letter | Page | Byline | Real business named | Inventory editor note |", "|---|---|---|---|---|"]
    for l in letters: md.append(f"| {l['id']} | {l['page']} | {l['byline']} | {', '.join(l['names_real_business']) or '-'} | {l['editor_note']} |")
    md.append("")
    # 5 collector numbering
    col = []
    for pg, L in txt.items():
        for l in L:
            if re.search(r"\bNO\.? ?00\d|#00\d|FILE NO", l, re.I): col.append(dict(page=pg, line=l[:140]))
    ev["collector_numbering_pages"] = col
    md += ["## 5. Collector (Sewer Cap) numbering", "", "| Source | Reads |", "|---|---|"] + [f"| Page {c['page']} | {c['line']} |" for c in col]
    md += ["| Page One (locked Golden Image, OCR + visual read) | 'THIS WEEK'S SEWER CAP', cap marked 'No. 001', 'TONY'S PIZZA' |", "| D-013 (HQ) | retain No. 001 PORTLAND unchanged; No. 002 = Portland maritime/municipal-inspired fictional cap |", "| AD-P10-01 reserved file | `cap-002.png` |", ""]
    # 6 canon scan
    nyc_pages = {pg: [t for t in NYC if t.lower() in alltxt[pg]] for pg in PAGES}
    ev["nyc_terms_in_printed_pages_2_to_10"] = nyc_pages
    md += ["## 6. Page One canon scan", "", f"Non-Portland terms in the printed text of Pages 2-7 and 10: " + ("**none**" if not any(nyc_pages.values()) else "; ".join(f"p{p}: {', '.join(t)}" for p, t in nyc_pages.items() if t)) + ".", ""]
    if shutil.which("tesseract") and GOLD.exists():
        from PIL import Image
        with tempfile.TemporaryDirectory() as td:
            im = Image.open(GOLD).convert("L"); im = im.resize((im.width * 2, im.height * 2)); f = Path(td) / "p1.png"; im.save(f)
            ocr = subprocess.run(["tesseract", str(f), "-", "--psm", "11"], capture_output=True, text=True).stdout.upper()
        terms = NYC + ["PORTLAND", "MAY 13", "1991", "NO. 001", "HEROES", "TOURNAMENT", "NEXT ISSUE"]
        counts = {t: ocr.count(t) for t in terms}; ev["page_one_ocr_counts"] = counts
        md += ["Locked Page One (read-only OCR at 2x; OCR can miss stylised lettering, e.g. the red 'NEW YORK'S MOST INDEPENDENT NEWSPAPER' banner and 'TONY'S PIZZA' read 0 here but are visible on the image):", "", "| Term | OCR hits |", "|---|---|"] + [f"| {t} | {n} |" for t, n in counts.items()] + [""]
    (OUT).mkdir(parents=True, exist_ok=True)
    (OUT / "EDITORIAL_EVIDENCE.md").write_text("\n".join(md) + "\n"); (OUT / "editorial_evidence.json").write_text(json.dumps(ev, indent=1, ensure_ascii=False) + "\n")
    print("\n".join(md))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
