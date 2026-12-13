#!/usr/bin/env python3
"""UP-016/UP-017: Art Desk replacement intake for the SEVEN outstanding (UP-019: AD-P01-01, 03, 05, 06, 07, 09, 10; AD-P02-01 fog art is approved art-only) artwork deliverables. Never wires art into a page and never generates art.

Usage: art_replacement_intake.py [--init]
  --init   creates MISSING scaffolds only (replacements/<ID>/README.md, placement.json, v001/.gitkeep); existing scaffolds are never rewritten.
  always   rewrites replacements/STATUS.md.

Versioned intake: candidates live in replacements/<ID>/vNNN/<file> with vNNN/note.md. The highest vNNN holding the reserved file is the
current candidate; older versions stay untouched. Independent approval: vNNN/approval.json approves THE ART ALONE (scope "art-only") and is
bound to the candidate by SHA-256; it never implies press treatment, print or publication approval (those are separate gates).
Gate (INTEGRATION_UP014.md): identity, dimensions, checksum, source retention -> editor approval of art alone -> wiring on a separate
versioned branch -> validators + actual-size proof. See issues/issue_001/art-desk/INTEGRATION_UP017.md."""
import hashlib, json, re, sys
from pathlib import Path
from PIL import Image

ROOT = Path(__file__).resolve().parents[1]; AD = ROOT / "issues/issue_001/art-desk"; RP = AD / "replacements"
SLOTS = [
    dict(id="AD-P01-01", page=1, seam="lead art slot in templates/newspaper-pages/press_page1_v002.py (Portland Front Page CANDIDATE v002; NOT the locked Golden Image)", slot_pt=(238, 430, 324, 226), file="art.png", target_px=(1350, 942), mode="slot",
         note="Aspect 324:226 (1.434). Candidate Front Page only; the locked Golden Image is never touched. Quick Steps at the Waterfront Door: no countable figures, no faces, no identity."),
    dict(id="AD-P02-01", page=2, seam="Page 2 lead illustration (artwrap) in templates/newspaper-pages/press_pages.py", slot_pt=(14, 278, 468, 296), file="art.png", target_px=(1950, 1233), mode="slot",
         note="Production placement (UP-016C baseline), object-fit cover, currently scaled 1.07 at 50% 46%. Caption line at y=580 and Weather Desk rail at x=494 must stay clear. Standalone source recovered: see placement.json recovered_source.",
         recovered_source=dict(path="issues/issue_001/assets/art-style-studies/city-beat-fog-lead-study-v1.png", sha256="0b9c9fd7d9065b4c6154752b3814284d3741481ce0b64d0b3977af46d45f8b32", px=(1536, 1024),
                               first_committed="f891104 (egggggman, 2026-08-08, 'Prototype Issue 001 art style lock')", status="recovered; never approved as final art; author/tool/date unrecorded")),
    dict(id="AD-P03-01", page=3, seam="Page 3 hero in templates/newspaper-pages/press_pages.py", slot_pt=(14, 278, 470, 300), file="art.png", target_px=(1958, 1250), mode="slot", note="Clip to the slot rectangle; keep key detail 24 px inside the edges; caption/overlay clearances per packet."),
    dict(id="AD-P05-01", page=5, seam="music_scene in templates/newspaper-pages/press_pages_5_10.py", slot_pt=(14, 262, 470, 300), file="art.png", target_px=(1958, 1250), mode="slot", note="Clip to the slot rectangle; no bleed."),
    dict(id="AD-P06-01", page=6, seam="shop_scene in templates/newspaper-pages/press_pages_5_10.py", slot_pt=(14, 262, 470, 300), file="art.png", target_px=(1958, 1250), mode="slot", note="Generic sandwich counter: no Shamos attribution, family portraits, real signage or logo (policy items 4 and 6)."),
    dict(id="AD-P07-01", page=7, seam="classifieds_board in templates/newspaper-pages/press_pages_5_10.py", slot_pt=(14, 262, 470, 300), file="art.png", target_px=(1958, 1250), mode="slot", note="Clip to the slot rectangle."),
    dict(id="AD-P09-01", page=9, seam="seagullotine-panel.svg via templates/puzzle-dojo/styled-v1/build_html.py", slot_pt=(22, 676, 476, 248), file="source_raster.png", target_px=(1536, 1024), mode="exact", note="Edit the 1536x1024 source at native geometry; the panel clips it; do not distort aspect. Corrections per D-013: three NYC signs, fictional Portland utility-tunnel map, keep 'Mystery Chamber'. Preserve composition and character identity."),
    dict(id="AD-P10-01", page=10, seam="collector frame in templates/newspaper-pages/press_pages_5_10.py", slot_pt=(19.5, 283.5, 289, 303), file="cap-002.png", target_px=(1204, 1262), mode="alpha", note="Continuous No. 002 PORTLAND; transparent cut-out cap about 215 pt inside the frame; fictional maritime/municipal-inspired; No. 001 unchanged; frame text unchanged. NUMBERING UNDER HQ REVIEW: see production/up-017 EDITORIAL_REVIEW ER-12."),
]
EXISTING = {"AD-P01-01": "p01_00", "AD-P02-01": "p02_00", "AD-P03-01": "p03_00", "AD-P05-01": "p05_00", "AD-P06-01": "p06_00", "AD-P07-01": "p07_00", "AD-P09-01": "p09_05", "AD-P10-01": "p10_00"}   # reference crops in packets/
APPROVAL_KEYS = ("commission", "version", "file", "sha256", "art_approved", "scope", "approved_by", "approved_on")


