#!/usr/bin/env python3
"""Check a machine before it renders the Issue 001 sprint proofs (see sprint-2026-12-13/windows-render/).

It reads and reports; it installs, downloads and changes nothing. Exit 0 only when every required check passes.

    python tools/render_preflight.py [--json <path>] [--resume]

Every package in windows-render/requirements-windows.txt must be installed at exactly its pinned version and importable
(Windows Proof Defect 006, 2026-12-17: step 12 failed because reportlab was missing). --resume is for a run continued
at step 12 with render_issue001.ps1 -ResumeRun: the rendering steps have already changed tracked outputs, so the clean
checkout check becomes "no tracked HTML changed", and the font subsets (restored by the original run's step 01) are
required instead of noted.
"""
from __future__ import annotations

import hashlib
import importlib
import importlib.util
import json
import platform
import shutil
import subprocess
import sys
from importlib.metadata import PackageNotFoundError, version
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
PROD = ROOT / "issues/issue_001/production"
RECORD = PROD / "sprint-2026-12-13/render_environment.json"
V003_HTML = PROD / "page-1-portland/v003/issue_001_page_1_portland_candidate_v003.html"
REQUIREMENTS = PROD / "sprint-2026-12-13/windows-render/requirements-windows.txt"
# import name of each pinned distribution (checked with find_spec, so nothing is imported or run)
MODULE = {"playwright": "playwright", "pillow": "PIL", "numpy": "numpy", "scipy": "scipy", "pytest": "pytest",
          "fonttools": "fontTools", "reportlab": "reportlab", "charset-normalizer": "charset_normalizer"}


def pins(path=REQUIREMENTS):
    """{distribution: exact version} from requirements-windows.txt; every line must be name==version."""
    out = {}
    for line in Path(path).read_text(encoding="utf-8").splitlines():
        line = line.split("#", 1)[0].strip()
        if not line:
            continue
        name, sep, ver = line.partition("==")
        if not sep or not name.strip() or not ver.strip():
            raise ValueError(f"not an exact pin: {line!r} in {path}")
        out[name.strip().lower()] = ver.strip()
    return out


def _pkg(name):
    try:
        return version(name)
    except PackageNotFoundError:
        return None


def _importable(module):
    try:
        return importlib.util.find_spec(module) is not None
    except (ImportError, ValueError):
        return False


def package_checks(pinned=None, pkg=None, importable=None):
    """One required row per pinned package: installed, at the pinned version (a local '.postN' build suffix is
    allowed, as for Pillow 13.0.0.post1), and importable under its module name."""
    pinned = pins() if pinned is None else pinned
    pkg, importable = pkg or _pkg, importable or _importable
    rows = []
    for name, want in pinned.items():
        v = pkg(name)
        mod = MODULE.get(name, name.replace("-", "_"))
        ok = v is not None and v.split(".post")[0] == want and importable(mod)
        detail = (f"{v} (must be {want})" if v else f"missing (must be {want}; "
                  f"pip install -r {REQUIREMENTS.relative_to(ROOT).as_posix()})")
        if v and not importable(mod):
            detail += f"; module {mod} not importable"
        rows.append({"check": f"package {name}=={want}", "ok": ok, "required": True, "detail": detail})
    return rows


def checks(resume=False):
    out = []

    def add(name, ok, detail, required=True):
        out.append({"check": name, "ok": bool(ok), "required": required, "detail": detail})

    add("python 3.13", sys.version_info[:2] == (3, 13), platform.python_version())
    out.extend(package_checks())
    try:
        from playwright.sync_api import sync_playwright
        with sync_playwright() as pw:
            exe = Path(pw.chromium.executable_path)
        add("chromium installed for this Playwright", exe.is_file(), str(exe.name if exe.is_file() else "missing"))
    except Exception as e:  # report, never install
        add("chromium installed for this Playwright", False, f"{type(e).__name__}")
    tess = shutil.which("tesseract")
    add("tesseract on PATH", tess is not None, "found" if tess else "missing (needed by validate_puzzle_styled)")

    def git(*a):
        return subprocess.run(["git", "-C", str(ROOT), *a], capture_output=True, text=True)

    if resume:
        st = git("diff", "--name-only", "--", "*.html")
        changed = [f for f in st.stdout.splitlines() if f]
        add("no tracked HTML changed (resume)", st.returncode == 0 and not changed, ", ".join(changed) or "none")
    else:
        st = git("status", "--porcelain", "--untracked-files=no")
        add("git tracked files clean", st.returncode == 0 and not st.stdout.strip(),
            "clean" if not st.stdout.strip() else st.stdout.strip().splitlines()[0])
    acr = git("config", "--get", "core.autocrlf").stdout.strip().lower()
    add("core.autocrlf not true", acr != "true", acr or "unset")
    rec = json.loads(RECORD.read_text(encoding="utf-8"))
    files = {k: PROD / k for k in rec["outputs_sha256"]}
    files["page-1-portland/v003 (committed)"] = V003_HTML
    crlf = [k for k, p in files.items() if b"\r\n" in p.read_bytes()]
    add("committed HTML uses LF", not crlf, ", ".join(crlf) or "all LF")
    bad = [k for k, h in rec["outputs_sha256"].items() if hashlib.sha256((PROD / k).read_bytes()).hexdigest() != h]
    add("sprint HTML matches recorded SHA-256", not bad, ", ".join(bad) or f"{len(rec['outputs_sha256'])} match")
    sys.path.insert(0, str(ROOT / "tools"))
    rf = importlib.import_module("restore_committed_font_subsets")
    want = rf.expected()
    got = {n: (rf.FONTS / n) for n in want}
    missing = [n for n, p in got.items() if not p.is_file() or hashlib.sha256(p.read_bytes()).hexdigest() != want[n]]
    add("font subsets restored", not missing, ", ".join(missing) or f"{len(want)} match", required=resume)
    add("repository path short", len(str(ROOT)) <= 60, f"{len(str(ROOT))} characters", required=False)
    return out


def main(argv):
    res = checks(resume="--resume" in argv)
    for r in res:
        mark = "PASS" if r["ok"] else ("FAIL" if r["required"] else "NOTE")
        print(f"{mark:5} {r['check']}: {r['detail']}")
    if "--json" in argv:
        Path(argv[argv.index("--json") + 1]).write_text(json.dumps(res, indent=1) + "\n", encoding="utf-8", newline="\n")
    failed = [r for r in res if r["required"] and not r["ok"]]
    print("preflight " + ("PASSED" if not failed else f"FAILED ({len(failed)} required)"))
    return 1 if failed else 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
