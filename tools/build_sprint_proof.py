#!/usr/bin/env python3
"""Issue 001 Completion Sprint (2026-12-13), sections C and E: Front Page v004 difference evidence and the ten-page
integration proof.

    python tools/build_sprint_proof.py v003-baseline   # render the committed v003 HTML in this session (for v004 diffing)
    python tools/build_sprint_proof.py evidence        # banner crops: committed v003 | fresh v003 | v004 | changed pixels
    python tools/build_sprint_proof.py proof           # ten-page proof PDF + contact sheet + manifest
    python tools/build_sprint_proof.py proof-hq20261214  # same, for the 2026-12-14 candidate (HQ Decisions 13-23)
    python tools/build_sprint_proof.py proof-art20261214 # same, with Pages 9 and 10 art integrated (Acceptances 005, 004)

The proof shows every page exactly as rendered, on a taller sheet with a status label ABOVE the page, so a candidate,
a pending-acceptance integration or a placeholder can never be mistaken for an accepted page. Page pixels are not
altered. Missing renders are listed and the proof is not built (nothing is silently substituted).
Review proof only: not visual, print or publication approval.
"""
import hashlib
import json
import sys
from pathlib import Path

import numpy as np
from PIL import Image, ImageDraw, ImageFont

ROOT = Path(__file__).resolve().parents[1]
PROD = ROOT / "issues/issue_001/production"
SPRINT = PROD / "sprint-2026-12-13"
FP = SPRINT / "front-page-v004"
PROOF = SPRINT / "proof"
GEN = PROOF / "_generated"
PT2PX = 2112 / 792
BANNER_PT = (14, 1104, 764, 52)
V3_HTML = PROD / "page-1-portland/v003/issue_001_page_1_portland_candidate_v003.html"
V3_PNG = PROD / "page-1-portland/v003/issue_001_page_1_portland_candidate_v003.png"
V4_PNG = PROD / "page-1-portland/v004/issue_001_page_1_portland_candidate_v004.png"
FRESH_V3 = FP / "_generated/fresh_v003_same_environment.png"


def sha(p):
    return hashlib.sha256(Path(p).read_bytes()).hexdigest()


def cand(stem):
    hits = sorted((SPRINT / "pages/_generated").glob(f"{stem}_art_candidate_up020*.png"))
    return hits[0] if hits else SPRINT / "pages/_generated" / f"{stem}_art_candidate_up020_PENDING_ACCEPTANCE.png"


def pending(p):
    return "PENDING_ACCEPTANCE" in Path(p).name


# (page, department, source png, status label, label tone)
def pages():
    p3, p5, p6, p7 = (cand(s) for s in ("issue_001_page_3_neighborhood_watch", "issue_001_page_5_arts_music_entertainment",
                                       "issue_001_page_6_business_neighborhood_life", "issue_001_page_7_community_classifieds"))
    art = lambda p, c: (f"ART INTEGRATION CANDIDATE: {c} - HQ ACCEPTANCE TEXT NOT ON FILE (PENDING)" if pending(p)
                        else f"ART INTEGRATION CANDIDATE: {c} - art accepted, page not visually accepted")
    return [
        (1, "Front Page", V4_PNG, "CANDIDATE v004 (UP-020A banner) - REVIEW ONLY; Golden Image remains the locked Page One", "amber"),
        (2, "City Beat", PROD / "pages-2-3/issue_001_page_2_city_beat.png", "CURRENT PRODUCTION PAGE", "plain"),
        (3, "Crime & Neighborhood Watch", p3, art(p3, "AD-P03-01 v003"), "red" if pending(p3) else "amber"),
        (4, "Editorial & Opinion", PROD / "page-4/issue_001_page_4_editorial_opinion.png", "CURRENT PRODUCTION PAGE", "plain"),
        (5, "Arts, Music & Entertainment", p5, art(p5, "AD-P05-01 v001"), "red" if pending(p5) else "amber"),
        (6, "Business & Neighborhood Life", p6, art(p6, "AD-P06-01 v001"), "red" if pending(p6) else "amber"),
        (7, "Community & Classifieds", p7, art(p7, "AD-P07-01 v001"), "red" if pending(p7) else "amber"),
        (8, "Puzzle Dojo", PROD / "puzzle-dojo/styled-v1/_generated/issue_001_page_8_puzzle_dojo_styled.png",
         "CURRENT PRODUCTION PAGE - puzzles not yet human-playtested", "plain"),
        (9, "Puzzle Dojo", PROD / "puzzle-dojo/styled-v1/_generated/issue_001_page_9_puzzle_dojo_styled.png",
         "SEAGULLOTINE ART: CORRECTION PENDING (AD-P09-01) - 4 regions not yet corrected", "red"),
        (10, "Back Page", PROD / "pages-5-10/_generated/issue_001_page_10_back_page.png",
         "PLACEHOLDER: Portland Harbor No. 002 art (AD-P10-01) not delivered - 'ARTWORK PENDING'", "red"),
    ]


