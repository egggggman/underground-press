#!/usr/bin/env python3
"""UP-019: build seven independent Art Desk commission briefs (AD-P01-01, 03, 05, 06, 07, 09, 10) under
issues/issue_001/art-desk/briefs-up019/<ID>/ with BRIEF.md, a page-context preview with the slot outlined, the current stand-in crop and manifest.json.
Never generates artwork. Run after the pages are rebuilt.   python tools/build_art_briefs_up019.py"""
import hashlib, json, re, sys
from pathlib import Path
from PIL import Image, ImageDraw

ROOT = Path(__file__).resolve().parents[1]
AD = ROOT / "issues/issue_001/art-desk"; OUT = AD / "briefs-up019"; PROD = ROOT / "issues/issue_001/production"
sys.path.insert(0, str(ROOT / "templates/newspaper-pages")); sys.path.insert(0, str(ROOT / "tools"))
import art_replacement_intake as AI
import up018 as U
import press_pages as PP
import press_pages_5_10 as Q
import press_page1_v002 as V2

PAGE_PNG = {1: PROD / "page-1-portland/v002/issue_001_page_1_portland_candidate_v002.png", 3: PROD / "pages-2-3/issue_001_page_3_neighborhood_watch.png",
            5: PROD / "pages-5-10/_generated/issue_001_page_5_arts_music_entertainment.png", 6: PROD / "pages-5-10/_generated/issue_001_page_6_business_neighborhood_life.png",
            7: PROD / "pages-5-10/_generated/issue_001_page_7_community_classifieds.png", 9: PROD / "puzzle-dojo/styled-v1/_generated/issue_001_page_9_puzzle_dojo_styled.png",
            10: PROD / "pages-5-10/_generated/issue_001_page_10_back_page.png"}

def old(n, sec):
    t = (AD / f"packets/AD-{n}.md").read_text(encoding="utf-8")
    m = re.search(rf"## {re.escape(sec)}\n(.*?)(?=\n## |\Z)", t, re.S); return m.group(1).strip()

HOUSE = old("P06-01", "House style (read first; this packet is self-contained)")
VT = AD / "packets"
bsp2 = Q.BSP["BSP-002"]; ltr10 = Q.LTR["LTR-010"]; a = U.ARTS; p10 = U.P10

