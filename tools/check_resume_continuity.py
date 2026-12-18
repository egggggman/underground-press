#!/usr/bin/env python3
"""Continuity checks for a Windows render continued at step 12 (Windows Proof Defect 006, HQ 2026-12-17).

render_issue001.ps1 -ResumeRun <failed run folder> continues a run that passed steps 00-11 and stopped at step 12,
without repeating the rendering steps 01-07a. It reads only, except for the reports it writes into the NEW resume log
folder; it never writes into the failed run's folder or into any rendered output. Three phases:

  before      --run <failed run> --log <resume log> --expect-commit <sha>
              HEAD is --expect-commit, and is the commit the failed run rendered (its checkout.txt) or a descendant of it
              that changes only the files in RESUME_SAFE (the resume tooling, its tests and documents), so every input
              of the rendering steps 01-07a is the one the failed run used. The failed run reached step
              12 (the runner stops at the first failing step, so a step 12 log means steps up to 11 exited 0), it did not
              finish (no OUTPUT_SHA256.txt, no integrity.json), every rendering and check log of steps 01-11 is there,
              and no rendered output was written after the failed run ended. Writes RUN_EVIDENCE_SHA256.txt (the failed
              run's folder, unchanged) and OUTPUTS_BEFORE_RESUME.sha256 into the resume log.
  validation  --log <resume log>
              The resume re-runs step 08 into <resume log>/validation.json. It must be byte-identical to the failed run's
              validation.json, and pass, so the rendered pages checked in step 08 are the ones the failed run checked.
  after       --log <resume log>
              After steps 12-13b: every output recorded before the resume is unchanged, and new or changed files are
              only inside the three ten-page proof folders that steps 13, 13a and 13b write.

Exit 0 when the phase passes; a JSON report per phase goes into the resume log.
"""
from __future__ import annotations

import argparse
import hashlib
import json
import subprocess
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
PROD = ROOT / "issues/issue_001/production"
SPRINT = PROD / "sprint-2026-12-13"
GENERATED = SPRINT / "windows-render/generated"
VALIDATION = SPRINT / "validation.json"
# Same folders as the checksum list in render_issue001.ps1 (tests/test_windows_resume.py keeps the two in step).
OUTPUTS = [
    "issues/issue_001/production/page-1-portland/v004",
    "issues/issue_001/production/page-1-portland/v006",
    "issues/issue_001/production/candidate-2026-12-14",
    "issues/issue_001/production/puzzle-dojo/playtest-v2-2026-12-14",
    "issues/issue_001/production/sprint-2026-12-13/front-page-v004",
    "issues/issue_001/production/sprint-2026-12-13/pages",
    "issues/issue_001/production/sprint-2026-12-13/proof",
    "issues/issue_001/production/pages-5-10/_generated",
    "issues/issue_001/production/puzzle-dojo/styled-v1/_generated",
    "issues/issue_001/production/sprint-2026-12-13/validation.json",
]
EXTENSIONS = {".png", ".pdf", ".jpg", ".json", ".html"}
# written by steps 13, 13a and 13b (tools/build_sprint_proof.py proof, proof-hq20261214, proof-art20261214)
PROOF_DIRS = [
    "issues/issue_001/production/sprint-2026-12-13/proof/",
    "issues/issue_001/production/candidate-2026-12-14/proof/",
    "issues/issue_001/production/candidate-2026-12-14/proof-art20261214/",
]
# steps the failed run must have logged; 00_preflight is optional (the runner's -SkipPreflight)
DONE_STEPS = ["01_restore_fonts", "02_page1_v004", "03_v003_baseline", "04_v004_evidence", "05_art_pages",
              "05a_page1_v006", "05a1_page1_v006_fit", "05b_candidate_pages", "05c_art_pages_9_10", "06_page10",
              "07_pages8_9_press", "07a_playtest_v2", "08_sprint_checks", "09_page1_guard", "09a_page1_v006",
              "09b_candidate_copy", "09c_candidate_art_copy", "10_validate_repo", "11_puzzle_styled"]
