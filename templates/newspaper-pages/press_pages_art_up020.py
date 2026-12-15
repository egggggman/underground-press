#!/usr/bin/env python3
"""Issue 001 Completion Sprint (2026-12-13), section B: art-integration CANDIDATES for Pages 3, 5, 6 and 7.

Each candidate is the current authoritative page builder output with ONE change: the vector stand-in in the Art Desk slot is
replaced by the Art Desk raster named in issues/issue_001/production/sprint-2026-12-13/ART_BINDINGS.json, placed in the
exact placement.json slot with the shared .artwrap frame (the Page 2 precedent). Nothing else on the page changes: copy,
captions, approved advertisements, polls and furniture are byte-identical in the HTML.

Binding rules (enforced at build time, refuses to build otherwise):
  * the art file's SHA-256 must equal the binding's sha256 (the intake-verified checksum);
  * if an approval.json exists beside the art it must be art-only, art_approved, and carry the same sha256;
  * a binding whose HQ acceptance directive text is not on file builds ONLY with --pending-acceptance, and its outputs
    are named *_PENDING_ACCEPTANCE so they can never be mistaken for accepted integrations.

Authoritative page masters (pages-2-3/, pages-5-10/) are NOT rewritten; candidates go to
issues/issue_001/production/sprint-2026-12-13/pages/. No press treatment, print or publication approval.

Historical isolation (HQ Windows Proof Defect 002 correction, 2026-12-15): these are the 2026-12-13 candidates, so they
are always built with the editorial copy of 2026-12-13 (build_historical()). The HQ 2026-12-14 layer that up018.py now
applies by default (calendar, copy edits, caption credits, classified overrides) is set aside for the duration of each
build and restored afterwards (historical_copy()). build() keeps reading the current layer: the 2026-12-14 production
candidates (build_candidate_hq20261214.py) are made from it. Before anything is written, every generated HTML is
checked against the SHA-256 recorded for it in render_environment.json; on any mismatch the build stops, reports it and
overwrites nothing. A file whose bytes already match is left untouched.

    python press_pages_art_up020.py [--html-only] [--pending-acceptance] [--with-baseline] [3 5 6 7]
"""
import contextlib
import hashlib
import json
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import press_pages as P
import press_pages_5_10 as Q
import press_props as pp
import press_props2 as p2
import up018 as U

ROOT = Path(__file__).resolve().parents[2]
SPRINT = P.PROD / "sprint-2026-12-13"
OUT = SPRINT / "pages"
GEN = OUT / "_generated"   # full-size PNG/PDF renders (git-ignored, like pages-5-10/_generated); HTML, fit and preview are tracked
BIND = json.loads((SPRINT / "ART_BINDINGS.json").read_text(encoding="utf-8"))
REL = "../" * 5            # from issues/issue_001/production/sprint-2026-12-13/pages/ to the repo root
AUTH = {"3": P.PROD / "pages-2-3/issue_001_page_3_neighborhood_watch.html",
        "5": P.PROD / "pages-5-10/issue_001_page_5_arts_music_entertainment.html",
        "6": P.PROD / "pages-5-10/issue_001_page_6_business_neighborhood_life.html",
        "7": P.PROD / "pages-5-10/issue_001_page_7_community_classifieds.html"}
NAMES = {"3": "issue_001_page_3_neighborhood_watch", "5": "issue_001_page_5_arts_music_entertainment",
         "6": "issue_001_page_6_business_neighborhood_life", "7": "issue_001_page_7_community_classifieds"}
SEAMS = {"3": (pp, "evidence_board"), "5": (p2, "music_scene"), "6": (p2, "shop_scene"), "7": (p2, "classifieds_board")}
RECORD = SPRINT / "render_environment.json"   # outputs_sha256: the authoritative checksums of the committed candidates


@contextlib.contextmanager
def historical_copy():
    """Build with the editorial copy of 2026-12-13, the pre-HQ-2026-12-14 state that up018.py keeps beside the new
    layer. Restores the current layer afterwards, even on error, so later builds in the same process are unaffected."""
    saved = (U.CAL, U.COPY_EDITS, U.CAPTION_CREDITS)
    base_cls = Q.inv("classifieds")
    saved_cls = {cid: Q.CLS[cid] for cid in U.CLS_OVERRIDES}
    U.CAL, U.COPY_EDITS, U.CAPTION_CREDITS = U.CAL_UP019, U.COPY_EDITS_UP019, {}
    for cid in saved_cls:
        Q.CLS[cid] = base_cls[cid]
    try:
        yield
    finally:
        U.CAL, U.COPY_EDITS, U.CAPTION_CREDITS = saved
        Q.CLS.update(saved_cls)


def recorded_sha256(path):
    """The SHA-256 recorded in render_environment.json for this candidate HTML, or None if none is recorded."""
    rec = json.loads(RECORD.read_text(encoding="utf-8")).get("outputs_sha256", {})
    try:
        key = path.resolve().relative_to(P.PROD.resolve()).as_posix()
    except ValueError:
        return None
    return rec.get(key)