C = {  # id -> dict(title, copy, brief, details, prohibit, extra)
"AD-P01-01": dict(title="Quick Steps at the Waterfront Door (Portland Front Page lead art)", file_note="Portland Front Page CANDIDATE v002 only; the locked Golden Image is never edited.",
  copy="Headline: QUICK STEPS AT THE WATERFRONT DOOR. Dek: " + V2.DEK + " Story (accepted Page 2 / Page 3 wording): " + " ".join(t for _, t in V2.STORY) + " Pull quote: " + V2.PULL[1] + " Caption beside the art: " + V2.CAPTION,
  brief="A night-and-fog view of a locked waterfront service door under a single hanging lamp. Soft, overlapping, indistinct shadows near the door suggest that someone was there without telling the viewer who or how many: NO countable figures, NO faces, no costume or insignia, no group identity. Optional discoverable details that support the copy: a bent rear latch, a dark cloth strip caught on a screw, and three muddy marks on the step (marks, not people). Low white fog, damp cobbles, a ferry-horn mood. Calm lower 12 percent for the caption.",
  details=["locked waterfront service door", "one hanging lamp (warm mustard glow)", "low harbor fog", "indistinct shadows whose number cannot be counted", "optional: bent latch, three muddy marks, dark cloth strip"],
  prohibit=["any readable text, numbers or logos", "any face or identifiable person", "a countable or confirmed number of figures", "any depiction of the Foot Clan or any rumour as fact", "weapons, blood or injury", "New York or real-business signage", "copying the Golden Image composition"],
  stand_in="Vector stand-in in press_page1_v002.py (fog, door, lamp, blurred shadows). Replace only by approved art."),
"AD-P03-01": dict(title="Three Corridors, No Single Story (Page 3 hero)", file_note="", copy=old("P03-01", "Associated editorial content"), brief=old("P03-01", "Brief"),
  details=["three linked vignettes: waterfront door with bent latch and three muddy marks; green-lamp stairwell with an unreadable number of silhouettes; delivery turn with dark cloth on a screw", "red string/tape/chalk line linking the vignettes", "calm lower 22 percent for the caption strip"],
  prohibit=["faces or identification", "a confirmed number of figures", "violence, weapons or injury", "readable text", "the Foot Clan stated as fact"], stand_in="Current Page 3 stand-in hero (see existing_stand_in.jpg)."),
"AD-P05-01": dict(title="Closing Time, Together (Page 5 hero)", file_note="",
  copy="Headline: " + a["headline"] + ". Dek: " + a["dek"] + " Article (accepted): " + " ".join(a["paragraphs"]) + " Listing: CAL-050 " + U.CAL["CAL-050"]["when"] + ", " + U.CAL["CAL-050"]["where"] + ".",
  brief="The green-lamp community room at closing time, as the article tells it: lamps turned low, neighbors of several ages sharing one slow closing chorus, an accordion player near the stairwell, children given the high part, coats still on until the second chorus, the door held open to the long ramp so the last note can drift out into the fog. A cardboard-mug 'microphone' or a spoon is fine. Fog and lamp-glow at the doorway; deep green ground with warm lamp light. Characters original and slightly caricatured in the paper's comic idiom; no recognisable musicians, no band-specific instruments, no lyrics or readable posters. Keep the top-right free for a small badge set in the page.",
  details=["green lamp(s) turned low", "accordion player beside a stairwell", "children singing the high part", "coats still on", "open door onto a long ramp with fog", "press drop workbench with posted courtesy rules (no readable words)"],
  prohibit=["readable text or lyrics", "real musicians, venues or bands", "a real date, clock numerals or schedule", "photographic texture"], stand_in="Current vinyl/cassette/microphone vector stand-in (music_scene)."),
"AD-P06-01": dict(title="Wrapped for the Walk Home (Page 6 hero)", file_note="",
  copy="Feature (accepted, fictional business Harbor Wrap & Roll): " + bsp2["body"] + " Reader quote beside it: “" + Q.sentences(ltr10["body"])[0] + "” — " + ltr10["byline"] + " (fictional in-world letter).",
  brief="The counter at Harbor Wrap & Roll, a fictional neighborhood sandwich shop, at lunch: capable hands (hands and forearms only, aprons, no portrait faces) pressing the last fold of white butcher paper around an Italian sandwich with visibly careful layers, a bell and a deli scale in view, paper-wrapped sandwiches lined up for the walk home, a customer's hand reaching across, and one wrapped sandwich waiting on a stool as if for a meeting that has not started. Warm cream and red with green accents, strong diagonal counter edge, tactile paper folds. Any shop signage is abstract (blank shapes); the name is set in the page, not in the art.",
  details=["white butcher paper fold in progress", "Italian sandwich with visible layers", "bell and deli scale", "lined-up wrapped sandwiches", "hands and forearms only"],
  prohibit=["any real business, owner, family or logo (the real Quality Shop must not be depicted or implied)", "readable signage or text", "portrait faces", "price boards"], stand_in="Current generic sandwich-counter vector stand-in (shop_scene)."),
"AD-P07-01": dict(title="In Defense of the Bulletin Board (Page 7 hero)", file_note="", copy=old("P07-01", "Associated editorial content"), brief=old("P07-01", "Brief"),
  details=["layered flyers, index cards, tear-off tabs, thumbtacks", "six equally weighted card areas (help wanted, lost/found, free, wanted, services, community) as colour bands only", "one fresh card pinned square on top", "optional small beak/feather clip nod to the Seagullotine", "quiet right 18 percent for a pull-quote"],
  prohibit=["readable words, numbers, phone numbers or addresses", "real notices or brands"], stand_in="Current classifieds-board vector stand-in (classifieds_board)."),
"AD-P09-01": dict(title="The Seagullotine (Page 9 canonical correction)", file_note="Correction of the approved source raster; Page 9 puzzle geometry is protected.", copy=old("P09-01", "Associated editorial content"), brief=old("P09-01", "Brief"),
  details=["preserve composition and character identity", "replace only the unsupported New York signage as specified", "deliver as a NEW file beside the original"],
  prohibit=["regenerating or restyling the panel", "changing the seagull, hat, tie, pencil, crossword, lamp, mug, desk plate, title block, quote, badge, credit or borders", "touching puzzle grids, clues or solving elements"], stand_in="Existing approved source raster (the thing to be corrected)."),
"AD-P10-01": dict(title="Portland Harbor No. 002 (Page 10 collectible)", file_note="",
  copy="Collector's File (proposed polish, pending editorial review): " + p10["file_head"] + " " + " ".join(p10["file_text"]) + " " + p10["distinction"] + " Field Notes: " + " ".join(f"{h}. {t}" for h, t in p10["feature"]),
  brief="Design the second cast-iron cap: Portland Harbor, No. 002, same format and collectible logic as No. 001 (round cap seen straight on, usable cut-out, hub marked UP) but a distinct maritime/municipal pattern family. The harbor motif is fixed by the approved direction: a rope-knot border that never quite ties, a bell buoy riding the swell, one gull on the rim, the number 002 stamped, and a faint lamp-glow nod to the green lamp of No. 001. Dominant colour deep harbor blue-green with rust and mustard highlights, different from 001's green/gold. Cast lettering limited to NO. 002 and PORTLAND HARBOR. Strong cut-out edge, 6 px cast-iron bevel, subtle rust, no photographic texture. Deliver the cap as a transparent PNG and flat inside the 289 x 303 pt collector frame.",
  details=p10["required_art_details"], prohibit=["any claim or imitation of a real Portland utility cover or municipal marking", "readable text beyond NO. 002 and PORTLAND HARBOR", "a release date, price or next-issue promise", "changing Portland No. 001 (Page 9)"], stand_in="Labelled dashed placeholder (PORTLAND HARBOR / ARTWORK PENDING); no art generated."),
}

