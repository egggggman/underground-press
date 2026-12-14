#!/usr/bin/env python3
"""Issue 001 production candidate 2026-12-14, art integration: Pages 9 and 10 with HQ Art Acceptances 005 and 004.

A separate versioned production change on top of candidate 2026-12-14 (build_candidate_hq20261214.py), which is not
rewritten. Each page is the current builder output with only the named changes:

  Page 9   the Seagullotine panel shows the accepted AD-P09-01 v001 raster (source_raster.png, Acceptance 005) in the same
           ink-matte panel (ad_slots.cell, 476 x 248 pt, pad 8). The new panel goes to components-art20261214/ here;
           the styled-v1 component and master stay as they are. Nothing else on the page changes.
  Page 10  the collector-frame placeholder mat holds the accepted AD-P10-01 v001 cap (cap-002.png, Acceptance 004),
           fitted proportionally with its alpha kept; the frame tab is unchanged. The Collector's File and the
           Collector's Desk feature read from page10.r4.json (Collector's File r4) instead of page10.up019.json (r2).

Bindings: issues/issue_001/production/candidate-2026-12-14/ART_BINDINGS_P09_P10.json. The art file's SHA-256 must equal
the binding, and approval.json beside it must approve that exact file (art only), or nothing is built.
No proofing, press treatment, print or publication approval.

    python build_candidate_art20261214.py [--html-only] [9 10]
"""
import hashlib
import json
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[1]
sys.path.insert(0, str(HERE))
sys.path.insert(0, str(ROOT / "templates/puzzle-dojo/golden-skin"))
sys.path.insert(0, str(ROOT / "templates/puzzle-dojo/styled-v1"))
import press_pages as P
import press_pages_5_10 as Q
import up018 as U

CAND = P.PROD / "candidate-2026-12-14"
OUT = CAND / "pages"
GEN = OUT / "_generated"
COMPS = HERE / "components-art20261214"   # generated panel; kept out of issues/**/production (base64 trips the placeholder scan)
REL = "../" * 5
BIND = json.loads((CAND / "ART_BINDINGS_P09_P10.json").read_text(encoding="utf-8"))
R4 = P.PROD / "up-019/revisions/page10.r4.json"
NAMES = {"9": "issue_001_page_9_puzzle_dojo_styled", "10": "issue_001_page_10_back_page"}
SUFFIX = "_candidate_art20261214"
PANEL = "seagullotine-panel.ap005.svg"


def sha(p: Path) -> str:
    return hashlib.sha256(p.read_bytes()).hexdigest()


def binding(page: str) -> dict:
    b = next(x for x in BIND["bindings"] if str(x["page"]) == page)
    art = ROOT / b["file"]
    got = sha(art)
    if got != b["sha256"]:
        raise SystemExit(f"{b['commission']}: art checksum {got} != binding {b['sha256']}")
    ap = art.parent / "approval.json"
    a = json.loads(ap.read_text(encoding="utf-8")) if ap.exists() else {}
    if not (a.get("art_approved") is True and a.get("scope") == "art-only" and a.get("sha256") == got
            and b["acceptance"]["status"] == "ACCEPTED_ON_FILE"):
        raise SystemExit(f"{b['commission']}: approval.json does not approve this exact file (art only); not building")
    return b


# ---------------------------------------------------------------- Page 9
def panel_svg(art_rel_from_ad_library: str, sha256: str) -> str:
    """The Seagullotine panel exactly as ad_slots.build makes it, for a given raster."""
    import ad_slots as S
    sg = {"id": "seagullotine-panel", "file": art_rel_from_ad_library, "sha256": sha256,
          "width_px": 1536, "height_px": 1024, "lettering": "complete"}
    body, _ = S.cell(sg, 0, 0, 476, 248, pad=8, base=ROOT)
    return S.wrap(476, 248, "Seagullotine editorial panel", body, set())


