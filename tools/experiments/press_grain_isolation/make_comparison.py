#!/usr/bin/env python3
"""RPR-002 evidence (UP-019): side-by-side crops of the production vs isolated press treatment on the same page render, for later paper/ink calibration.
Not wired into any build; writes only to comparison_up019/. Usage: python make_comparison.py [page.png]"""
import importlib.util, sys
from pathlib import Path
from PIL import Image, ImageDraw
HERE = Path(__file__).resolve().parent; ROOT = HERE.parents[2]; OUT = HERE / "comparison_up019"
SRC = Path(sys.argv[1]) if len(sys.argv) > 1 else ROOT / "issues/issue_001/production/pages-5-10/_generated/issue_001_page_7_community_classifieds.png"
def load(n, p):
    s = importlib.util.spec_from_file_location(n, p); m = importlib.util.module_from_spec(s); sys.modules[n] = m; s.loader.exec_module(m); return m
sys.path.insert(0, str(ROOT / "templates/newspaper-pages"))
prod = load("pt_prod", ROOT / "templates/newspaper-pages/press_treatment.py"); iso = load("pt_iso", HERE / "press_treatment_isolated.py")
base = Image.open(SRC).convert("RGB"); OUT.mkdir(exist_ok=True)
A = prod.treat(base, "restrained_b2"); B = iso.treat(base, "restrained_b2")
W, H = base.size
regions = {"masthead_paper_and_type": (0.05, 0.03, 0.65, 0.17), "body_text_and_rule": (0.05, 0.45, 0.50, 0.57), "ad_and_art_edge": (0.05, 0.20, 0.65, 0.33)}
rows = []
for name, (x0, y0, x1, y1) in regions.items():
    box = (int(x0 * W), int(y0 * H), int(x1 * W), int(y1 * H))
    ca, cb, cu = A.crop(box), B.crop(box), base.crop(box)
    w, h = ca.size; row = Image.new("RGB", (w * 3 + 40, h + 44), (236, 228, 205)); d = ImageDraw.Draw(row)
    for i, (lab, c) in enumerate((("UNTREATED", cu), ("PRODUCTION B2", ca), ("ISOLATED (experiment)", cb))):
        row.paste(c, (i * (w + 20), 44)); d.text((i * (w + 20) + 6, 14), f"{name}: {lab}", fill=(20, 20, 20))
    row.save(OUT / f"{name}.png"); rows.append(row)
(OUT / "README.md").write_text(f"# RPR-002 comparison crops (UP-019)\n\nSource render `{SRC.relative_to(ROOT)}`, profile restrained_b2, same seed. Left to right: untreated, production treatment, isolated-stream experiment. Same tone/layout code path; only the grain realisation differs. Evidence for later paper/ink calibration. The experiment is not promoted and no production file was changed.\n", encoding="utf-8")
print("wrote", [r for r in sorted(p.name for p in OUT.glob('*.png'))])
