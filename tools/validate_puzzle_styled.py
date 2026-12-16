#!/usr/bin/env python3
"""Functional validation of the STYLED Puzzle Dojo Page 8 after visual integration (UP-011).

Repeats the rendered-content and solution checks on what will actually print:
  A. DOM read-back: every grid cell, number, clue, given, letter, word, cipher line and wheel letter that the styled master
     draws is compared with data/*.json (same letters, digits, positions, numbering).
  B. Physical legibility gates (G6) measured from the rendered layout, in points.
  C. No decoration touches solving ink (comic props vs puzzle-ink boxes) and no panel overflows.
  D. Raster read-back: tesseract reads the FINAL press-treated PNG (Sudoku digits, word-search letters, crossword numbers,
     clue text, cipher lines) and the result must match the data; ink-preservation IoU of the treated page vs the clean ink layer.
  E. The solution checks of tools/validate_puzzle_original.py still pass on the same data.
Needs Playwright + tesseract.  `python3 tools/validate_puzzle_styled.py [--rebuild] [--verbose]`
"""
import difflib, json, os, re, subprocess, sys, tempfile
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT / "tools"))
sys.path.insert(0, str(ROOT / "templates/puzzle-dojo/styled-v1"))
D = ROOT / "issues/issue_001/assets/puzzle-dojo/original-v1/data"
OUT = ROOT / "issues/issue_001/production/puzzle-dojo/styled-v1"
GEN = OUT / "_generated"
import numpy as np
from scipy import ndimage as ndi
S = 2112 / 792
results = []


def check(name, ok, detail=""):
    results.append((name, bool(ok), detail))
    return bool(ok)


def load(n):
    return json.loads((D / f"{n}.json").read_text())


def ocr(img, whitelist=None, psm=8):
    from PIL import Image
    with tempfile.NamedTemporaryFile(suffix=".png", delete=False) as t:
        img.save(t.name)
    cfg = ["tesseract", t.name, "stdout", "--psm", str(psm)]
    if whitelist:
        cfg += ["-c", f"tessedit_char_whitelist={whitelist}"]
    out = subprocess.run(cfg, capture_output=True, text=True).stdout.strip()
    os.unlink(t.name)
    return out


def ocr1(img, whitelist):
    """Single glyph/number: psm 8, then 13 if empty (tesseract's psm 10 + whitelist returns blanks on clean crops)."""
    for psm in (8, 13):
        g = ocr(img, whitelist, psm)
        if g:
            return g
    return ""


def prep(final, box_pt, pad=0, scale=4, bin_=True):
    """Crop (pt box) from the final raster, upscale, median-denoise and Otsu-binarize so tesseract sees clean glyphs."""
    import numpy as np
    from PIL import Image, ImageFilter, ImageOps
    x, y, w, h = box_pt
    c = final.crop((int((x - pad) * S), int((y - pad) * S), int((x + w + pad) * S), int((y + h + pad) * S))).convert("L")
    c = c.resize((c.width * scale, c.height * scale), Image.LANCZOS).filter(ImageFilter.MedianFilter(5))
    a = np.asarray(c)
    hist, _ = np.histogram(a, bins=256, range=(0, 256))
    tot, sumB, wB, best, thr = a.size, 0.0, 0, 0.0, 128
    sm = float((np.arange(256) * hist).sum())
    for t in range(256):
        wB += hist[t]
        if wB == 0 or wB == tot:
            continue
        sumB += t * hist[t]
        mB, mF = sumB / wB, (sm - sumB) / (tot - wB)
        v = wB * (tot - wB) * (mB - mF) ** 2
        if v > best:
            best, thr = v, t
    bw = Image.fromarray(((a > thr) * 255).astype("uint8"))
    return ImageOps.expand(bw, border=30, fill=255)