def page9_html(b: dict, out: Path = OUT, write_panel: bool = True) -> str:
    import build_html as H
    panel = COMPS / PANEL
    svg = panel_svg("../../" + b["file"], b["sha256"])
    if write_panel:
        COMPS.mkdir(parents=True, exist_ok=True)
        panel.write_text(svg)
    prev = H.OUT
    H.OUT = out
    try:
        html = H.build("Puzzle Dojo styled - Page 9", H.page9())
        old = H.comp("seagullotine-panel.svg", 22, 676, 476, 248)
    finally:
        H.OUT = prev
    import os
    url = Path(os.path.relpath(panel, out)).as_posix()
    new = f"<img class='abs' src='{url}' data-art='{b['commission']}/{b['version']}' data-sha256='{b['sha256']}' style='left:22pt;top:676pt;width:476pt;height:248pt'>"
    assert html.count(old) == 1, "Page 9: Seagullotine panel seam not found exactly once"
    return html.replace(old, new)


# ---------------------------------------------------------------- Page 10
def r4() -> dict:
    d = json.loads(R4.read_text(encoding="utf-8"))
    src = R4.parent / d["verbatim_source"]
    if sha(src) != d["source_sha256"]:
        raise SystemExit("Collector's File r4: verbatim source checksum changed")
    return d


def placeholder_mat(p10: dict) -> str:
    """Byte-for-byte the placeholder mat press_pages_5_10.page10() prints."""
    e = Q.e
    return (f"<div class='mat' style='display:flex;align-items:center;justify-content:center;text-align:center;border:1.6pt dashed {Q.INK};margin:4pt'>"
            f"<span class='kicker' style='font-size:20pt;padding:10pt;line-height:1.05'>{e(p10['frame_head'])}<br><span style='font-size:11pt;letter-spacing:1.5pt'>{e(p10['placeholder'])}</span></span></div>")


def page10_html(b: dict) -> str:
    p10 = r4()
    prev_p10, prev_rel = U.P10, Q.RELPATH
    U.P10, Q.RELPATH = p10, REL
    try:
        html = Q.PAGES["10"]()[0]
    finally:
        U.P10, Q.RELPATH = prev_p10, prev_rel
    old = placeholder_mat(p10)
    new = (f"<div class='mat' data-art='{b['commission']}/{b['version']}' data-sha256='{b['sha256']}'>"
           f"<img src='{REL}{b['file']}' alt='{Q.e(b['alt'])}'></div>")
    assert html.count(old) == 1, "Page 10: collector-frame placeholder not found exactly once"
    return html.replace(old, new)


def build(k: str) -> str:
    b = binding(k)
    return page9_html(b) if k == "9" else page10_html(b)


def main(argv) -> int:
    html_only = "--html-only" in argv
    pages = [a for a in argv if not a.startswith("--")] or ["9", "10"]
    OUT.mkdir(parents=True, exist_ok=True)
    bad = 0
    for k in pages:
        name = NAMES[k] + SUFFIX
        h = OUT / f"{name}.html"
        h.write_text(build(k), encoding="utf-8")
        print(k, "->", h.relative_to(ROOT))
        if html_only:
            continue
        GEN.mkdir(parents=True, exist_ok=True)
        if k == "9":   # same press composition as the styled master (compose_press.build), pointed at this candidate
            import compose_press as C
            saved = C.OUT, C.GEN, C.NAMES
            C.OUT, C.GEN, C.NAMES = OUT, GEN, {9: name}
            try:
                facts = C.build(9, "stronger")
            finally:
                C.OUT, C.GEN, C.NAMES = saved
            (OUT / f"{name}.fit.json").write_text(json.dumps({"page": k, "render_facts": facts}, indent=1, default=str) + "\n")
            print("   press composition written (profile stronger)")
            continue
        png, pdf = GEN / f"{name}.png", GEN / f"{name}.pdf"
        import build_pages_5_10 as B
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
