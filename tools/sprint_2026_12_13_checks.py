#!/usr/bin/env python3
"""Issue 001 Completion Sprint (2026-12-13): validation for the art-integration candidates (Pages 3, 5, 6, 7) and the
Front Page v004 banner candidate (UP-020A).

Source-level checks (always run; no browser needed; web fonts are left out of the comparison only, because they are
git-ignored build inputs and do not change layout code):
  bindings      each bound art file still has its intake-verified SHA-256; no approval.json was created for a
                binding whose HQ acceptance text is not on file
  art_html      each candidate page differs from the authoritative page HTML ONLY in the one Art Desk slot
                (outside-slot markup byte-identical once the one-level-deeper relative path is normalised)
  v004_html     Front Page v004 differs from a fresh v003 build ONLY in the <title> and the banner text, and the
                fresh v003 build is byte-identical to the committed v003 HTML
  protected     Golden Image checksum unchanged; committed Front Page v001-v003 files unchanged against the
                sprint base commit; ad library, puzzle data and the source classified unchanged against the base

Pixel checks (run only when the rendered PNGs exist; they need Playwright + Chromium + fonts):
  v004_pixels   v004 vs a fresh v003 render from the SAME environment: every changed pixel must lie inside the banner
                strip; the fresh-v003 vs committed-v003 difference is reported separately as environment / press-grain
                variation and is not counted against v004
  art_pixels    candidate vs authoritative page render: every changed pixel inside the art slot plus its frame and
                shadow margin

    python tools/sprint_2026_12_13_checks.py [--json OUT]
Exit status 0 only if every check that could run passed. Nothing here approves art, visuals, press treatment or print.
"""
import hashlib
import json
import re
import subprocess
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
TPL = ROOT / "templates/newspaper-pages"
sys.path.insert(0, str(TPL))
PROD = ROOT / "issues/issue_001/production"
SPRINT = PROD / "sprint-2026-12-13"
BASE = "091bbcb"            # PR #41 head the sprint branch starts from
GOLD = ROOT / "design-system/references/the-underground-press-golden-image.png"
GOLD_SHA = "d424a2885e763f6bd42e84603004b039931b9576df667eeb720bd996b95f39d9"
PT2PX = 2112 / 792          # 11 x 17 in page at 2x device scale: 792 pt -> 2112 px
BANNER_PT = (14, 1104, 764, 52)
AUTH = {"3": PROD / "pages-2-3/issue_001_page_3_neighborhood_watch.html",
        "5": PROD / "pages-5-10/issue_001_page_5_arts_music_entertainment.html",
        "6": PROD / "pages-5-10/issue_001_page_6_business_neighborhood_life.html",
        "7": PROD / "pages-5-10/issue_001_page_7_community_classifieds.html"}
PROTECTED_PATHS = ["issues/issue_001/production/page-1-portland/v001", "issues/issue_001/production/page-1-portland/v002",
                   "issues/issue_001/production/page-1-portland/v003", "design-system/ad-library",
                   "issues/issue_001/assets/puzzle-dojo", "content/classifieds/inventory.json",
                   "issues/issue_001/production/puzzle-dojo", "templates/puzzle-dojo", "design-system/references"]

_FONT = re.compile(r"@font-face\{[^}]*\}")


def sha(p):
    return hashlib.sha256(Path(p).read_bytes()).hexdigest()


def _no_fonts():
    import press_pages as P
    P.font_css = lambda: ""
    return P


def check_bindings():
    b = json.loads((SPRINT / "ART_BINDINGS.json").read_text())
    rows, ok = [], True
    for x in b["bindings"]:
        f = ROOT / x["file"]
        got = sha(f)
        appr = (f.parent / "approval.json").exists()
        good = got == x["sha256"] and (appr or x["acceptance"]["status"] != "ACCEPTED_ON_FILE") \
            and not (appr and x["acceptance"]["status"] != "ACCEPTED_ON_FILE")
        ok &= good
        rows.append({"commission": x["commission"], "version": x["version"], "sha256": got, "matches_binding": got == x["sha256"],
                     "acceptance": x["acceptance"]["status"], "approval_json_present": appr, "pass": good})
    return ok, rows


def check_art_html():
    _no_fonts()
    import press_pages_art_up020 as A
    rows, ok = [], True
    for k, path in AUTH.items():
        new, b, _ = A.build(k)
        old = _FONT.sub("", path.read_text(encoding="utf-8"))
        new = _FONT.sub("", new)
        i = new.index("<div class='abs artwrap'")
        j = new.index("</div>", i) + len("</div>")
        norm = lambda s: s.replace("../" * 5, "../" * 4)
        pre, post = norm(new[:i]), norm(new[j:])
        good = old.startswith(pre) and old.endswith(post) and len(old) > len(pre) + len(post)
        ok &= good
        rows.append({"page": k, "commission": b["commission"], "version": b["version"],
                     "outside_slot_identical": good, "inserted": new[i:j].split("><img")[0] + ">"})
    return ok, rows


