"""Rebuild the Windows F2 inputs from the evidence 1:1 crops and compare current vs label-interior preprocessing."""
import sys, json, importlib.util
from pathlib import Path
import numpy as np
from PIL import Image, ImageDraw, ImageFont
repo, ev, out = Path(sys.argv[1]), Path(sys.argv[2]), Path(sys.argv[3])
spec = importlib.util.spec_from_file_location("vps", repo / "tools/validate_puzzle_styled.py")
V = importlib.util.module_from_spec(spec); spec.loader.exec_module(V)
S = V.S
tags = json.loads((ev / "f2_diagnosis.json").read_text(encoding="utf-8"))["tags"]
class Shifted:
    def __init__(s, im, ox, oy): s.im, s.ox, s.oy = im, ox, oy
    def crop(s, b): return s.im.crop((b[0] - s.ox, b[1] - s.oy, b[2] - s.ox, b[3] - s.oy))
out.mkdir(parents=True, exist_ok=True)
rep = []
rows_cur, rows_new, rows_lbl = [], [], []
for i, t in enumerate(tags):
    x, y, w, h = t["box_pt"]
    whole = Image.open(ev / "crops" / f"tag{i}_1to1.png")
    fin = Shifted(whole, int((x - 8) * S), int((y - 4) * S))
    r = {"label": t["text"], "box_pt": t["box_pt"], "crops": []}
    for ci, (ex, ey, sc) in enumerate(V.F2_CROPS):
        cur = V.f2_crop(fin, (x, y, w, h), ex, ey, sc, interior=False)
        evimg = Image.open(ev / "crops" / f"tag{i}_crop{ci}.png")
        same = cur.size == evimg.size and not np.any(np.asarray(cur, int) - np.asarray(evimg, int))
        raw = fin.crop((int((x - ex) * S), int((y - ey) * S), int((x + w + ex) * S), int((y + h + ey) * S))).convert("L")
        a, m = np.asarray(raw), np.asarray(V.f2_label_interior(raw))
        changed = np.where((a != m).any(axis=1))[0]
        dark = (a < V.F2_DARK_LEVEL).mean(axis=1)
        kept = [k for k in range(a.shape[0]) if k not in set(changed.tolist())]
        r["crops"].append({"crop": ci, "ex_ey_scale": [ex, ey, sc], "current_input_identical_to_windows": bool(same),
                           "rows": int(a.shape[0]), "rows_painted_white": changed.tolist(),
                           "max_dark_fraction_kept_rows": round(float(dark[kept].max()), 3),
                           "min_dark_fraction_painted_rows": round(float(dark[changed].min()), 3) if len(changed) else None,
                           "kept_rows_unchanged": bool(np.array_equal(a[kept], m[kept]))})
        if ci == 0:
            new = V.f2_crop(fin, (x, y, w, h), ex, ey, sc)
            cur.save(out / f"tag{i}_crop0_current.png"); new.save(out / f"tag{i}_crop0_label_interior.png")
            rows_cur.append(cur); rows_new.append(new); rows_lbl.append(whole)
    rep.append(r)
(out / "f2_label_interior_comparison.json").write_text(json.dumps(rep, indent=1, ensure_ascii=False) + "\n", encoding="utf-8")

def sheet(scale, name):
    pad, cap = 12, 18
    cols = [("Rendered label, 1:1 (Windows run)", rows_lbl, 1), ("Current F2 OCR input (crop 0)", rows_cur, 1), ("Label-interior F2 OCR input (crop 0)", rows_new, 1)]
    ims = [[im.convert("RGB").resize((im.width * scale // 2 if k else im.width * scale, im.height * scale // 2 if k else im.height * scale), Image.NEAREST) for im in lst] for k, (_, lst, _) in enumerate(cols)]
    W = sum(max(im.width for im in col) for col in ims) + pad * 4
    H = cap + sum(max(col[i].height for col in ims) + pad for i in range(len(tags))) + pad
    sh = Image.new("RGB", (W, H), "white"); d = ImageDraw.Draw(sh)
    xo = pad
    for k, col in enumerate(ims):
        d.text((xo, 3), cols[k][0], fill="black"); yo = cap
        for i, im in enumerate(col):
            sh.paste(im, (xo, yo)); yo += max(c[i].height for c in ims) + pad
        xo += max(im.width for im in col) + pad
    sh.save(out / name)
sheet(1, "F2_comparison_actual_size.png"); sheet(4, "F2_comparison_magnified_4x.png")
for r in rep:
    print(r["label"], [(c["crop"], c["current_input_identical_to_windows"], len(c["rows_painted_white"]), c["rows"], c["max_dark_fraction_kept_rows"], c["min_dark_fraction_painted_rows"], c["kept_rows_unchanged"]) for c in r["crops"]])