def binding(page):
    b = next(x for x in BIND["bindings"] if str(x["page"]) == page)
    art = ROOT / b["file"]
    sha = hashlib.sha256(art.read_bytes()).hexdigest()
    if sha != b["sha256"]:
        raise SystemExit(f"{b['commission']}: art checksum {sha} != binding {b['sha256']}")
    ap = art.parent / "approval.json"
    if ap.exists():
        a = json.loads(ap.read_text())
        if not (a.get("art_approved") is True and a.get("scope") == "art-only" and a.get("sha256") == sha):
            raise SystemExit(f"{b['commission']}: approval.json does not approve this exact file (art-only)")
    return b, ap.exists()


def img(b):
    s = b["slot_pt"]
    return (f"<div class='abs artwrap' style='left:{s['x']}pt;top:{s['y']}pt;width:{s['w']}pt;height:{s['h']}pt' "
            f"data-art='{b['commission']}/{b['version']}' data-sha256='{b['sha256']}'>"
            f"<img src='{REL}{b['file']}' alt='{Q.e(b['alt'])}'></div>")


def build(page):
    b, approved = binding(page)
    mod, fn = SEAMS[page]
    s = b["slot_pt"]
    marker = f"@@ART-{page}@@"
    orig = getattr(mod, fn)
    setattr(mod, fn, lambda *a, **k: marker)
    Q.RELPATH = REL
    try:
        if page == "3":
            html = P.page3(P.parse_copy(P.PROD / "neighborhood-watch/COPY.md"))
            wrapper = f"<div class='abs' style='left:{s['x']}pt;top:{s['y']}pt;width:{s['w']}pt;height:{s['h']}pt'>{marker}</div>"
        else:
            html, _ = Q.PAGES[page]()
            wrapper = Q.at(s["x"], s["y"], s["w"], s["h"], "", marker)
    finally:
        setattr(mod, fn, orig)
        Q.RELPATH = "../../../../"
    assert html.count(wrapper) == 1, f"page {page}: art seam not found exactly once"
    return html.replace(wrapper, img(b)), b, approved


def build_historical(page):
    """The 2026-12-13 UP-020 candidate: build() with the editorial copy of 2026-12-13. build() itself reads the current
    layer, because the 2026-12-14 production candidates (build_candidate_hq20261214.py) are made from it."""
    with historical_copy():
        return build(page)


def main(argv):
    html_only = "--html-only" in argv
    pending_ok = "--pending-acceptance" in argv
    pages = [a for a in argv if not a.startswith("--")] or list(NAMES)
    OUT.mkdir(parents=True, exist_ok=True)
    bad = 0
    built = []
    for k in pages:
        html, b, approved = build_historical(k)
        if b["acceptance"]["status"] != "ACCEPTED_ON_FILE" and not pending_ok:
            raise SystemExit(f"{b['commission']}: HQ acceptance directive text not on file; rerun with --pending-acceptance for a labelled candidate")
        name = NAMES[k] + "_art_candidate_up020" + ("" if b["acceptance"]["status"] == "ACCEPTED_ON_FILE" and approved else "_PENDING_ACCEPTANCE")
        built.append((k, html, b, name, OUT / f"{name}.html"))
    # Checksum guard: verify every page against its recorded checksum BEFORE writing any of them.
    mismatch = []
    for k, html, b, name, h in built:
        want, got = recorded_sha256(h), hashlib.sha256(html.encode("utf-8")).hexdigest()
        if want is None:
            if h.exists():
                mismatch.append(f"page {k} {h.name}: no checksum recorded for an existing file; refusing to overwrite")
        elif got != want:
            mismatch.append(f"page {k} {h.name}: generated {got} != recorded {want}")
    if mismatch:
        print("UP-020 HISTORICAL CHECKSUM MISMATCH - nothing was written:", file=sys.stderr)
        for m in mismatch:
            print("   " + m, file=sys.stderr)
        raise SystemExit(2)
    for k, html, b, name, h in built:
        data = html.encode("utf-8")
        if not (h.exists() and h.read_bytes() == data):   # identical files are left untouched
            h.write_bytes(data)
        print(k, b["commission"], b["version"], "->", h.relative_to(ROOT) if h.is_relative_to(ROOT) else h,
              "(checksum verified)")
        if html_only:
            continue
        import build_pages_5_10 as B
        GEN.mkdir(parents=True, exist_ok=True)
        png, pdf = GEN / f"{name}.png", GEN / f"{name}.pdf"
        if "--with-baseline" in argv:   # fresh render of the committed authoritative page, same session, for the pixel check
            base = AUTH[k]
            (P.render if k == "3" else B.render)(base, GEN / f"{NAMES[k]}_fresh_authoritative.png", GEN / f"{NAMES[k]}_fresh_authoritative.pdf")
        rep, cov = B.render(h, png, pdf) if k != "3" else (None, None)
        if k == "3":
            r = P.render(h, png, pdf)
            over = [f for f in r["fit"] if f["overflow_px"] > 1 or f["widthOverflow_px"] > 1]
            (OUT / f"{name}.fit.json").write_text(json.dumps(r, indent=1) + "\n")
        else:
            over = [r for r in rep if r["over"]]
            (OUT / f"{name}.fit.json").write_text(json.dumps({"page": k, "metrics": cov, "fit": rep}, indent=1) + "\n")
        from PIL import Image
        Image.open(png).convert("RGB").resize((1056, 1632), Image.LANCZOS).save(OUT / f"{name}.preview.jpg", quality=88)
        print(f"   overflowing zones: {len(over)}")
        bad += len(over)
    return 1 if bad else 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