TONES = {"plain": ((40, 38, 34), (235, 228, 205)), "amber": ((217, 164, 65), (23, 24, 18)), "red": ((140, 33, 24), (255, 248, 223))}


def _font(size):
    for f in ("/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf", "/usr/share/fonts/dejavu/DejaVuSans-Bold.ttf",
              "C:/Windows/Fonts/arialbd.ttf"):  # label font only; page pixels never use it
        if Path(f).exists():
            return ImageFont.truetype(f, size)
    return ImageFont.load_default()


def v003_baseline():
    sys.path.insert(0, str(ROOT / "templates/newspaper-pages"))
    import build_pages_5_10 as B
    FRESH_V3.parent.mkdir(parents=True, exist_ok=True)
    B.render(V3_HTML, FRESH_V3, FRESH_V3.with_suffix(".pdf"))
    print("fresh v003 ->", FRESH_V3.relative_to(ROOT), sha(FRESH_V3))


def evidence():
    x, y, w, h = BANNER_PT
    pad = 10
    box = tuple(round(v * PT2PX) for v in (x - pad, y - pad, x + w + pad, y + h + pad))
    a, f, b = (Image.open(p).convert("RGB") for p in (V3_PNG, FRESH_V3, V4_PNG))
    fa, fb = np.asarray(f).astype(int), np.asarray(b).astype(int)
    m = np.abs(fa - fb).max(axis=2) > 0
    env = np.abs(np.asarray(a).astype(int) - fa).max(axis=2) > 0
    mask = Image.fromarray(np.where(m, 0, 255).astype("uint8")).convert("RGB")
    crops = [im.crop(box) for im in (a, f, b, mask)]
    cw, ch = crops[0].size
    sheet = Image.new("RGB", (cw, (ch + 34) * 4), (255, 255, 255))
    d = ImageDraw.Draw(sheet)
    for i, (c, t) in enumerate(zip(crops, ["committed v003", "v003 re-rendered this session", "v004",
                                            "pixels that differ, v004 vs re-rendered v003 (black)"])):
        d.text((6, i * (ch + 34) + 6), t, fill=(0, 0, 0), font=_font(20))
        sheet.paste(c, (0, i * (ch + 34) + 30))
    FP.mkdir(parents=True, exist_ok=True)
    sheet.save(FP / "banner_evidence_v003_v004.png")
    ys, xs = m.nonzero()
    eys, exs = env.nonzero()
    rep = {"v004_vs_fresh_v003": {"changed_px": int(m.sum()),
                                  "bbox_px": [int(xs.min()), int(ys.min()), int(xs.max()) + 1, int(ys.max()) + 1] if len(xs) else None},
           "banner_strip_px": [round(v * PT2PX) for v in (x, y, x + w, y + h)],
           "environment_fresh_v003_vs_committed_v003": {"changed_px": int(env.sum()),
                                                        "bbox_px": [int(exs.min()), int(eys.min()), int(exs.max()) + 1, int(eys.max()) + 1] if len(exs) else None},
           "sha256": {"committed_v003": sha(V3_PNG), "fresh_v003": sha(FRESH_V3), "v004": sha(V4_PNG)}}
    (FP / "banner_difference.json").write_text(json.dumps(rep, indent=1) + "\n")
    print(json.dumps(rep, indent=1))


CAND = PROD / "candidate-2026-12-14"


def pages_hq20261214():
    g = CAND / "pages/_generated"
    c = lambda stem: g / f"{stem}_candidate_hq20261214.png"
    acc = lambda a: f"CANDIDATE 2026-12-14: {a} art accepted; HQ copy decisions applied; page not visually accepted"
    return [
        # Front Page v006 = v005 (HQ Decisions 14, 16, 21) + the HQ-authorized AROUND THE BLOCK spacing rule (2026-12-15);
        # v005 overflowed on the Windows run at 0f12444 and is kept, unrendered here, as the superseded candidate.
        (1, "Front Page", PROD / "page-1-portland/v006/issue_001_page_1_portland_candidate_v006.png",
         "CANDIDATE v006 (HQ Decisions 14, 16, 21; AROUND THE BLOCK spacing fix) - REVIEW ONLY; Golden Image remains the locked Page One", "amber"),
        (2, "City Beat", c("issue_001_page_2_city_beat"), "CANDIDATE 2026-12-14: HQ Decisions 17, 18, 20, 21 applied", "amber"),
        (3, "Crime & Neighborhood Watch", c("issue_001_page_3_neighborhood_watch"), acc("AD-P03-01 v003"), "amber"),
        (4, "Editorial & Opinion", PROD / "page-4/issue_001_page_4_editorial_opinion.png", "CURRENT PRODUCTION PAGE", "plain"),
        (5, "Arts, Music & Entertainment", c("issue_001_page_5_arts_music_entertainment"), acc("AD-P05-01 v001"), "amber"),
        (6, "Business & Neighborhood Life", c("issue_001_page_6_business_neighborhood_life"), acc("AD-P06-01 v001"), "amber"),
        (7, "Community & Classifieds", c("issue_001_page_7_community_classifieds"), acc("AD-P07-01 v001"), "amber"),
        (8, "Puzzle Dojo", PROD / "puzzle-dojo/styled-v1/_generated/issue_001_page_8_puzzle_dojo_styled.png",
         "CANDIDATE: LAMP clue revised (HQ Decision 23) - puzzles not yet human-playtested", "amber"),
        (9, "Puzzle Dojo", PROD / "puzzle-dojo/styled-v1/_generated/issue_001_page_9_puzzle_dojo_styled.png",
         "SEAGULLOTINE: uncorrected art - Acceptance 005 raster (dfc9ad16) not received; not integrated", "red"),
        (10, "Back Page", c("issue_001_page_10_back_page"),
         "PLACEHOLDER: AD-P10-01 (07321b51) awaits HQ Acceptance 004 text; not integrated", "red"),
    ]


