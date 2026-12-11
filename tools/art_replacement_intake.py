#!/usr/bin/env python3
"""UP-016: Art Desk replacement intake. Prepares/validates the six reserved slots; never wires art into a page and never generates art.
Usage: art_replacement_intake.py [--init]   (--init writes replacements/<ID>/README.md + placement.json scaffolds; always writes STATUS.md)
Gate (INTEGRATION_UP014.md): identity, dimensions, checksum, source retention -> editor approval of art alone -> wiring on a separate versioned branch -> validators + actual-size proof."""
import hashlib, json, sys
from pathlib import Path
from PIL import Image

ROOT = Path(__file__).resolve().parents[1]; AD = ROOT / "issues/issue_001/art-desk"; RP = AD / "replacements"
SLOTS = [
    dict(id="AD-P03-01", page=3, seam="Page 3 hero in templates/newspaper-pages/press_pages.py", slot_pt=(14, 278, 470, 300), file="art.png", target_px=(1958, 1250), mode="slot", note="Clip to the slot rectangle; keep key detail 24 px inside the edges; caption/overlay clearances per packet."),
    dict(id="AD-P05-01", page=5, seam="music_scene in templates/newspaper-pages/press_pages_5_10.py", slot_pt=(14, 262, 470, 300), file="art.png", target_px=(1958, 1250), mode="slot", note="Clip to the slot rectangle; no bleed."),
    dict(id="AD-P06-01", page=6, seam="shop_scene in templates/newspaper-pages/press_pages_5_10.py", slot_pt=(14, 262, 470, 300), file="art.png", target_px=(1958, 1250), mode="slot", note="Generic sandwich counter: no Shamos attribution, family portraits, real signage or logo (policy items 4 and 6)."),
    dict(id="AD-P07-01", page=7, seam="classifieds_board in templates/newspaper-pages/press_pages_5_10.py", slot_pt=(14, 262, 470, 300), file="art.png", target_px=(1958, 1250), mode="slot", note="Clip to the slot rectangle."),
    dict(id="AD-P09-01", page=9, seam="seagullotine-panel.svg via templates/puzzle-dojo/styled-v1/build_html.py", slot_pt=(22, 676, 476, 248), file="source_raster.png", target_px=(1536, 1024), mode="exact", note="Edit the 1536x1024 source at native geometry; the panel clips it; do not distort aspect. Corrections per D-013: three NYC signs, fictional Portland utility-tunnel map, keep 'Mystery Chamber'. Preserve composition and character identity."),
    dict(id="AD-P10-01", page=10, seam="collector frame in templates/newspaper-pages/press_pages_5_10.py", slot_pt=(19.5, 283.5, 289, 303), file="cap-002.png", target_px=(1204, 1262), mode="alpha", note="Continuous No. 002 PORTLAND; transparent cut-out cap about 215 pt inside the frame; fictional maritime/municipal-inspired; No. 001 unchanged; frame text unchanged."),
]


def sha(p): return hashlib.sha256(p.read_bytes()).hexdigest()


def check(s):
    f = RP / s["id"] / "v001" / s["file"]
    if not f.exists(): return dict(state="AWAITING ART", detail=f"not received: {f.relative_to(ROOT)}")
    try: im = Image.open(f); im.load()
    except Exception as e: return dict(state="REJECT", detail=f"not a readable image: {e}")
    w, h = im.size; tw, th = s["target_px"]; probs = []
    if s["mode"] == "exact" and (w, h) != (tw, th): probs.append(f"must be exactly {tw}x{th}, got {w}x{h}")
    if s["mode"] != "exact":
        if abs(w / h - tw / th) / (tw / th) > 0.01: probs.append(f"aspect {w/h:.3f} differs from {tw/th:.3f} by >1%")
        if w < 0.95 * tw or h < 0.95 * th: probs.append(f"below target resolution {tw}x{th}")
    if s["mode"] == "alpha" and "A" not in im.getbands(): probs.append("cap must have an alpha channel (transparent cut-out)")
    if f.suffix.lower() != ".png": probs.append("must be PNG")
    return dict(state="CANDIDATE RECEIVED: fails intake" if probs else "CANDIDATE RECEIVED: passes dimensional intake (NOT approved)", detail="; ".join(probs) or "dimensions/format OK", px=[w, h], sha256=sha(f), bytes=f.stat().st_size)


def main():
    init = "--init" in sys.argv; rows = []
    for s in SLOTS:
        d = RP / s["id"] / "v001"
        if init:
            d.mkdir(parents=True, exist_ok=True)
            pj = dict(commission=s["id"], page=s["page"], seam=s["seam"], slot_pt=dict(zip("xywh", s["slot_pt"])), reserved_file=f"replacements/{s['id']}/v001/{s['file']}", target_px=list(s["target_px"]), intake_mode=s["mode"], clipping=s["note"],
                      packet=f"issues/issue_001/art-desk/packets/{s['id']}.md", existing_art_reference=f"issues/issue_001/art-desk/packets/{s['id']}.existing.jpg", status="awaiting approved art; do not generate or substitute", required_with_candidate=["note.md with source, tool, date, author", "SHA-256", "editor approval of the art alone (separate from press treatment)"])
            (d.parent / "placement.json").write_text(json.dumps(pj, indent=1) + "\n")
            (d.parent / "README.md").write_text(f"# {s['id']}: slot reserved on Page {s['page']}\n\nPlace the approved candidate at `v001/{s['file']}` with a `v001/note.md` (source, tool, date, author). Spec: `placement.json`. Nothing here is wired into any page until the integration gate in `../../INTEGRATION_UP014.md` is passed; never overwrite source masters or earlier proofs. Review proxies must not be substituted for production art.\n\n{s['note']}\n")
            (d / ".gitkeep").touch()
        rows.append((s, check(s)))
    L = ["# Art Desk replacement intake status (UP-016)", "", "Slots are prepared; no replacement art has been received; nothing is wired into any page; no art was generated here.", "", "| Commission | Page | Slot pt (x,y,w,h) | Reserved file | Target px | State | Detail |", "|---|---|---|---|---|---|---|"]
    for s, r in rows: L.append(f"| {s['id']} | {s['page']} | {','.join(str(v) for v in s['slot_pt'])} | replacements/{s['id']}/v001/{s['file']} | {s['target_px'][0]}x{s['target_px'][1]} | {r['state']} | {r['detail']} |")
    (RP / "STATUS.md").write_text("\n".join(L) + "\n"); print("\n".join(L))


if __name__ == "__main__":
    RP.mkdir(exist_ok=True); main()
