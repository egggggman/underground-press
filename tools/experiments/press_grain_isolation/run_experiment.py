#!/usr/bin/env python3
"""RPR-002 experiment: does isolating the paper-flatten RNG make press grain spatially stable under a local edit?

Treats a real page render (Page 7 by default) and a copy with a small local edit, once with the production treatment and once
with the isolated experimental copy. Writes RESULT.md beside this file. Nothing here is wired into any build."""
import importlib.util
import sys
from pathlib import Path

import numpy as np
from PIL import Image

HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[2]
PROFILE = "restrained_b2"
SRC = Path(sys.argv[1]) if len(sys.argv) > 1 else ROOT / "issues/issue_001/production/pages-5-10/_generated/issue_001_page_7_community_classifieds.png"


def load(name, path):
    spec = importlib.util.spec_from_file_location(name, path); m = importlib.util.module_from_spec(spec); sys.modules[name] = m; spec.loader.exec_module(m); return m


def main() -> int:
    sys.path.insert(0, str(ROOT / "templates/newspaper-pages"))
    prod = load("pt_prod", ROOT / "templates/newspaper-pages/press_treatment.py")
    iso = load("pt_iso", HERE / "press_treatment_isolated.py")
    base = Image.open(SRC).convert("RGB")
    edited = base.copy(); a = np.asarray(edited).copy()
    h, w = a.shape[:2]
    y0, x0 = int(h * .06), int(w * .30)                    # bare masthead paper area: a 240x60 px ink block (changes the paper-mask size)
    a[y0:y0 + 60, x0:x0 + 240] = (23, 24, 18)
    edited = Image.fromarray(a)
    out = {}
    for tag, m in (("production", prod), ("isolated", iso)):
        A = np.asarray(m.treat(base, PROFILE), np.int16); B = np.asarray(m.treat(edited, PROFILE), np.int16)
        dm = np.abs(A - B).max(axis=2)
        d = dm > 0; d4 = dm > 4
        out[tag] = (int(d.sum()), float(d.mean() * 100), A, int(d4.sum()), float(d4.mean() * 100))
    mad = float(np.abs(out["production"][2] - out["isolated"][2]).mean())
    L = ["# RPR-002 experiment result", "", f"Input `{SRC.relative_to(ROOT)}` ({w}x{h}); local edit: 240x60 px ink block in bare paper; profile `{PROFILE}`.", "",
         "| treatment | pixels changed (any difference) | % of page | pixels changed by more than 4/255 | % of page |", "|---|---|---|---|---|"]
    for k in ("production", "isolated"):
        L.append(f"| {k} | {out[k][0]:,} | {out[k][1]:.3f}% | {out[k][3]:,} | {out[k][4]:.3f}% |")
    L += ["", f"Mean absolute difference between the production and isolated treatments of the same unedited page: {mad:.2f}/255 (grain realisation differs; tone and layout are the same code path).",
          "", "Interpretation: if `isolated` changes only a small area around the edit, grain is spatially stable and Page 8-9 style edits would no longer re-roll the whole sheet.",
          "Not promoted: B2 and all comparison samples are unchanged and any switch needs HQ visual approval."]
    (HERE / "RESULT.md").write_text("\n".join(L) + "\n"); print("\n".join(L))
    return 0


if __name__ == "__main__":
    sys.exit(main())