def pages_art20261214():
    """Candidate 2026-12-14 with the art-integration change: Pages 9 and 10 carry Acceptances 005 and 004 and r4."""
    g = CAND / "pages/_generated"
    rows = [r for r in pages_hq20261214() if r[0] not in (9, 10)]
    rows.insert(8, (9, "Puzzle Dojo", g / "issue_001_page_9_puzzle_dojo_styled_candidate_art20261214.png",
                    "CANDIDATE 2026-12-14: AD-P09-01 v001 art accepted (Acceptance 005); page not visually accepted", "amber"))
    rows.append((10, "Back Page", g / "issue_001_page_10_back_page_candidate_art20261214.png",
                 "CANDIDATE 2026-12-14: AD-P10-01 v001 art accepted (Acceptance 004); Collector's File r4; page not visually accepted", "amber"))
    return rows


def proof(rows=None, out=None, stem="issue_001_ten_page_proof_sprint_2026_12_13"):
    rows = rows or pages()
    global PROOF, GEN
    if out:
        PROOF, GEN = out, out / "_generated"
    missing = [str(p.relative_to(ROOT)) for _, _, p, _, _ in rows if not Path(p).exists()]
    if missing:
        print("Not built. Render these first:\n  " + "\n  ".join(missing))
        return 1
    GEN.mkdir(parents=True, exist_ok=True)
    W, H, BAR = 2112, 3264, 120
    sheets, man = [], []
    for n, dept, p, label, tone in rows:
        im = Image.open(p).convert("RGB")
        im = im if im.size == (W, H) else im.resize((W, H), Image.LANCZOS)
        bg, fg = TONES[tone]
        s = Image.new("RGB", (W, H + BAR), bg)
        d = ImageDraw.Draw(s)
        d.text((30, 18), f"PAGE {n} - {dept.upper()}", fill=fg, font=_font(40))
        d.text((30, 68), label, fill=fg, font=_font(30))
        s.paste(im, (0, BAR))
        sheets.append(s)
        man.append({"page": n, "department": dept, "source": str(Path(p).relative_to(ROOT)), "sha256": sha(p), "label": label})
    pdf = GEN / f"{stem}.pdf"
    sheets[0].save(pdf, "PDF", resolution=192.0, save_all=True, append_images=sheets[1:], quality=95)
    tw, th = 420, round(420 * (H + BAR) / W)
    cs = Image.new("RGB", (tw * 5 + 60, th * 2 + 30), (30, 28, 24))
    for i, s in enumerate(sheets):
        cs.paste(s.resize((tw, th), Image.LANCZOS), (10 + (i % 5) * (tw + 10), 10 + (i // 5) * (th + 10)))
    cs.save(PROOF / f"{stem}_contact_sheet.jpg", quality=86)
    (PROOF / "PROOF_MANIFEST.json").write_text(json.dumps({"proof": pdf.name, "pdf_sha256": sha(pdf), "pages": man,
                                                           "note": "Review proof only. Labels sit above each page; page pixels unaltered."}, indent=1) + "\n")
    print("proof ->", pdf.relative_to(ROOT))
    return 0


if __name__ == "__main__":
    cmd = sys.argv[1] if len(sys.argv) > 1 else "proof"
    sys.exit({"v003-baseline": v003_baseline, "evidence": evidence, "proof": proof,
              "proof-hq20261214": lambda: proof(pages_hq20261214(), CAND / "proof", "issue_001_ten_page_proof_candidate_2026_12_14"),
              "proof-art20261214": lambda: proof(pages_art20261214(), CAND / "proof-art20261214",
                                                 "issue_001_ten_page_proof_candidate_art_2026_12_14")}[cmd]() or 0)