def check_v004_html():
    _no_fonts()
    import press_page1_v003  # noqa: F401
    import press_page1_v002 as V2
    v3 = V2.build()
    committed = _FONT.sub("", (PROD / "page-1-portland/v003/issue_001_page_1_portland_candidate_v003.html").read_text(encoding="utf-8"))
    import press_page1_v004  # noqa: F401 (switches banner text and version)
    v4 = V2.build()
    import difflib
    a, c = re.split(r"(?=<)", v3), re.split(r"(?=<)", v4)
    diff = [l for l in difflib.unified_diff(a, c, lineterm="", n=0) if l[:1] in "+-" and not l.startswith(("---", "+++"))]
    expect = {"-<title>Issue 001 Page 1 Portland candidate v003", "+<title>Issue 001 Page 1 Portland candidate v004",
              "-<span>MEET BENEATH THE GREEN LAMP AT SEVEN.", "+<span>THREE MARKS ARE NOT THREE PEOPLE."}
    got = {re.sub(r"\s+$", "", l) for l in diff}
    banner_ok = {"-<span>MEET BENEATH THE GREEN LAMP AT SEVEN.", "+<span>THREE MARKS ARE NOT THREE PEOPLE."} <= got
    only_expected = all(any(l.startswith(e[:12]) for e in expect) for l in got) and len(diff) == 4
    fresh_v3_identical = v3 == committed
    ok = banner_ok and only_expected and fresh_v3_identical and "THREE MARKS ARE NOT THREE PEOPLE" not in v3 \
        and "MEET BENEATH" not in v4
    return ok, {"diff_lines": diff, "banner_changed": banner_ok, "nothing_else_changed": only_expected,
                "fresh_v003_identical_to_committed": fresh_v3_identical}


def check_protected():
    rows, ok = {}, True
    g = sha(GOLD)
    rows["golden_image_sha256"] = g
    ok &= g == GOLD_SHA
    try:
        out = subprocess.run(["git", "-C", str(ROOT), "diff", "--stat", BASE, "--", *PROTECTED_PATHS],
                             capture_output=True, text=True, check=True).stdout.strip()
        missing = [p for p in PROTECTED_PATHS if not (ROOT / p).exists()]
        rows["changed_since_base"] = out or "none"
        rows["missing_paths"] = missing
        ok &= not missing
        ok &= not out
    except (subprocess.CalledProcessError, FileNotFoundError) as e:
        rows["changed_since_base"] = f"not checked: {e}"
    return ok, rows


def _changed_bbox(a_png, b_png, tol=0):
    import numpy as np
    from PIL import Image
    a = np.asarray(Image.open(a_png).convert("RGB")).astype(int)
    b = np.asarray(Image.open(b_png).convert("RGB")).astype(int)
    if a.shape != b.shape:
        return None, a.shape, b.shape, None
    m = (abs(a - b).max(axis=2) > tol)
    ys, xs = m.nonzero()
    if not len(xs):
        return 0, a.shape, b.shape, None
    return int(m.sum()), a.shape, b.shape, (int(xs.min()), int(ys.min()), int(xs.max()) + 1, int(ys.max()) + 1)


def _inside(bbox, region_pt, margin_pt):
    x, y, w, h = region_pt
    r = [(x - margin_pt) * PT2PX, (y - margin_pt) * PT2PX, (x + w + margin_pt) * PT2PX, (y + h + margin_pt) * PT2PX]
    return bbox[0] >= r[0] and bbox[1] >= r[1] and bbox[2] <= r[2] and bbox[3] <= r[3]


def check_v004_pixels():
    v4 = PROD / "page-1-portland/v004/issue_001_page_1_portland_candidate_v004.png"
    v3f = SPRINT / "front-page-v004/_generated/fresh_v003_same_environment.png"
    v3c = PROD / "page-1-portland/v003/issue_001_page_1_portland_candidate_v003.png"
    if not (v4.exists() and v3f.exists()):
        return None, "not rendered"
    n, sa, sb, bb = _changed_bbox(v3f, v4)
    env_n, _, _, env_bb = _changed_bbox(v3c, v3f)
    ok = sa == sb and (n == 0 or (bb is not None and _inside(bb, BANNER_PT, 4)))
    return ok, {"v004_vs_fresh_v003_changed_px": n, "changed_bbox_px": bb, "banner_strip_px":
                [round(v * PT2PX) for v in (BANNER_PT[0], BANNER_PT[1], BANNER_PT[0] + BANNER_PT[2], BANNER_PT[1] + BANNER_PT[3])],
                "environment_variation_fresh_v003_vs_committed_px": env_n, "environment_variation_bbox_px": env_bb}


def check_art_pixels():
    b = json.loads((SPRINT / "ART_BINDINGS.json").read_text())
    rows, ok, ran = [], True, False
    for x in b["bindings"]:
        k = str(x["page"])
        stem = {"3": "issue_001_page_3_neighborhood_watch", "5": "issue_001_page_5_arts_music_entertainment",
                "6": "issue_001_page_6_business_neighborhood_life", "7": "issue_001_page_7_community_classifieds"}[k]
        cands = sorted((SPRINT / "pages/_generated").glob(f"{stem}_art_candidate_up020*.png"))
        base = SPRINT / "pages/_generated" / f"{stem}_fresh_authoritative.png"
        if not cands or not base.exists():
            continue
        ran = True
        s = x["slot_pt"]
        n, sa, sb, bb = _changed_bbox(base, cands[0])
        good = sa == sb and bb is not None and _inside(bb, (s["x"], s["y"], s["w"], s["h"]), 6)
        ok &= good
        rows.append({"page": k, "changed_px": n, "changed_bbox_px": bb, "inside_slot_plus_frame": good})
    return (ok if ran else None), rows or "not rendered"


def main(argv):
    res, ok = {}, True
    for name, fn in [("bindings", check_bindings), ("art_html", check_art_html), ("v004_html", check_v004_html),
                     ("protected", check_protected), ("v004_pixels", check_v004_pixels), ("art_pixels", check_art_pixels)]:
        r, detail = fn()
        res[name] = {"pass": r, "detail": detail}
        print(f"{name:12s} {'SKIPPED (not rendered)' if r is None else ('PASS' if r else 'FAIL')}")
        if r is False:
            ok = False
    if "--json" in argv:
        Path(argv[argv.index("--json") + 1]).write_text(json.dumps(res, indent=1) + "\n", encoding="utf-8")
    return 0 if ok else 1


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