# F2 label-interior preprocessing (HQ F2 Diagnostic Disposition, 2026-12-16).
# A header tag's element box is taller than its cream label: on the Windows render it reaches about 3.6 pt below the
# baseline, through the label's bottom border and into the dark panel.  Autocontrast turned that strip into a solid
# black bar fused to the glyph bottoms, which is what made tesseract drop or misread thin glyphs (the lone "1", the
# first letter).  Only rows that are dark across the crop and contiguous with its top or bottom edge are painted
# paper-white; glyph rows (at most about half dark) are never touched, and nothing is substituted or re-scored.
F2_DARK_LEVEL = 90         # grey level below which a pixel counts as border or panel ink
F2_DARK_ROW = 0.6          # a row this dark across the crop is border or panel, not lettering (glyph rows measure <= 0.52)
F2_EDGE_LIMIT = 0.4        # never paint more than 40% of the crop from one edge; a longer dark run leaves the crop unchanged


def f2_label_interior(c):
    """Return the greyscale crop `c` with border/panel rows touching its top or bottom edge painted white (255)."""
    from PIL import Image
    a = np.asarray(c.convert("L")).copy()
    h = a.shape[0]
    dark = (a < F2_DARK_LEVEL).mean(axis=1) >= F2_DARK_ROW
    bot = h
    while bot > 0 and dark[bot - 1]:
        bot -= 1
    top = 0
    while top < h and dark[top]:
        top += 1
    if 0 < h - bot <= F2_EDGE_LIMIT * h and bot >= h / 2:
        a[bot:] = 255
    if 0 < top <= F2_EDGE_LIMIT * h and top <= h / 2:
        a[:top] = 255
    return Image.fromarray(a)


F2_CROPS = ((2, 0, 2), (1, 0, 2), (2, 0, 3), (3, -1, 3), (1.5, 0, 2.5), (2.5, 0, 2))


def f2_crop(final, box_pt, ex, ey, sc, interior=True):
    """The F2 OCR input for one header tag: pt crop, label-interior masking, upscale, autocontrast, white border."""
    from PIL import Image, ImageOps
    x, y, w, h = box_pt
    c = final.crop((int((x - ex) * S), int((y - ey) * S), int((x + w + ex) * S), int((y + h + ey) * S))).convert("L")
    if interior:
        c = f2_label_interior(c)
    c = ImageOps.autocontrast(c.resize((int(c.width * sc), int(c.height * sc)), Image.LANCZOS), cutoff=2)
    return ImageOps.expand(c, border=25, fill=255)


