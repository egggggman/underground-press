"""UP-013: reproduce the original protected-region dilation failure and verify the corrected module.
Runs tests/test_press_treatment.py against (1) press_treatment.py as committed in 076dafe (UP-007 checkpoint, contains
`binary_dilation(protect, iterations=0)`) and (2) the current working-tree module. Exit 0 only if the legacy module FAILS the
dilation tests and the current module PASSES all of them."""
import os, re, subprocess, sys, tempfile
from pathlib import Path
ROOT = Path(__file__).resolve().parents[1]
REL = "templates/newspaper-pages/press_treatment.py"
LEGACY = "076dafe"


def run(dirpath):
    env = dict(os.environ, PRESS_TREATMENT_DIR=str(dirpath))
    r = subprocess.run([sys.executable, "-m", "pytest", "tests/test_press_treatment.py", "-q", "-W", "ignore", "--no-header", "-rA", "-p", "no:cacheprovider"], cwd=ROOT, env=env, capture_output=True, text=True)
    res = {m.group(2): m.group(1) for m in re.finditer(r"^(PASSED|FAILED|ERROR) .*::(\w+)", r.stdout, re.M)}
    return res, r.stdout


def main():
    with tempfile.TemporaryDirectory() as d:
        src = subprocess.run(["git", "show", f"{LEGACY}:{REL}"], cwd=ROOT, capture_output=True, text=True, check=True).stdout
        assert "iterations=0" in src, "legacy module no longer contains the bug line"
        Path(d, "press_treatment.py").write_text(src)
        for extra in ("comic.py",):
            pass
        legacy, _ = run(d)
    current, _ = run(ROOT / "templates/newspaper-pages")
    print(f"legacy ({LEGACY}) - contains: ndi.binary_dilation(protect, iterations=0)")
    for k, v in legacy.items():
        print(f"  {v:7} {k}")
    print("current working tree")
    for k, v in current.items():
        print(f"  {v:7} {k}")
    dil = ("test_treatment_is_not_a_noop_outside_the_protected_region", "test_protect_mask_is_not_dilated")
    ok = all(legacy.get(t) in ("FAILED", "ERROR") for t in dil) and current and all(v == "PASSED" for v in current.values())
    print("REPRODUCED + VERIFIED" if ok else "NOT AS EXPECTED")
    return 0 if ok else 1


if __name__ == "__main__":
    sys.exit(main())
