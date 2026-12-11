#!/usr/bin/env python3
"""UP-016: unified ten-page integration proof (interim: Figma layout refinements not yet applied) + contact sheet + page-by-page change report.
Page 1 = locked Golden Image, resampled ONLY for the proof (original untouched). Pages 2-10 = current generated renders. Outputs git-ignored in up-016/_generated; the change report is tracked."""
import hashlib, subprocess, sys, json
from pathlib import Path
import numpy as np
from PIL import Image, ImageDraw

TAG = sys.argv[1] if len(sys.argv) > 1 else "up016a"   # output tag; earlier proofs/reports are never overwritten
ROOT = Path(__file__).resolve().parents[1]; P = ROOT / "issues/issue_001/production"; OUT = P / "up-016"; GEN = OUT / "_generated"; GEN.mkdir(parents=True, exist_ok=True)
sys.path.insert(0, str(ROOT / "tools"))
import export_figma_sources as E
GOLD = ROOT / "design-system/references/the-underground-press-golden-image.png"
OLD = P / "puzzle-dojo/styled-v1/_generated/issue_001_complete_proof_up012a.pdf"
sha = lambda p: hashlib.sha256(Path(p).read_bytes()).hexdigest()
CAND = TAG.endswith("_candidate")          # UP-018: separate review proof with the Portland Front Page candidate in slot 1
CANDPNG = P / (("page-1-portland/v003/issue_001_page_1_portland_candidate_v003.png" if TAG.startswith("up019b") else "page-1-portland/v002/issue_001_page_1_portland_candidate_v002.png") if TAG.startswith("up019") else "page-1-portland/v001/issue_001_page_1_portland_candidate.png")
paths = {1: CANDPNG if CAND else GOLD}
p2 = P / "pages-2-3/issue_001_page_2_city_beat.png"; paths[2] = p2
for n in range(3, 11): paths[n] = E.proof_png(n)
imgs = {}
for n, f in paths.items():
    im = Image.open(f).convert("RGB")
    imgs[n] = im.resize((2112, 3264), Image.LANCZOS) if im.size != (2112, 3264) else im
# change report vs the UP-015 baseline (page files as handed to Figma, built from commit edc079f)
import csv
base = {}
for r in csv.DictReader(open(ROOT / "issues/issue_001/figma-handoff/MANIFEST.csv")):
    m = r["path"]
    if m.startswith("02_Existing_Issue_001/pages_png/p"): base[int(m.split("/")[-1][1:3])] = (m, r["sha256"])