def stats(s):
    x, y, w, h = s["slot_pt"]; px = s["target_px"]
    return dict(pt=f"{x:g}, {y:g}, {w:g} x {h:g}", px=f"{px[0]} x {px[1]}", aspect=f"{w/h:.3f}:1 ({w:g}:{h:g})", dpi=round(px[0] / (w / 72)))

def main():
    OUT.mkdir(exist_ok=True); man = {}
    slots = {s["id"]: s for s in AI.SLOTS}
    for cid, d in C.items():
        s = slots[cid]; st = stats(s); k = None; folder = OUT / cid; folder.mkdir(exist_ok=True)
        im = Image.open(PAGE_PNG[s["page"]]).convert("RGB"); k = im.size[0] / 792
        x, y, w, h = s["slot_pt"]
        box = (int(x * k), int(y * k), int((x + w) * k), int((y + h) * k))
        im.crop(box).save(folder / "existing_stand_in.jpg", quality=90)
        ctx = im.copy(); dr = ImageDraw.Draw(ctx); dr.rectangle(box, outline=(220, 0, 0), width=9); ctx.resize((im.size[0] // 3, im.size[1] // 3)).save(folder / f"context_page_{s['page']}_slot_outlined.jpg", quality=86)
        safe = 24; ph = {"AD-P09-01": "exact (replaces the existing raster 1:1)", "AD-P10-01": "alpha (transparent cap disc inside the collector frame)"}.get(cid, "slot (clipped to the rectangle)")
        md = f"""# Art Desk commission {cid}: {d['title']}

Status: ISSUE 001 COMMISSION BRIEF (UP-019). Nothing is commissioned, delivered or approved by this document. The newsroom does not generate or substitute final artwork; the Art Desk owns it.
{('Scope note: ' + d['file_note']) if d['file_note'] else ''}

## 1. Exact placement
- Page {s['page']}; slot x, y, w x h = {st['pt']} pt (page 792 x 1224 pt = 11 x 17 in).
- Target pixels: **{st['px']}** ({st['dpi']} dpi at placement size). Aspect ratio **{st['aspect']}**.
- Mode: {ph}. Crop constraints: keep all important detail {safe} px inside every edge; deliver at the exact pixel size; add no bleed, frame, paper texture, vignette, grain or ink dropout (the newsroom applies one press treatment to the whole issue afterwards). Seam: {s['seam']}. {s['note']}
- Placement is object-fit cover in the page, so anything outside the safe area may be clipped.

## 2. Current artwork or stand-in
{d['stand_in']} See `existing_stand_in.jpg` (crop of the current page) and `context_page_{s['page']}_slot_outlined.jpg` (page-context preview, slot outlined in red). These show the slot only; they are not art to trace.

## 3. Accepted article / page copy this art illustrates
{d['copy']}

## 4. Brief
{d['brief']}

## 5. Required visual and canonical details
""" + "\n".join(f"- {t}" for t in d["details"]) + f"""

## 6. Prohibited changes and content
""" + "\n".join(f"- {t}" for t in d["prohibit"]) + f"""
- Never alter approved advertisements, the Golden Image, Page 8-9 puzzle geometry or any approved art outside this slot.
- No New York, Manhattan or Canal Street material; no real businesses, bands, people or trademarks; no rumour depicted as confirmed fact.

## 7. Versioned intake path and approval
- Deliver to `issues/issue_001/art-desk/replacements/{cid}/vNNN/{s['file']}` (v001, v002, ...; earlier versions are never overwritten) with `vNNN/note.md` giving source, tool, date and author, and a one-paragraph list of deliberate choices and assumptions.
- Approval is art-only and checksum-bound: `vNNN/approval.json` must carry commission, version, file, sha256 (matching the delivered file), art_approved true, scope "art-only", approved_by, approved_on. It never implies press-treatment, print or publication approval. A changed file makes the approval stale.
- Gate: identity, dimensions, checksum, source retention, then art-only approval, then wiring on a separate versioned change, then validators and an actual-size proof. Check status with `python tools/art_replacement_intake.py`.

## 8. House style (this brief is self-contained)
{HOUSE}
"""
        (folder / "BRIEF.md").write_text(md, encoding="utf-8")
        man[cid] = {f.name: hashlib.sha256(f.read_bytes()).hexdigest() for f in sorted(folder.iterdir())}
    (OUT / "README.md").write_text("# Art Desk briefs (UP-019)\n\nSeven independent, self-contained commission briefs. Each folder holds BRIEF.md, a page-context preview with the slot outlined and the current stand-in crop. AD-P02-01 (fog) is approved art-only and is not an outstanding commission. Nothing here is approved art. `python tools/build_art_briefs_up019.py` regenerates them.\n\nOrder suggestion: AD-P09-01, AD-P10-01, AD-P07-01, AD-P03-01, AD-P05-01, AD-P06-01, AD-P01-01.\n", encoding="utf-8")
    (OUT / "manifest.json").write_text(json.dumps(man, indent=1) + "\n"); print("briefs:", ", ".join(man))

main()