RESUME_STEP = "12_pytest"
# Files a commit may change between the rendered commit and the resume commit: nothing that steps 01-07a read.
RESUME_SAFE_FILES = {
    "tools/render_preflight.py",
    "tools/check_resume_continuity.py",
    "issues/issue_001/production/sprint-2026-12-13/windows-render/render_issue001.ps1",
    "issues/issue_001/production/sprint-2026-12-13/windows-render/RENDER_WINDOWS.md",
    "issues/issue_001/production/sprint-2026-12-13/windows-render/requirements-windows.txt",
    "issues/issue_001/production/sprint-2026-12-13/RENDER_HANDOFF.md",
}
RESUME_SAFE_PREFIXES = ("tests/test_", "issues/issue_001/production/sprint-2026-12-13/directives/")


def resume_safe(path):
    return path in RESUME_SAFE_FILES or (path.startswith(RESUME_SAFE_PREFIXES) and path.endswith((".py", ".md")))
MTIME_SLACK = 2.0  # seconds: file-system timestamp resolution


def sha(p):
    return hashlib.sha256(Path(p).read_bytes()).hexdigest()


def git(*args):
    return subprocess.run(["git", *args], cwd=ROOT, capture_output=True, text=True, check=True).stdout


def output_files(root=ROOT):
    files = []
    for rel in OUTPUTS:
        p = root / rel
        if p.is_file():
            files.append(p)
        elif p.is_dir():
            files.extend(f for f in p.rglob("*") if f.is_file() and f.suffix.lower() in EXTENSIONS)
    return sorted(files)


def snapshot(root=ROOT):
    return {f.relative_to(root).as_posix(): sha(f) for f in output_files(root)}


def write_sums(path, sums):
    Path(path).write_text("".join(f"{h}  {k}\n" for k, h in sorted(sums.items())), encoding="utf-8", newline="\n")


def read_sums(path):
    out = {}
    for line in Path(path).read_text(encoding="utf-8").splitlines():
        if line.strip():
            h, k = line.split("  ", 1)
            out[k] = h
    return out


def commit_change(rendered, head):
    """(rendered is head or an ancestor of it, files changed from rendered to head)"""
    if rendered == head:
        return True, []
    anc = subprocess.run(["git", "merge-base", "--is-ancestor", rendered, head], cwd=ROOT).returncode == 0
    return anc, [f for f in git("diff", "--name-only", rendered, head).splitlines() if f]


def before(run, log, expect_commit, root=ROOT, generated=GENERATED, head=None, change=None):
    run, log = Path(run).resolve(), Path(log).resolve()
    rows = {}
    rows["failed_run_in_generated_folder"] = {"ok": run.parent == Path(generated).resolve() and run.name.startswith("run-")
                                              and run.is_dir(), "run": str(run)}
    fresh = log.is_dir() and log != run and log.parent == Path(generated).resolve() and \
        all(p.name == "checkout.txt" or p.name.startswith("R0_continuity_before.") for p in log.iterdir())
    rows["resume_log_is_new_folder"] = {"ok": fresh, "log": str(log)}
    head = head or git("rev-parse", "HEAD").strip()
    co = run / "checkout.txt"
    recorded = ""
    if co.is_file():
        first = co.read_text(encoding="utf-8-sig").splitlines()[:1]
        recorded = first[0].split(" ", 1)[1].strip() if first and first[0].startswith("commit ") else ""
    rows["head_is_expected_commit"] = {"ok": bool(expect_commit) and head == expect_commit, "head": head,
                                       "expected": expect_commit or "not given"}
    if recorded:
        ancestor, changed = change if change is not None else commit_change(recorded, head)
    else:
        ancestor, changed = False, []
    unsafe = [f for f in changed if not resume_safe(f)]
    rows["rendering_inputs_unchanged"] = {"ok": bool(recorded) and ancestor and not unsafe, "rendered_commit": recorded or "missing",
                                          "rendered_is_ancestor": ancestor, "changed": changed, "not_resume_safe": unsafe}
    missing = [s for s in DONE_STEPS if not (run / f"{s}.out.log").is_file()]
    rows["steps_01_to_11_logged"] = {"ok": not missing, "missing": missing}
    rows["stopped_at_step_12"] = {"ok": (run / f"{RESUME_STEP}.out.log").is_file() or (run / f"{RESUME_STEP}.err.log").is_file()}
    finished = [n for n in ("OUTPUT_SHA256.txt", "integrity.json") if (run / n).exists()]
    later = sorted({p.name.split(".")[0] for p in run.glob("1[3-4]*.log")})
    rows["failed_run_did_not_finish"] = {"ok": not finished and not later, "found": finished + later}
    evidence = {p.relative_to(run).as_posix(): sha(p) for p in sorted(run.rglob("*")) if p.is_file()}
    ended = max((p.stat().st_mtime for p in run.rglob("*") if p.is_file()), default=0.0)
    files = output_files(root)
    newer = [f.relative_to(root).as_posix() for f in files if f.stat().st_mtime > ended + MTIME_SLACK]
    rows["no_output_written_after_failed_run"] = {"ok": bool(files) and not newer, "outputs": len(files), "newer": newer[:20]}
    rows["validation_json_present"] = {"ok": (root / OUTPUTS[-1]).is_file()}
    ok = all(r["ok"] for r in rows.values())
    if log.is_dir():
        write_sums(log / "RUN_EVIDENCE_SHA256.txt", evidence)
        write_sums(log / "OUTPUTS_BEFORE_RESUME.sha256", snapshot(root))
        (log / "resume.json").write_text(json.dumps({"passed": ok, "resumed_from": run.name, "resume_step": RESUME_STEP,
                                                     "checks": rows}, indent=1) + "\n", encoding="utf-8", newline="\n")
    return ok, rows