rows = []
for n in range(1, 11):
    if n == 1 and CAND:
        rows.append((1, False, 100.0, None)); continue   # different page entirely (candidate)
    same = sha(paths[n]) == base[n][1]; bb = None; pc = 0.0
    if not same:
        o = Image.open(ROOT / "issues/issue_001/figma-handoff/_generated/UP-015_FIGMA_HANDOFF" / base[n][0]).convert("RGB")
        A_, B_ = np.asarray(o, np.float32), np.asarray(imgs[n], np.float32)
        if TAG == "up016c" and n in (8, 9):   # press grain is re-rolled globally by any BG change: compare 32 px block means instead of raw pixels
            k = 32; A_, B_ = [x[:x.shape[0] // k * k, :x.shape[1] // k * k].reshape(x.shape[0] // k, k, x.shape[1] // k, k, 3).mean((1, 3)) for x in (A_, B_)]
            d = np.abs(A_ - B_).max(axis=2); ys, xs = np.where(d > 40); pc = float((d > 40).mean() * 100)
            if len(xs): bb_ = (int(xs.min() * k / 2112 * 792), int(ys.min() * k / 3264 * 1224), int((xs.max() + 1) * k / 2112 * 792), int((ys.max() + 1) * k / 3264 * 1224))
            else: bb_ = None
        else:
            d = np.abs(A_ - B_).max(axis=2); ys, xs = np.where(d > 40); pc = float((d > 40).mean() * 100); bb_ = None
        if bb_ is not None or (TAG == 'up016c' and n in (8, 9)): bb = bb_
        elif len(xs): bb = (int(xs.min() / 2112 * 792), int(ys.min() / 3264 * 1224), int(xs.max() / 2112 * 792), int(ys.max() / 3264 * 1224))
    rows.append((n, same, pc, bb))
pdf = GEN / ("issue_001_integration_proof_" + TAG + ".pdf")
imgs[1].save(pdf, "PDF", resolution=192.0, save_all=True, append_images=[imgs[i] for i in range(2, 11)], quality=95)
W, H = 400, 620; sheet = Image.new("RGB", (W * 5 + 60, H * 2 + 50), (30, 28, 24)); dr = ImageDraw.Draw(sheet)
for n in range(1, 11):
    t = imgs[n].resize((W, H), Image.LANCZOS); x = 10 + ((n - 1) % 5) * (W + 10); y = 10 + ((n - 1) // 5) * (H + 20); sheet.paste(t, (x, y)); dr.text((x + 4, y + H + 3), f"PAGE {n}", fill=(230, 220, 190))
sheet.save(GEN / ("issue_001_integration_proof_" + TAG + "_contact_sheet.jpg"), quality=88)
names = {1: (("Front Page: Portland CANDIDATE " + ("v003" if TAG.startswith("up019b") else "v002" if TAG.startswith("up019") else "v001") + " (review only; Golden Image still locked)") if CAND else "Front Page (Golden Image, locked)"), 2: "City Beat", 3: "Crime & Neighborhood Watch", 4: "Editorial & Opinion", 5: "Arts, Music & Entertainment", 6: "Business & Neighborhood Life", 7: "Community & Classifieds", 8: "Puzzle Dojo (styled)", 9: "Puzzle Dojo (styled)", 10: "Back Page"}
changed = {8: "UP-016C D2/D3: thin masthead rule #171812 -> #8C2118; footer strip #171812 -> #143F2C (styled-v1 overlay). Protected ink layer 0 px different; block-mean metric (grain re-rolls).", 9: "UP-016C D2/D3 (same two colours). Approved ad slot regions 0 px different.", 2: "Neighborhood Notes item BEFORE THE CITY IS READY: HQ-accepted wording (At Zory\u2019s Donuts ...) applied via versioned revision; article only, Tony\u2019s Donuts ads untouched (UP-016A).", 6: "Lead dek: Shamos-family/institution/Italian-sandwich claim and the ownership/reputation sentence removed (subtractive; accepted by HQ in UP-016A; content/business_spotlights/revisions/BSP-002.up016.json). Nothing else on the page changed."}
if TAG.startswith("up018") or TAG.startswith("up019"):
    changed.update({4: "UP-018 ER-07/08: Reader Poll now uses the shared instruction, green-lamp community room drop box and 'Informal reader poll. Unofficial and nonbinding.'",
        5: "UP-018 ER-05/06/07: GAP tags removed; relative schedules at established fictional locations (proposed wording); POL-012 on the shared poll frame.",
        6: "UP-018 ER-07/08: POL-013 on the shared poll frame. BSP-002 / LTR-010 unchanged (ER-10 hold).",
        7: "UP-018 ER-05/06/07: principal Community Calendar (CAL-001/002/011/020) with relative schedules; POL-017 on the shared poll frame.",
        10: "UP-018 ER-05/06/07/09/12: calendar, next-issue box and two polls removed; Sewer Cap No. 002 labelled placeholder (AD-P10-01), proposed lore note, reserved collector-feature space."})
    if TAG.startswith("up019"):
        changed.update({2: "UP-019 sec.7: development language removed from the weather line, Harbor Steps notice and delay note; provenance moved to the publication notice.",
            3: "UP-019: no visible change (rendered pixels identical). The HTML master was rebuilt and now embeds the same fonts as the other pages. The 'Confirmed' wording change applies to the Front Page candidate only.",
            5: "UP-019 sec.5/6: 'Closing Time, Together' integrated, CAL-050 in the arts listing, invitation printed once per box, AD-P05-01 slot and ads kept.",
            6: "UP-019 sec.3/4: Harbor Wrap & Roll replaces the Quality Shop feature and quotation (ER-10 closed); The Wandering Gull Tap replaces the Great Lost Bear feature.",
            7: "UP-019 sec.6: invitation line printed once in the principal Community Calendar box.",
            10: "UP-019 sec.8: Portland Harbor No. 002 frame, polished collector lore, Field Notes feature, publication notice; no working title."})
        if CAND: changed[1] = "UP-019 sec.2: SEPARATE Portland Front Page candidate " + ("v003 (v002 plus the HQ-accepted AD-P01-01 v001 art)" if TAG.startswith("up019b") else "v002") + " (HQ visual approval required). Not the authoritative Page One."
    elif CAND: changed[1] = "UP-018 ER-01/02/03/04: SEPARATE Portland Front Page candidate v001 (HQ visual approval required). Not the authoritative Page One."
L = [("# " + ("UP-019" if TAG.startswith("up019") else "UP-018") + " page-by-page change report (editorial closure" + (", Portland Front Page CANDIDATE in slot 1)" if CAND else ")") if TAG.startswith("up018") or TAG.startswith("up019") else "# UP-016C page-by-page change report (Figma integration closed)" if TAG == "up016c" else "# UP-016 page-by-page change report (INTERIM integration proof)"), "", ("**UP-018:** editorial closure applied on top of UP-017 (91bf82f) and the closed Figma integration. Page 1 in the authoritative proof is the permanently locked Golden Image; a separate `_candidate` proof substitutes the Portland Front Page candidate v001, which needs HQ visual approval. Review proof only: not print-ready, not a publication approval; ER-10 (Quality Shop quotation) is UNRESOLVED and blocks publication." if TAG.startswith("up018") else "**UP-016C:** Figma design integration is complete (UP-016B recovered the native file; the only accepted design deltas were the two Page 8-9 decorative colours, now applied through the production builders). UP-016A editorial closure remains applied. This is a review proof only: not print-ready, not a publication approval, not a final-edition proof." if TAG == "up016c" else "**Interim:** the consolidated Figma handoff (ten-page contact sheet, layout refinements, editable candidates) has NOT been received, so Figma layout refinements are not applied. UP-016A editorial closure IS applied (Page 2 accepted wording; Page 6 subtractive revision). This proof is the current production state plus the one nonblocked editorial correction. It is not a final-edition proof, not print-ready and not a publication approval."), "",
     "Method: SHA-256 of each page file is compared with the UP-015 baseline (the page files handed to Figma, built from commit edc079f); pages whose hash differs are pixel-compared (share of pixels differing by more than 40/255).", "",
     "| Page | Department | File identical to UP-015 baseline | Area changed | Changed region (pt) | Change |", "|---|---|---|---|---|---|"]
for n, same, pc, bb in rows:
    L.append(f"| {n} | {names[n]} | {'YES' if same else 'NO'} | {pc:.2f}% | {bb if bb else 'none'} | {changed.get(n, ('No change.' if TAG == 'up016c' or TAG.startswith('up018') else 'No change. Figma refinements pending receipt.') if n != 1 else 'None. Page One locked (resampled for the proof only).')} |")
L += ["", "Page 1 is resampled from 1024x1536 to the 2112x3264 proof size (stretch to fit, as in UP-012A); the Golden Image file is untouched.", "Pages 8-9 are the current styled renders (validators below); Page 2 differs only by the UP-019 copy edits where listed (B2 remains provisional; fog illustration remains a proof crop).", "",
      "Output files (git-ignored build output, regenerate with tools/build_integration_proof.py): " + ", ".join(f"`{p.name}`" for p in (pdf, GEN / ('issue_001_integration_proof_' + TAG + '_contact_sheet.jpg'))) + f". Proof PDF SHA-256 `{sha(pdf)}`."]
(OUT / ("CHANGE_REPORT.md" if TAG == "up016" else f"CHANGE_REPORT_{TAG.upper()}.md")).write_text("\n".join(L) + "\n"); print("\n".join(L))