def sha(p): return hashlib.sha256(p.read_bytes()).hexdigest()


def rel(p):
    try: return str(p.relative_to(ROOT))
    except ValueError: return str(p)


def versions(s):
    d = RP / s["id"]
    return sorted((v for v in d.glob("v[0-9][0-9][0-9]") if v.is_dir()), key=lambda p: p.name) if d.exists() else []


def approval(s, vdir, f, digest):
    a = vdir / "approval.json"
    if not a.exists(): return "art approval: none"
    try: j = json.loads(a.read_text())
    except Exception as e: return f"APPROVAL INVALID: unreadable ({e})"
    miss = [k for k in APPROVAL_KEYS if k not in j]
    if miss: return f"APPROVAL INVALID: missing {', '.join(miss)}"
    bad = []
    if j["commission"] != s["id"]: bad.append("commission mismatch")
    if j["version"] != vdir.name: bad.append("version mismatch")
    if j["file"] != f.name: bad.append("file mismatch")
    if j["sha256"] != digest: bad.append("SHA-256 does not match the candidate (stale approval)")
    if j["art_approved"] is not True: bad.append("art_approved is not true")
    if j["scope"] != "art-only": bad.append('scope must be "art-only"')
    if any(j.get(k) for k in ("print_approved", "publication_approved", "press_treatment_approved")): bad.append("approval must not carry press/print/publication approval; those are separate gates")
    # approved_on is HQ's original approval date. Where HQ's record gives none, it is "UNVERIFIED" and recorded_on must
    # carry the date Production recorded the relayed acceptance (never presented as the approval date).
    date_ok = re.match(r"\d{4}-\d{2}-\d{2}", str(j["approved_on"])) or (
        j["approved_on"] == "UNVERIFIED" and re.match(r"\d{4}-\d{2}-\d{2}", str(j.get("recorded_on", ""))))
    if not str(j["approved_by"]).strip() or not date_ok: bad.append("approver/date missing")
    return "APPROVAL INVALID: " + "; ".join(bad) if bad else "ART APPROVED (art only; not wired; press treatment, print and publication NOT approved)"


def check(s):
    vs = [v for v in versions(s) if (v / s["file"]).exists()]
    if not vs: return dict(state="AWAITING ART", detail=f"not received: {rel(RP / s['id'] / 'v001' / s['file'])}")
    vdir = vs[-1]; f = vdir / s["file"]
    try: im = Image.open(f); im.load()
    except Exception as e: return dict(state="REJECT", detail=f"{vdir.name}: not a readable image: {e}")
    w, h = im.size; tw, th = s["target_px"]; probs = []
    if s["mode"] == "exact" and (w, h) != (tw, th): probs.append(f"must be exactly {tw}x{th}, got {w}x{h}")
    if s["mode"] != "exact":
        if abs(w / h - tw / th) / (tw / th) > 0.01: probs.append(f"aspect {w/h:.3f} differs from {tw/th:.3f} by >1%")
        if w < 0.95 * tw or h < 0.95 * th: probs.append(f"below target resolution {tw}x{th}")
    if s["mode"] == "alpha" and "A" not in im.getbands(): probs.append("cap must have an alpha channel (transparent cut-out)")
    if f.suffix.lower() != ".png": probs.append("must be PNG")
    if not (vdir / "note.md").exists(): probs.append("note.md (source, tool, date, author) missing")
    digest = sha(f); appr = approval(s, vdir, f, digest)
    state = f"{vdir.name} CANDIDATE: fails intake" if probs else f"{vdir.name} CANDIDATE: passes intake (NOT approved)"
    if not probs and appr.startswith("ART APPROVED"): state = f"{vdir.name} CANDIDATE: ART APPROVED (art only)"
    if appr.startswith("APPROVAL INVALID"): state = f"{vdir.name} CANDIDATE: {appr}"
    return dict(state=state, detail="; ".join(probs) or "dimensions/format OK", approval=appr, px=[w, h], sha256=digest, bytes=f.stat().st_size, versions=len(vs))


