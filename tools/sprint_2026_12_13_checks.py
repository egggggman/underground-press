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
  candidate_art20261214  Pages 9 and 10 art-integration candidate (Acceptances 005 and 004, Collector's File r4): bindings
                and approvals hold, HTML rebuilds identically, Page 9 differs from the styled master only in the
                Seagullotine panel, Page 10 from candidate 2026-12-14 only in the frame mat and the r2 -> r4 copy
  protected     Golden Image checksum unchanged; committed Front Page v001-v003 files unchanged against the
                sprint base commit; ad library, puzzle data and the source classified unchanged against the base

Pixel checks (run only when the rendered PNGs exist; they need Playwright + Chromium + fonts):
  v004_pixels   v004 vs a fresh v003 render from the SAME environment: every changed pixel must lie inside the banner
                strip; the fresh-v003 vs committed-v003 difference is reported separately as environment / press-grain
                variation and is not counted against v004
  art_pixels    candidate vs authoritative page render: every changed pixel inside the art slot plus its frame and
                shadow margin
  art20261214_pixels  Pages 9 and 10 art candidates vs their same-environment baselines: changes only inside the
                panel (Page 9) or the frame, Collector's File and feature box (Page 10), plus a 6 pt margin.
                Page 9 is compared before press treatment (the full-page layer compose_press renders), and each
                treated Page 9 must be reproduced exactly from that layer with the master's press parameters
                (HQ Windows Proof Defect 004: press treatment is whole-page, so treated pages cannot isolate a panel)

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
sys.path.insert(0, str(ROOT / "templates/puzzle-dojo/golden-skin"))
sys.path.insert(0, str(ROOT / "templates/puzzle-dojo/styled-v1"))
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

# HQ 2026-12-14 Decision 23 (LAMP clue): the only authorized changes inside the protected paths. Answer, letter count,
# crossings and grid stay as they were (validate_puzzle_original.py); the original-v1 playtest PDFs and key stay as v1.
HQ_AUTHORIZED = ["issues/issue_001/assets/puzzle-dojo/original-v1/data/crossword.json",
                 "issues/issue_001/production/puzzle-dojo/original-v1/CROSSWORD_PROVENANCE.md",
                 "issues/issue_001/production/puzzle-dojo/styled-v1/issue_001_page_8_puzzle_dojo_styled.html",
                 "templates/puzzle-dojo/original-v1/build_pack.py",
                 # HQ 2026-12-14 continuation: "Prepare the corrected Puzzle Dojo playtest pack" (versioned beside original-v1)
                 "issues/issue_001/production/puzzle-dojo/playtest-v2-2026-12-14"]
CAND = PROD / "candidate-2026-12-14/pages"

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
        # the committed UP-020 candidate (built before the HQ 2026-12-14 editorial layer) against the committed master
        _, b, _ = A.build(k)
        new = (SPRINT / "pages" / f"{A.NAMES[k]}_art_candidate_up020.html").read_text(encoding="utf-8")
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
        out = subprocess.run(["git", "-C", str(ROOT), "diff", "--stat", BASE, "--", *PROTECTED_PATHS,
                              *(f":(exclude){x}" for x in HQ_AUTHORIZED)],
                             capture_output=True, text=True, check=True).stdout.strip()
        rows["hq_authorized_changes"] = subprocess.run(["git", "-C", str(ROOT), "diff", "--stat", BASE, "--", *HQ_AUTHORIZED],
                                                       capture_output=True, text=True, check=True).stdout.strip() or "none"
        missing = [p for p in PROTECTED_PATHS if not (ROOT / p).exists()]
        rows["changed_since_base"] = out or "none"
        rows["missing_paths"] = missing
        ok &= not missing
        ok &= not out
    except (subprocess.CalledProcessError, FileNotFoundError) as e:
        rows["changed_since_base"] = f"not checked: {e}"
    return ok, rows


def check_candidate_hq20261214():
    """The 2026-12-14 candidate HTML rebuilds byte-identically and carries the HQ 2026-12-14 wording (Decisions 14-23)."""
    import build_candidate_hq20261214 as C
    import press_page1_v005 as P5
    import press_page1_v006 as P6
    rows, ok = {}, True
    for k in ("2", "3", "5", "6", "7", "10"):
        f = CAND / f"{C.NAMES[k]}{C.SUFFIX}.html"
        same = f.exists() and _FONT.sub("", C.build(k)) == _FONT.sub("", f.read_text(encoding="utf-8"))   # fonts: restore step
        rows[f"page_{k}_rebuilds_identically"] = same
        ok &= same
    p1 = PROD / "page-1-portland/v005/issue_001_page_1_portland_candidate_v005.html"
    same = p1.exists() and _FONT.sub("", P5.build()) == _FONT.sub("", p1.read_text(encoding="utf-8"))
    rows["page_1_v005_rebuilds_identically"] = same
    ok &= same
    p6 = PROD / "page-1-portland/v006/issue_001_page_1_portland_candidate_v006.html"   # HQ Front Page v006 correction (2026-12-15)
    same = p6.exists() and _FONT.sub("", P6.build()) == _FONT.sub("", p6.read_text(encoding="utf-8"))
    rows["page_1_v006_rebuilds_identically"] = same
    ok &= same
    only_rule = p6.exists() and p1.exists() and p1.read_text(encoding="utf-8").replace("</style>", P6.RULE + "</style>", 1).replace(
        "candidate v005</title>", "candidate v006</title>", 1) == p6.read_text(encoding="utf-8")
    rows["page_1_v006_is_v005_plus_scoped_rule_only"] = only_rule
    ok &= only_rule
    def text(f):
        t = re.sub(r"<[^>]+>", " ", f.read_text(encoding="utf-8").split("</style>")[-1].split("<script>")[0])
        return re.sub(r"\s+", " ", __import__("html").unescape(t))
    T = {k: text(CAND / f"{C.NAMES[k]}{C.SUFFIX}.html") for k in ("2", "3", "6", "7")}
    T["1"] = text(p6)   # the final candidate prints v006 (same words as v005)
    T["8"] = text(PROD / "puzzle-dojo/styled-v1/issue_001_page_8_puzzle_dojo_styled.html")
    want = [("1", "The newsroom has not confirmed that an organized group caused these incidents.", "14"),
            ("3", "Separate witness accounts give conflicting counts. No faces or loss confirmed. Source withheld.", "15"),
            ("3", "Witnesses described similar dark clothing.", "16"), ("1", "witnesses described similar dark clothing;", "16"),
            ("2", "LOUDER IS NOT CLEARER.", "17"), ("2", "details on Page 1,", "18"), ("6", "— A reader", "19"),
            ("7", "MENDING CIRCLE. Wednesday, after the evening bell.", "20"), ("2", "THURSDAY, EARLY AFTERNOON — LOCAL HISTORY LISTENING HOUR.", "20"),
            ("7", "SOUP EXCHANGE. Sunday, two bells after noon.", "20"), ("7", "COMMUNITY NOTICEBOARD REFRESH. Monday, morning bell.", "20"),
            ("7", "Held at the staffed press drop for two weeks.", "21"), ("2", "missing from the staffed press drop", "21"),
            ("1", "missing from the staffed press drop", "21"), ("8", "Green ___ community room, listed in the City Beat calendar", "23")]
    gone = [("1", "such a group"), ("1", "black clothing"), ("3", "black clothing"), ("2", "LOUDER IS NOT CLOSER"), ("2", "Page One"),
            ("6", "D. K."), ("7", "Press counter"), ("7", "First day of the week"), ("2", "SEVEN BELLS"), ("8", "Green one marks")]
    miss = [f"Decision {d}, page {p}: {w}" for p, w, d in want if w not in T[p]]
    left = [f"page {p}: {w}" for p, w in gone if w in T[p]]
    rows.update({"hq_wording_missing": miss, "superseded_wording_printed": left})
    ok &= not miss and not left
    return ok, rows


def check_candidate_art20261214():
    """Pages 9 and 10 art-integration candidate (HQ Art Acceptances 005 and 004, Collector's File r4): bindings hold, the
    HTML rebuilds identically, Page 9 differs from the styled master only in the Seagullotine panel, and Page 10 differs
    from candidate 2026-12-14 only in the collector-frame mat and the r2 -> r4 copy."""
    import build_candidate_art20261214 as A
    import build_html as H
    import press_pages_5_10 as Q
    import up018 as U
    e = Q.e
    rows, ok = {}, True
    for x in A.BIND["bindings"]:
        f = ROOT / x["file"]
        ap = f.parent / "approval.json"
        a = json.loads(ap.read_text()) if ap.exists() else {}
        good = sha(f) == x["sha256"] and a.get("sha256") == x["sha256"] and a.get("art_approved") is True \
            and a.get("scope") == "art-only" and x["acceptance"]["status"] == "ACCEPTED_ON_FILE"
        rows[f"{x['commission']}_binding_and_approval"] = good
        ok &= good
    for k in ("9", "10"):
        f = CAND / f"{A.NAMES[k]}{A.SUFFIX}.html"
        same = f.exists() and _FONT.sub("", A.build(k)) == _FONT.sub("", f.read_text(encoding="utf-8"))
        rows[f"page_{k}_rebuilds_identically"] = same
        ok &= same
    b9 = next(x for x in A.BIND["bindings"] if x["page"] == 9)
    panel = A.COMPS / A.PANEL
    same_panel = panel.exists() and panel.read_text() == A.panel_svg("../../" + b9["file"], b9["sha256"]) \
        and f"data-sha256=\"{b9['sha256']}\"" in panel.read_text()
    orig = "issues/issue_001/assets/puzzle-dojo/art/seagullotine-issue-001.png"
    seam_ok = A.panel_svg("../../" + orig, sha(ROOT / orig)) == (ROOT / "templates/puzzle-dojo/golden-skin/components/seagullotine-panel.svg").read_text()
    master = (PROD / "puzzle-dojo/styled-v1/issue_001_page_9_puzzle_dojo_styled.html").read_text(encoding="utf-8")
    cand9 = (CAND / f"{A.NAMES['9']}{A.SUFFIX}.html").read_text(encoding="utf-8")
    old = H.comp("seagullotine-panel.svg", 22, 676, 476, 248)   # styled-v1 and candidate pages sit at the same depth
    rel = Path(__import__("os").path.relpath(A.COMPS / A.PANEL, CAND)).as_posix()
    new = (f"<img class='abs' src='{rel}' data-art='AD-P09-01/v001' data-sha256='{b9['sha256']}' "
           "style='left:22pt;top:676pt;width:476pt;height:248pt'>")
    only9 = master.count(old) == 1 and _FONT.sub("", master.replace(old, new)) == _FONT.sub("", cand9)
    rows.update({"page_9_panel_component_bound": same_panel, "page_9_panel_generator_reproduces_styled_component": seam_ok,
                 "page_9_only_the_panel_changed": only9})
    ok &= same_panel and seam_ok and only9
    r2, r4 = U.P10, A.r4()
    hq10 = (CAND / "issue_001_page_10_back_page_candidate_hq20261214.html").read_text(encoding="utf-8")
    cand10 = (CAND / f"{A.NAMES['10']}{A.SUFFIX}.html").read_text(encoding="utf-8")
    fil = lambda p: (f"<p class='it'><b>{e(p['file_head'])}</b></p>" + "".join(f"<p class='it'>{e(t)}</p>" for t in p["file_text"])
                     + f"<p class='it'><i>{e(p['distinction'])}</i></p>")
    feat = lambda p: "".join(f"<div class='fcol'><p class='it'><b>{e(h)}.</b> {e(t)}</p></div>" for h, t in p["feature"])
    b10 = next(x for x in A.BIND["bindings"] if x["page"] == 10)
    mat = (f"<div class='mat' data-art='AD-P10-01/v001' data-sha256='{b10['sha256']}'>"
           f"<img src='{A.REL}{b10['file']}' alt='{e(b10['alt'])}'></div>")
    counts = [hq10.count(s) for s in (A.placeholder_mat(r2), fil(r2), feat(r2), r2["feature_title"])]
    exp = hq10.replace(A.placeholder_mat(r2), mat).replace(fil(r2), fil(r4)).replace(feat(r2), feat(r4)) \
        .replace(r2["feature_title"], r4["feature_title"])
    only10 = counts[:3] == [1, 1, 1] and counts[3] >= 1 and _FONT.sub("", exp) == _FONT.sub("", cand10)
    import html as _h
    t10 = re.sub(r"\s+", " ", _h.unescape(re.sub(r"<[^>]+>", " ", cand10.split("</style>")[-1])))
    blocks = json.loads((A.R4.parent / "page10.r4-hq-final.DRAFT.json").read_text())["blocks"]
    printed_missing = [b["text"] for b in blocks if b["text"] not in t10]   # every r4 block, verbatim, on the page
    rows.update({"page_10_only_frame_mat_and_r4_copy_changed": only10, "page_10_r4_text_not_printed": printed_missing,
                 "page_10_placeholder_gone": "ARTWORK PENDING" not in cand10, "r4_source_sha256": sha(A.R4.parent / r4["verbatim_source"])})
    ok &= only10 and not printed_missing and "ARTWORK PENDING" not in cand10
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


# Page 9 press parameters, exactly as compose_press.build(9, "stronger") applies them (styled master and art candidate).
P9_SEED = 1990 + 9
P9_ZONES = [(10, 270, 50, 3000), (2062, 270, 2102, 3000)]
STYLED_GEN = PROD / "puzzle-dojo/styled-v1/_generated"


def _treat9(img):
    """Press-treat a Page 9 full-page layer with the styled master's parameters (compose_press.build, page 9)."""
    import compose_press as CP
    import press_treatment as PT
    rects = [{"kind": "protect", "box": [int(x * CP.S), int(y * CP.S), int((x + w) * CP.S), int((y + h) * CP.S)]}
             for _, x, y, w, h in CP.PROTECT9]
    return PT.treat(img, "stronger", seed=P9_SEED, rects=rects, paper_zones=P9_ZONES)


def check_page9_treatment_reproduces(require=False):
    """HQ Windows Proof Defect 004: each treated Page 9 (styled master baseline and art candidate) must equal the press
    treatment of its own full-page layer with the same parameters, so both come from the same deterministic process."""
    import numpy as np
    from PIL import Image
    g = CAND / "_generated"
    pairs = {"baseline": (STYLED_GEN / "p9.bg.png", STYLED_GEN / "issue_001_page_9_puzzle_dojo_styled.png"),
             "candidate": (g / "p9.bg.png", g / "issue_001_page_9_puzzle_dojo_styled_candidate_art20261214.png")}
    rows, ok, ran = [], True, False
    for k, (layer, treated) in pairs.items():
        if not (layer.exists() and treated.exists()):
            if require:   # Windows gate: a missing input is a failure, never a skip
                ran, ok = True, False
                rows.append({"page": "9", "image": k, "treated_reproduces_from_layer": False,
                             "missing_inputs": [_rel(f) for f in (layer, treated) if not f.exists()]})
            continue
        ran = True
        want = np.asarray(_treat9(Image.open(layer).convert("RGB")).convert("RGB"))
        got = np.asarray(Image.open(treated).convert("RGB"))
        same = want.shape == got.shape and bool((want == got).all())
        ok &= same
        rows.append({"page": "9", "image": k, "treated_reproduces_from_layer": same,
                     "differing_px": None if want.shape != got.shape else int((want != got).any(axis=2).sum())})
    return (ok if ran else None), rows


def _rel(p):
    p = Path(p)
    return p.relative_to(ROOT).as_posix() if p.is_relative_to(ROOT) else str(p)


def check_art20261214_pixels(require=False):
    """Rendered Page 9 / Page 10 art candidates against their same-environment baselines (styled-v1 Page 9; candidate
    2026-12-14 Page 10): every changed pixel must lie inside the regions this change touches, plus a 6 pt margin.
    Page 9 compares the full-page layers before press treatment (compose_press's p9.bg.png of each run): the press
    treatment grades, flattens and seeds its noise from the whole page, so any panel change moves pixels everywhere
    after treatment (Defect 004). That the treated pages come from those layers is checked separately, exactly."""
    import numpy as np
    from PIL import Image
    g = CAND / "_generated"
    pairs = {"9": (STYLED_GEN / "p9.bg.png", g / "p9.bg.png", [(22, 676, 476, 248)]),
             "10": (g / "issue_001_page_10_back_page_candidate_hq20261214.png",
                    g / "issue_001_page_10_back_page_candidate_art20261214.png",
                    [(14, 262, 300, 330), (322, 262, 200, 330), (14, 724, 764, 178)])}
    rows, ok, ran = [], True, False
    for k, (base, cand, regions) in pairs.items():
        if not (base.exists() and cand.exists()):
            if require:   # Windows gate: a missing input is a failure, never a skip
                ran, ok = True, False
                rows.append({"page": k, "pass": False, "missing_inputs": [_rel(f) for f in (base, cand) if not f.exists()]})
            continue
        ran = True
        a = np.asarray(Image.open(base).convert("RGB")).astype(int)
        b = np.asarray(Image.open(cand).convert("RGB")).astype(int)
        if a.shape != b.shape:
            ok = False
            rows.append({"page": k, "shape_mismatch": [a.shape, b.shape]})
            continue
        m = abs(a - b).max(axis=2) > 0
        allow = np.zeros_like(m)
        for x, y, w, h in regions:
            x0, y0 = max(int((x - 6) * PT2PX), 0), max(int((y - 6) * PT2PX), 0)
            allow[y0:int((y + h + 6) * PT2PX), x0:int((x + w + 6) * PT2PX)] = True
        outside = int((m & ~allow).sum())
        ok &= outside == 0
        rows.append({"page": k, "changed_px": int(m.sum()), "changed_outside_allowed_px": outside, "pass": outside == 0})
    t_ok, t_rows = check_page9_treatment_reproduces(require)
    if t_ok is not None:
        ran = True
        ok &= t_ok
        rows.extend(t_rows)
    return (ok if ran else None), rows or "not rendered"


# The Windows runner (step 08) passes this flag: every art20261214_pixels input (Page 9 untreated layers, both treated
# Page 9 images with their exact reconstruction, and the Page 10 pair) must then exist, so a missing input FAILS the
# run instead of being skipped. Without the flag (Linux, no Chromium) the check is skipped when nothing is rendered.
REQUIRE_FLAG = "--require-art20261214"


def main(argv):
    res, ok = {}, True
    for name, fn in [("bindings", check_bindings), ("art_html", check_art_html), ("v004_html", check_v004_html),
                     ("protected", check_protected), ("candidate_hq20261214", check_candidate_hq20261214), ("candidate_art20261214", check_candidate_art20261214), ("v004_pixels", check_v004_pixels), ("art_pixels", check_art_pixels), ("art20261214_pixels", check_art20261214_pixels)]:
        r, detail = fn(require=True) if (name == "art20261214_pixels" and REQUIRE_FLAG in argv) else fn()
        res[name] = {"pass": r, "detail": detail}
        print(f"{name:12s} {'SKIPPED (not rendered)' if r is None else ('PASS' if r else 'FAIL')}")
        if r is False:
            ok = False
    if "--json" in argv:
        Path(argv[argv.index("--json") + 1]).write_text(json.dumps(res, indent=1) + "\n", encoding="utf-8")
    return 0 if ok else 1


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