def validation(log, original=VALIDATION):
    new = Path(log) / "validation.json"
    rows = {"rerun_present": {"ok": new.is_file()}, "original_present": {"ok": Path(original).is_file()}}
    same = new.is_file() and Path(original).is_file() and new.read_bytes() == Path(original).read_bytes()
    rows["byte_identical"] = {"ok": same, "original_sha256": Path(original).is_file() and sha(original),
                              "rerun_sha256": new.is_file() and sha(new)}
    if new.is_file():
        res = json.loads(new.read_text(encoding="utf-8"))
        bad = [k for k, v in res.items() if v.get("pass") is not True]
        rows["every_check_passed"] = {"ok": not bad, "not_passed": bad}
    ok = all(r["ok"] for r in rows.values())
    (Path(log) / "validation-compare.json").write_text(json.dumps({"passed": ok, "checks": rows}, indent=1) + "\n",
                                                       encoding="utf-8", newline="\n")
    return ok, rows


def after(log, root=ROOT):
    before_sums = read_sums(Path(log) / "OUTPUTS_BEFORE_RESUME.sha256")
    now = snapshot(root)
    in_proof = lambda k: any(k.startswith(d) for d in PROOF_DIRS)
    changed = sorted(k for k, h in before_sums.items() if not in_proof(k) and now.get(k) != h)
    added = sorted(k for k in now if k not in before_sums and not in_proof(k))
    proof = sorted(k for k in now if in_proof(k) and now[k] != before_sums.get(k))
    rows = {"steps_01_to_11_outputs_unchanged": {"ok": not changed, "changed_or_missing": changed},
            "no_new_files_outside_proof_folders": {"ok": not added, "added": added},
            "proof_files_written": {"ok": True, "count": len(proof)}}
    ok = all(r["ok"] for r in rows.values())
    (Path(log) / "continuity-after.json").write_text(json.dumps({"passed": ok, "checks": rows}, indent=1) + "\n",
                                                     encoding="utf-8", newline="\n")
    return ok, rows


def main(argv=None):
    ap = argparse.ArgumentParser()
    ap.add_argument("phase", choices=["before", "validation", "after"])
    ap.add_argument("--run", default="")
    ap.add_argument("--log", required=True)
    ap.add_argument("--expect-commit", default="")
    a = ap.parse_args(argv)
    if a.phase == "before":
        ok, rows = before(a.run, a.log, a.expect_commit.strip().lower())
    elif a.phase == "validation":
        ok, rows = validation(a.log)
    else:
        ok, rows = after(a.log)
    for name, r in rows.items():
        print(("PASS " if r["ok"] else "FAIL ") + name + ("" if r["ok"] else f": {json.dumps(r)[:300]}"))
    print(f"continuity {a.phase} " + ("PASSED" if ok else "FAILED"))
    return 0 if ok else 1


if __name__ == "__main__":
    sys.exit(main())
