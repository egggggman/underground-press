#!/usr/bin/env python3
"""Check a machine before it renders the Issue 001 sprint proofs (see sprint-2026-12-13/windows-render/).

It reads and reports; it installs, downloads and changes nothing. Exit 0 only when every required check passes.

    python tools/render_preflight.py [--json <path>]
"""
from __future__ import annotations

import hashlib
import importlib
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
PINNED = {"playwright": "1.66.0"}
RECORDED = {"pillow": "13.0.0", "numpy": "2.5.3", "pytest": "9.1.1", "fonttools": "4.69.1"}
NEEDED = ["playwright", "pillow", "numpy", "pytest", "scipy"]


def _pkg(name):
    try:
        return version(name)
    except PackageNotFoundError:
        return None


def checks():
    out = []

    def add(name, ok, detail, required=True):
        out.append({"check": name, "ok": bool(ok), "required": required, "detail": detail})

    add("python 3.13", sys.version_info[:2] == (3, 13), platform.python_version())
    for p in NEEDED:
        v = _pkg(p)
        want = PINNED.get(p)
        add(f"package {p}", v is not None and (want is None or v == want),
            f"{v or 'missing'}" + (f" (must be {want})" if want else ""))
    for p, rec in RECORDED.items():
        v = _pkg(p)
        add(f"version {p} as recorded", v is not None and v.split(".post")[0] == rec,
            f"{v or 'missing'} (cloud computer used {rec}; a different version is allowed, record it)", required=False)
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
    add("font subsets restored", not missing, ", ".join(missing) or f"{len(want)} match", required=False)
    add("repository path short", len(str(ROOT)) <= 60, f"{len(str(ROOT))} characters", required=False)
    return out


def main(argv):
    res = checks()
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