def recovered(s):
    r = s.get("recovered_source")
    if not r: return None
    f = ROOT / r["path"]
    ok = f.exists() and sha(f) == r["sha256"]
    ap = RP / s["id"] / "source_approval.json"      # UP-018: art-only approval bound to the recovered source checksum
    state = r["status"]
    if ap.exists():
        a = json.loads(ap.read_text())
        good = (ok and a.get("sha256") == r["sha256"] and a.get("art_approved") is True and a.get("scope") == "art-only"
                and not any(a.get(k) for k in ("press_approved", "print_approved", "publication_approved")))
        state = ("ART-ONLY APPROVED by " + a.get("approved_by", "?") + " on " + a.get("approved_on", "?") + "; authorship/tool/date UNKNOWN; print suitability subject to physical proof") if good else "SOURCE APPROVAL INVALID"
    return f"{s['id']} | `{r['path']}` | {r['px'][0]}x{r['px'][1]} | `{r['sha256'][:16]}…` | {'SHA-256 verified' if ok else 'MISSING OR CHANGED'} | {r['first_committed']} | {state}"


def main():
    init = "--init" in sys.argv; rows = []
    for s in SLOTS:
        d = RP / s["id"] / "v001"
        if init and not (d.parent / "placement.json").exists():
            d.mkdir(parents=True, exist_ok=True)
            pj = dict(commission=s["id"], page=s["page"], seam=s["seam"], slot_pt=dict(zip("xywh", s["slot_pt"])), reserved_file=f"replacements/{s['id']}/v001/{s['file']}", target_px=list(s["target_px"]), intake_mode=s["mode"], clipping=s["note"],
                      packet=f"issues/issue_001/art-desk/packets/{s['id']}.md", existing_art_reference=f"issues/issue_001/art-desk/packets/{EXISTING[s['id']]}.existing.jpg", status="awaiting approved art; do not generate or substitute",
                      required_with_candidate=["note.md with source, tool, date, author", "SHA-256", "editor approval of the art alone (separate from press treatment)"])
            if s.get("recovered_source"): pj["recovered_source"] = {**s["recovered_source"], "px": list(s["recovered_source"]["px"])}
            (d.parent / "placement.json").write_text(json.dumps(pj, indent=1) + "\n")
            (d.parent / "README.md").write_text(f"# {s['id']}: slot reserved on Page {s['page']}\n\nPlace the approved candidate at `v001/{s['file']}` with a `v001/note.md` (source, tool, date, author). Later versions go in `v002/`, `v003/` and so on; never overwrite an earlier version. Spec: `placement.json`. Art approval is a separate `approval.json` bound to the file's SHA-256 (template: `../APPROVAL_TEMPLATE.json`). Nothing here is wired into any page until the integration gate in `../../INTEGRATION_UP014.md` and `../../INTEGRATION_UP017.md` is passed; never overwrite source masters or earlier proofs. Review proxies must not be substituted for production art.\n\n{s['note']}\n")
            (d / ".gitkeep").touch()
        rows.append((s, check(s)))
    L = ["# Art Desk replacement intake status (UP-017, UP-019)", "", "Seven outstanding deliverables (AD-P01-01, 03, 05, 06, 07, 09, 10); AD-P02-01 is the approved fog art (art-only, subject to physical print testing; see Recovered source assets). Slots are prepared; no art was generated here. AD-P01-01 v001 is art-approved and wired ONLY into the separate Front Page candidate v003; every other slot awaits art and nothing is wired into any authoritative page. A state of 'ART APPROVED' would mean the art alone: press treatment, print and publication are separate gates.", "",
         "| Commission | Page | Slot pt (x,y,w,h) | Reserved file | Target px | State | Detail |", "|---|---|---|---|---|---|---|"]
    for s, r in rows: L.append(f"| {s['id']} | {s['page']} | {','.join(str(v) for v in s['slot_pt'])} | replacements/{s['id']}/v001/{s['file']} | {s['target_px'][0]}x{s['target_px'][1]} | {r['state']} | {r['detail']} |")
    rec = [x for x in (recovered(s) for s in SLOTS) if x]
    if rec: L += ["", "## Recovered source assets", "", "| Commission | Path | Pixels | SHA-256 | Check | Provenance | Status |", "|---|---|---|---|---|---|---|"] + [f"| {x} |" for x in rec]
    (RP / "STATUS.md").write_text("\n".join(L) + "\n"); print("\n".join(L))
    return 0


if __name__ == "__main__":
    RP.mkdir(exist_ok=True); raise SystemExit(main())
