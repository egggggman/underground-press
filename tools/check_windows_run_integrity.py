"""Post-run integrity check for the Issue 001 Windows render (HQ Windows Proof Continuation, 2026-12-15).

Run after the last proof step. It reads only; it changes, builds and renders nothing. It confirms two things HQ asked
the Windows run to show, and writes them to a JSON report when --json is given:

1. Front Page v006 is the Page 1 of the final ten-page proof (proof-art20261214): the proof's PROOF_MANIFEST.json names
   the v006 PNG as Page 1 with that PNG's current SHA-256, and the v006 HTML still has its recorded SHA-256.
2. No committed HTML was overwritten: `git diff` lists no tracked .html file, and the four 2026-12-13 UP-020
   historical candidates still match the SHA-256 recorded in render_environment.json.

It also records the checked-out commit (and, with --expect-commit, fails if it is a different one).

    python tools/check_windows_run_integrity.py [--expect-commit <40-hex sha>] [--json <report.json>]
"""
import argparse
import hashlib
import json
import subprocess
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
PROD = ROOT / "issues/issue_001/production"
RECORD = PROD / "sprint-2026-12-13/render_environment.json"
FINAL = PROD / "candidate-2026-12-14/proof-art20261214/PROOF_MANIFEST.json"
V006_PNG = "issues/issue_001/production/page-1-portland/v006/issue_001_page_1_portland_candidate_v006.png"
V006_HTML = "page-1-portland/v006/issue_001_page_1_portland_candidate_v006.html"
UP020 = [f"sprint-2026-12-13/pages/issue_001_page_{s}_art_candidate_up020.html" for s in (
    "3_neighborhood_watch", "5_arts_music_entertainment", "6_business_neighborhood_life", "7_community_classifieds")]


def sha(p):
    return hashlib.sha256(Path(p).read_bytes()).hexdigest()


def git(*args):
    return subprocess.run(["git", *args], cwd=ROOT, capture_output=True, text=True, check=True).stdout


def checks(expect_commit=None, manifest=FINAL, record=RECORD, changed_html=None):
    rows = {}
    head = git("rev-parse", "HEAD").strip()
    rows["checked_out_commit"] = {"ok": not expect_commit or head == expect_commit, "head": head,
                                  "expected": expect_commit or "not given"}
    recorded = json.loads(Path(record).read_text(encoding="utf-8"))["outputs_sha256"]

    # 1. Front Page v006 in the final ten-page proof
    if Path(manifest).exists():
        page1 = next((p for p in json.loads(Path(manifest).read_text(encoding="utf-8"))["pages"] if p["page"] == 1), None)
        png = ROOT / V006_PNG
        ok = bool(page1) and page1["source"].replace("\\", "/") == V006_PNG and png.exists() and page1["sha256"] == sha(png)
        rows["final_proof_page_1_is_v006"] = {"ok": ok, "manifest": str(Path(manifest).relative_to(ROOT)) if Path(manifest).is_relative_to(ROOT) else str(manifest),
                                              "page_1_source": page1 and page1["source"], "page_1_sha256": page1 and page1["sha256"]}
    else:
        rows["final_proof_page_1_is_v006"] = {"ok": False, "missing": str(manifest)}
    html = PROD / V006_HTML
    rows["v006_html_matches_record"] = {"ok": html.exists() and sha(html) == recorded.get(V006_HTML), "sha256": html.exists() and sha(html)}

    # 2. No committed HTML overwritten
    if changed_html is None:
        changed_html = [f for f in git("diff", "--name-only", "--", "*.html").splitlines() if f]
    rows["no_tracked_html_changed"] = {"ok": not changed_html, "changed": changed_html}
    for key in UP020:
        p = PROD / key
        got = p.exists() and sha(p)
        rows[f"up020_unchanged:{key.split('/')[-1]}"] = {"ok": bool(recorded.get(key)) and got == recorded.get(key), "sha256": got}
    return rows


def main(argv=None):
    ap = argparse.ArgumentParser()
    ap.add_argument("--expect-commit", default="")
    ap.add_argument("--json", default="")
    a = ap.parse_args(argv)
    rows = checks(a.expect_commit or None)
    for name, r in rows.items():
        print(("PASS " if r["ok"] else "FAIL ") + name)
    passed = all(r["ok"] for r in rows.values())
    if a.json:
        Path(a.json).write_text(json.dumps({"passed": passed, "checks": rows}, indent=1) + "\n", encoding="utf-8")
    print("integrity PASSED" if passed else "integrity FAILED")
    return 0 if passed else 1


if __name__ == "__main__":
    sys.exit(main())