def main():
    verbose = "--verbose" in sys.argv
    import render_layers as RL, compose_press as CP
    from PIL import Image, ImageOps
    import numpy as np
    html = OUT / "issue_001_page_8_puzzle_dojo_styled.html"
    final_png = GEN / "issue_001_page_8_puzzle_dojo_styled.png"
    facts_f = GEN / "p8.facts.json"
    if "--rebuild" in sys.argv or not (final_png.exists() and facts_f.exists()):
        import build_html
        (OUT).mkdir(parents=True, exist_ok=True)
        html.write_text(build_html.build("Puzzle Dojo styled - Page 8", build_html.page8()))
        CP.build(8, "stronger")
    facts = json.loads(facts_f.read_text())
    pz = facts["pz"]
    by = lambda k: [e for e in pz if e["k"] == k]
    xw, su, ns, pc = load("crossword"), load("sudoku"), load("neighborhood_search"), load("pizza_cipher")

    # ---------------- A. DOM read-back
    cells = {(int(e["r"]), int(e["c"])) for e in by("xw-cell")}
    want = {(r, c) for r, row in enumerate(xw["grid"]) for c, ch in enumerate(row) if ch != "#"}
    check("A1 crossword: drawn cells == white cells of the data grid", cells == want, f"{len(cells)} vs {len(want)}")
    nums = {(int(e["r"]), int(e["c"])): int(e["n"]) for e in by("xw-num")}
    wantn = {(e["row"] - 1, e["col"] - 1): e["number"] for e in xw["entries"]}
    check("A2 crossword: printed square numbers == data numbering (position and value)", nums == wantn)
    cl = {(e["d"], int(e["n"])): e for e in by("clue")}
    ok = all((en["dir"], en["number"]) in cl and cl[(en["dir"], en["number"])]["text"] == f"{en['number']}. {en['clue']} ({len(en['answer'])})" for en in xw["entries"]) and len(cl) == len(xw["entries"])
    check("A3 crossword: every clue printed verbatim with its number and length, none extra", ok)
    su_g = {(int(e["r"]), int(e["c"])): e["text"] for e in by("su-given")}
    want_su = {(r, c): ch for r, row in enumerate(su["givens"]) for c, ch in enumerate(row) if ch != "."}
    check("A4 sudoku: printed givens == data givens", su_g == want_su, f"{len(su_g)} vs {len(want_su)}")
    letters = {(int(e["r"]), int(e["c"])): e["text"] for e in by("ns-letter")}
    check("A5 word search: all 180 printed letters == data grid", letters == {(r, c): ch for r, row in enumerate(ns["grid"]) for c, ch in enumerate(row)})
    check("A6 word search: printed word list == data words", sorted(e["text"] for e in by("ns-word")) == sorted(ns["words"]))
    rule = " ".join(e["text"] for e in by("ns-rule"))
    check("A7 word search: rule printed (first unused letter, left to right, rows top to bottom)", all(t in rule for t in ("first", "unused", "left to right", "top to bottom", "16 words")))
    check("A8 word search: no premarked message letters (no marker elements)", not any("mark" in e["k"] for e in pz))
    check("A9 cipher: printed ciphertext lines == data", [e["text"] for e in by("cipher-line")] == pc["ciphertext_lines"])
    instr = " ".join(e["text"] for e in by("cipher-instr"))
    check("A10 cipher: direction, example and spaces rule printed", "three slices backward" in instr and "S" in instr and "P" in instr and "K" in instr and "H" in instr and "spaces" in instr)
    wl = sorted(by("wheel-letter"), key=lambda e: int(e["i"]))
    check("A11 cipher wheel: letters A..Z in order", "".join(e["text"] for e in wl) == "ABCDEFGHIJKLMNOPQRSTUVWXYZ")
    dec = ["".join(chr((ord(ch) - 65 - 3) % 26 + 65) if ch.isalpha() else ch for ch in t) for t in pc["ciphertext_lines"]]
    check("A12 cipher: printed text decodes (shift 3) to the key", dec == pc["plaintext_lines"], str(dec))

    # ---------------- B. legibility gates (points)
    sz = lambda k: min((e["size_pt"] for e in by(k)), default=0)
    cellmin = lambda k: min((min(e["box"][2], e["box"][3]) for e in by(k)), default=0)
    su_lines = by("su-line")
    su_cell = (max(e["box"][0] for e in su_lines) - min(e["box"][0] for e in su_lines)) / 9
    ns_lines = [e for e in by("ns-frame")][0]["box"]
    G = [("crossword cell >= 20 pt", cellmin("xw-cell"), 20), ("crossword number >= 5.5 pt", sz("xw-num"), 5.5), ("clue text >= 7.5 pt", sz("clue"), 7.5),
         ("sudoku cell >= 20 pt", su_cell, 20), ("sudoku digit >= 14 pt", sz("su-given"), 14),
         ("word-search cell >= 11.5 pt", ns_lines[2] / len(ns["grid"][0]), 11.5), ("word-search letter >= 8 pt", sz("ns-letter"), 8),
         ("cipher text >= 14 pt", sz("cipher-line"), 14), ("cipher instruction >= 9 pt", sz("cipher-instr"), 9), ("wheel letter >= 12 pt", sz("wheel-letter"), 12)]
    for n, v, t in G:
        check(f"B {n}", v >= t, f"{v:.2f}")

    # ---------------- C. layout integrity
    over = [(p["name"], p["over_h"], p["over_w"]) for p in facts["panels"] if p["over_h"] > 1 or p["over_w"] > 1]
    check("C1 no panel content overflows its panel", not over, str(over))
    check("C2 clue block auto-fit did not overflow", all(not a["over"] for a in facts["auto"]))
    import build_html
    inkbox = [e["box"] for e in pz if e["k"] in ("xw-cell", "su-line", "ns-frame", "cipher-line", "cipher-instr", "wheel-slice", "wheel-letter", "clue", "ns-word", "su-given")]
    hits = []
    for it in build_html.PAGE8_DECOR:
        r = it["r"] * 1.5
        for (x, y, w, h) in inkbox:
            if x - r < it["x"] < x + w + r and y - r < it["y"] < y + h + r:
                hits.append((it["type"], it["x"], it["y"]))
                break
    check("C3 no comic prop touches a solving-ink element", not hits, str(hits))

    # ---------------- D. raster read-back of the FINAL treated PNG
    final = Image.open(final_png).convert("RGB")
    sl = su_lines
    sx, sy = min(e["box"][0] for e in sl), min(e["box"][1] for e in sl)
    bad = []
    for r in range(9):
        for c in range(9):
            box = (sx + (c + .5) * su_cell - 7.5, sy + (r + .5) * su_cell - 8.5, 15, 17)
            raw = np.asarray(final.crop((int(box[0] * S), int(box[1] * S), int((box[0] + box[2]) * S), int((box[1] + box[3]) * S))).convert("L"))
            if (raw < 110).sum() < 25:          # no ink in the cell: it must be a blank in the data
                got = ""
            else:
                got = ocr1(prep(final, box), "123456789")[:1]
            if got != (su["givens"][r][c] if su["givens"][r][c] != "." else ""):
                bad.append((r, c, got))
    check("D1 OCR of the printed Sudoku (81 cells) == data givens/blanks", not bad, str(bad[:6]))
    bad = []
    for e in by("ns-letter"):
        x, y, w, h = e["box"]
        cx, cy = x + w / 2, y + h / 2
        got = ocr1(prep(final, (cx - 7, cy - 8, 14, 16)), "ABCDEFGHIJKLMNOPQRSTUVWXYZ")[:1]
        if got != e["text"]:
            # tesseract cannot read a lone vertical bar (I) or separates G/6: fall back to a glyph-shape test on the ink itself
            ink = np.asarray(final.crop((int((cx - 7) * S), int((cy - 8) * S), int((cx + 7) * S), int((cy + 8) * S))).convert("L")) < 120
            ys, xs = np.where(ink)
            if len(xs) and (xs.max() - xs.min() + 1) < 0.3 * (ys.max() - ys.min() + 1) and ndi.label(ink)[1] == 1:
                got = "I"
            elif got in ("6", "0") and e["text"] in ("G", "O"):
                got = e["text"] if ocr(prep(final, (cx - 7, cy - 8, 14, 16)), None, 10).strip() in ("G", "O", "Q") else got
        if got != e["text"]:
            bad.append((e["r"], e["c"], e["text"], got))
    acc = 1 - len(bad) / 180
    check("D2 OCR of the printed word-search grid: >= 98% of 180 letters read correctly", acc >= 0.98, f"{acc:.1%} bad={bad[:8]}")
    bad = []
    for e in by("xw-num"):
        x, y, w, h = e["box"]
        hit = False
        for dx, dy, dw, dh, sc, psm in ((0, 0, 0, 0, 8, 7), (.5, .4, -.5, -.4, 8, 8), (0, 0, 0, 0, 6, 13), (.3, .2, -.3, -.2, 8, 7), (-.4, -.3, .8, .6, 8, 7)):
            if ocr(prep(final, (x + dx, y + dy, w + dw, h + dh), scale=sc), "0123456789", psm) == e["n"]:
                hit = True
                break
        if not hit:
            bad.append((e["n"], ""))
    acc = 1 - len(bad) / len(by("xw-num"))
    check("D3 OCR of crossword square numbers: >= 95% read correctly", acc >= 0.95, f"{acc:.1%} bad={bad}")
    clue_box = [p for p in facts["panels"] if p["name"] == "CLUES"][0]["box"]
    txt = ocr(prep(final, (clue_box[0] + 8, clue_box[1] + 24, clue_box[2] - 16, clue_box[3] - 28), scale=2), None, 6)
    words = re.findall(r"[A-Za-z']{4,}", " ".join(e["clue"] for e in xw["entries"]))
    got = set(re.findall(r"[A-Za-z']{4,}", txt))
    rec = sum(1 for w in words if w in got) / len(words)
    check("D4 OCR of the clue panel recovers >= 90% of clue words", rec >= 0.90, f"{rec:.1%}")
    lines = []
    for e in by("cipher-line"):
        x, y, w, h = e["box"]
        reads = [re.sub(r" +", " ", re.sub(r"[^A-Z ]", "", ocr(prep(final, (x - 2, y - 2, w + 4, h + 4), scale=2), "ABCDEFGHIJKLMNOPQRSTUVWXYZ ", psm))).strip() for psm in (7, 6, 13)]
        lines.append(reads)
    norm = lambda t: t.replace("Q", "O")   # tesseract cannot tell this font's detached Q tail from O: Q is verified separately (D5b)
    check("D5 OCR of the printed ciphertext (best of psm 7/6/13 per line, Q~O) == data", all(norm(t) in [norm(x) for x in rd] for rd, t in zip(lines, pc["ciphertext_lines"])), str(lines))
    tails_ok = True
    detail = []
    for e, t in zip(by("cipher-line"), pc["ciphertext_lines"]):
        x, y, w, h = e["box"]
        g = np.asarray(final.crop((int((x - 2) * S), int((y - 3) * S), int((x + w + 2) * S), int((y + h + 6) * S))).convert("L")) < 120
        lab, n = ndi.label(g)
        boxes = ndi.find_objects(lab)
        hts = [b[0].stop - b[0].start for b in boxes]
        big = [b for b, hh in zip(boxes, hts) if hh >= 0.5 * max(hts)]
        base = int(np.median([b[0].stop for b in big]))
        tails = [b for b, hh in zip(boxes, hts) if hh < 0.4 * max(hts) and b[0].start >= base - 2 and 4 <= (b[1].stop - b[1].start) <= 1.2 * max(b[1].stop - b[1].start for b in big)]
        detail.append((t.count("Q"), len(tails)))
        tails_ok &= len(tails) == t.count("Q")
    check("D5b every printed Q has its tail (detached stroke below the baseline), and O has none", tails_ok, str(detail))
    # ink preservation: ink pixels of the clean ink layer vs of the treated final inside every puzzle box
    ink = np.asarray(Image.open(GEN / "p8.ink.png").convert("L")) < 110
    fin = np.asarray(final.convert("L")) < 110
    ious = []
    for (x, y, w, h) in [b for k, b in ((e["k"], e["box"]) for e in pz if e["k"] in ("clue", "ns-word", "cipher-line", "cipher-instr"))]:
        a = ink[int(y * S):int((y + h) * S), int(x * S):int((x + w) * S)]
        b = fin[int(y * S):int((y + h) * S), int(x * S):int((x + w) * S)]
        if a.sum() > 30:
            ious.append((a & b).sum() / max((a | b).sum(), 1))
    check("D6 ink preservation: treated page keeps >= 80% IoU of the clean ink in text blocks", np.mean(ious) >= 0.80, f"mean IoU {np.mean(ious):.2f} over {len(ious)} blocks")

    # ---------------- E. solution checks on the same data
    r = subprocess.run([sys.executable, str(ROOT / "tools/validate_puzzle_original.py")], capture_output=True, text=True)
    # ---- F: UP-012A readability, contrast and active Pizza Cipher rendering
    import math
    def lin(c):
        c = c / 255.0
        return np.where(c <= .03928, c / 12.92, ((c + .055) / 1.055) ** 2.4)
    Yl = lambda a: .2126 * lin(a[..., 0]) + .7152 * lin(a[..., 1]) + .0722 * lin(a[..., 2])
    arr = np.asarray(final.convert("RGB")).astype(float)
    ratios = {}
    for k in ("clue", "xw-num", "su-given", "ns-letter", "ns-word", "cipher-line", "cipher-instr", "wheel-letter", "hdr-tag"):
        ds, ps = [], []
        for e in by(k)[:80]:
            x, y, w, h = e["box"]
            c = arr[int(y * S):int((y + h) * S), int(x * S):int((x + w) * S)]
            if c.size:
                L = Yl(c); ds.append(np.percentile(L, 3)); ps.append(np.percentile(L, 85))
        if ds:
            ratios[k] = round(float((np.median(ps) + .05) / (np.median(ds) + .05)), 1)
    check("F1 contrast ratio (paper vs ink, WCAG formula) >= 10:1 for every solving-ink category", all(v >= 10 for v in ratios.values()) and len(ratios) >= 8, str(ratios))
    tags = by("hdr-tag")
    badt = []
    conf = str.maketrans("ILGOSZ", "11605 2".replace(" ", ""))   # OCR confusables for letter-spaced display caps: I/1, L/1, G/6, O/0, S/5, Z/2
    norm_t = lambda t: re.sub(r"[^A-Z0-9]", "", t.upper()).translate(conf)
    for e in tags:
        x, y, w, h = e["box"]
        hit = False
        for ex, ey, sc in F2_CROPS:
            if difflib.SequenceMatcher(None, norm_t(ocr(f2_crop(final, (x, y, w, h), ex, ey, sc), None, 7)), norm_t(e["text"])).ratio() >= 0.9:
                hit = True
                break
        if not hit:
            badt.append(e["text"])
    check("F2 panel-header tags read back by OCR (best of 6 label-interior crops, similarity >= 0.9; I/1 L/1 G/6 O/0 S/5 confusables folded)", len(tags) >= 4 and not badt, f"{len(tags)} tags, bad={badt}")
    dec = ["".join(chr((ord(ch) - 65 - pc["shift"]) % 26 + 65) if ch.isalpha() else ch for ch in ln) for ln in pc["ciphertext_lines"]]
    check("F3 active Pizza Cipher: the ciphertext printed on the page (D5/D5b) decodes with the wheel's shift to the plaintext", dec == pc["plaintext_lines"] and pc["shift"] == 3 and "3 SLICES" in " ".join(e["text"] for e in by("wheel-hub")), f"{pc['ciphertext_lines']} -> {dec}")
    wl = sorted(by("wheel-letter"), key=lambda e: int(e["i"]))
    ctr = (np.mean([e["box"][0] + e["box"][2] / 2 for e in wl]), np.mean([e["box"][1] + e["box"][3] / 2 for e in wl]))
    ang = [math.degrees(math.atan2(e["box"][1] + e["box"][3] / 2 - ctr[1], e["box"][0] + e["box"][2] / 2 - ctr[0])) % 360 for e in wl]
    steps = [((ang[(j + 1) % 26] - ang[j]) % 360) for j in range(26)]
    check("F4 wheel letters A-Z run in one rotational direction at equal 13.85-degree steps (+-1.5)", len(wl) == 26 and [e["text"] for e in wl] == [chr(65 + j) for j in range(26)] and all(abs(t - 360 / 26) < 1.5 for t in steps), f"steps min/max {min(steps):.2f}/{max(steps):.2f}")
    okw = 0
    for e in wl:
        x, y, w, h = e["box"]; cx, cy = x + w / 2, y + h / 2
        raw = ocr1(prep(final, (cx - 5.5, cy - 7.5, 11, 15)), "ABCDEFGHIJKLMNOPQRSTUVWXYZ")[:1]
        if raw == e["text"]:
            okw += 1
        elif e["text"] == "I":
            ink = np.asarray(final.crop((int((cx - 5.5) * S), int((cy - 7.5) * S), int((cx + 5.5) * S), int((cy + 7.5) * S))).convert("L")) < 120
            ys_, xs_ = np.where(ink)
            okw += int(len(xs_) > 0 and (xs_.max() - xs_.min() + 1) < 0.35 * (ys_.max() - ys_.min() + 1))
    check("F5 printed wheel letters read back by OCR (letters on the rotated wheel; >= 24 of 26)", okw >= 24, f"{okw}/26")
    check("E1 tools/validate_puzzle_original.py (solutions, uniqueness, extraction, cipher) still passes", r.returncode == 0, r.stdout.strip().splitlines()[-1] if r.stdout else r.stderr[-200:])

    fails = [x for x in results if not x[1]]
    for name, ok, detail in results:
        if verbose or not ok:
            print(("PASS " if ok else "FAIL ") + name + (f"  [{detail}]" if detail else ""))
    print(f"{len(results) - len(fails)}/{len(results)} checks passed")
    return 1 if fails else 0


if __name__ == "__main__":
    sys.exit(main())
