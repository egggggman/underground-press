"""Windows Proof Defect 006 (HQ, 2026-12-17): continuing a Windows run at step 12 without repeating rendering steps.

tools/check_resume_continuity.py guards render_issue001.ps1 -ResumeRun. These tests run its three phases on a small
fake checkout, including the cases that must fail, and keep the runner's resume path in step with the tool.
"""
import os
import re
import sys
import time
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "tools"))
import check_resume_continuity as C  # noqa: E402

RUNNER = ROOT / "issues/issue_001/production/sprint-2026-12-13/windows-render/render_issue001.ps1"
SHA = "6a8e9fa4e68a83a3ce0aba0a01ee0542969f1794"


def fake(tmp_path, steps=None, finished=False):
    root = tmp_path / "repo"
    for rel in ("issues/issue_001/production/page-1-portland/v006/p1.png",
                "issues/issue_001/production/pages-5-10/_generated/p10.png",
                "issues/issue_001/production/candidate-2026-12-14/pages/_generated/p9.png"):
        f = root / rel
        f.parent.mkdir(parents=True, exist_ok=True)
        f.write_bytes(rel.encode())
    (root / C.OUTPUTS[-1]).parent.mkdir(parents=True, exist_ok=True)
    (root / C.OUTPUTS[-1]).write_text('{"a": {"pass": true}}\n', encoding="utf-8")
    gen = root / "issues/issue_001/production/sprint-2026-12-13/windows-render/generated"
    run = gen / "run-20261216-195941"
    run.mkdir(parents=True)
    (run / "checkout.txt").write_text(f"commit {SHA}\nbranch HEAD\nexpected {SHA}\n", encoding="utf-8")
    for s in (C.DONE_STEPS if steps is None else steps) + ["00_preflight", "12_pytest"]:
        (run / f"{s}.out.log").write_text("ok\n")
    if finished:
        (run / "integrity.json").write_text("{}")
    old = time.time() - 600
    for f in root.rglob("*"):
        if f.is_file() and f.parent != run:
            os.utime(f, (old, old))
    log = gen / "run-20261217-020000-resume"
    log.mkdir()
    (log / "checkout.txt").write_text("commit ...\n")
    return root, gen, run, log


def test_before_passes_and_records_the_failed_run(tmp_path):
    root, gen, run, log = fake(tmp_path)
    ok, rows = C.before(run, log, SHA, root=root, generated=gen, head=SHA)
    assert ok, rows
    assert (log / "OUTPUTS_BEFORE_RESUME.sha256").read_text().count("\n") == 4
    assert "12_pytest.out.log" in (log / "RUN_EVIDENCE_SHA256.txt").read_text()


def test_before_fails_for_another_commit(tmp_path):
    root, gen, run, log = fake(tmp_path)
    ok, rows = C.before(run, log, SHA, root=root, generated=gen, head="0" * 40, change=(True, []))
    assert not ok and not rows["head_is_expected_commit"]["ok"]


def test_before_accepts_a_descendant_that_changes_only_resume_tooling(tmp_path):
    root, gen, run, log = fake(tmp_path)
    new = "1" * 40
    safe = ["tools/render_preflight.py", "tools/check_resume_continuity.py", "tests/test_windows_resume.py",
            "issues/issue_001/production/sprint-2026-12-13/windows-render/requirements-windows.txt",
            "issues/issue_001/production/sprint-2026-12-13/directives/HQ_X.md"]
    assert C.before(run, log, new, root=root, generated=gen, head=new, change=(True, safe))[0]


def test_before_fails_when_a_rendering_input_changed_or_history_diverged(tmp_path):
    root, gen, run, log = fake(tmp_path)
    new = "1" * 40
    ok, rows = C.before(run, log, new, root=root, generated=gen, head=new,
                        change=(True, ["tools/render_preflight.py", "templates/newspaper-pages/press_page1_v006.py"]))
    assert not ok and rows["rendering_inputs_unchanged"]["not_resume_safe"] == ["templates/newspaper-pages/press_page1_v006.py"]
    for f in ("tools/build_sprint_proof.py", "tests/fixtures/data.json", "issues/issue_001/production/sprint-2026-12-13/render_environment.json"):
        assert not C.resume_safe(f)
    assert not C.before(run, log, new, root=root, generated=gen, head=new, change=(False, []))[0]


def test_resume_safe_files_are_not_read_by_rendering_steps():
    src = runner()
    rendering = src[src.index("if (-not $Resume) {"):src.index("# 3.5 Checks")]
    for f in C.RESUME_SAFE_FILES:
        assert Path(f).name not in rendering
        assert (ROOT / f).is_file(), f


def test_before_fails_without_expect_commit(tmp_path):
    root, gen, run, log = fake(tmp_path)
    assert not C.before(run, log, "", root=root, generated=gen, head=SHA)[0]


def test_before_fails_when_a_step_log_is_missing(tmp_path):
    root, gen, run, log = fake(tmp_path, steps=[s for s in C.DONE_STEPS if s != "11_puzzle_styled"])
    ok, rows = C.before(run, log, SHA, root=root, generated=gen, head=SHA)
    assert not ok and rows["steps_01_to_11_logged"]["missing"] == ["11_puzzle_styled"]


def test_before_fails_for_a_finished_run(tmp_path):
    root, gen, run, log = fake(tmp_path, finished=True)
    assert not C.before(run, log, SHA, root=root, generated=gen, head=SHA)[1]["failed_run_did_not_finish"]["ok"]


def test_before_fails_when_an_output_changed_after_the_failed_run(tmp_path):
    root, gen, run, log = fake(tmp_path)
    old = time.time() - 300
    for f in run.iterdir():
        os.utime(f, (old, old))
    (root / "issues/issue_001/production/pages-5-10/_generated/p10.png").write_bytes(b"edited")
    ok, rows = C.before(run, log, SHA, root=root, generated=gen, head=SHA)
    assert not ok and rows["no_output_written_after_failed_run"]["newer"] == [
        "issues/issue_001/production/pages-5-10/_generated/p10.png"]


def test_before_fails_when_the_resume_log_is_not_new(tmp_path):
    root, gen, run, log = fake(tmp_path)
    (log / "12_pytest.out.log").write_text("x")
    assert not C.before(run, log, SHA, root=root, generated=gen, head=SHA)[1]["resume_log_is_new_folder"]["ok"]
    assert not C.before(run, run, SHA, root=root, generated=gen, head=SHA)[0]


def test_validation_must_be_byte_identical_and_passing(tmp_path):
    root, gen, run, log = fake(tmp_path)
    original = root / C.OUTPUTS[-1]
    (log / "validation.json").write_bytes(original.read_bytes())
    assert C.validation(log, original)[0]
    (log / "validation.json").write_text('{"a": {"pass": true}} \n', encoding="utf-8")
    assert not C.validation(log, original)[0]
    original.write_text('{"a": {"pass": false}}\n', encoding="utf-8")
    (log / "validation.json").write_bytes(original.read_bytes())
    ok, rows = C.validation(log, original)
    assert not ok and rows["byte_identical"]["ok"] and rows["every_check_passed"]["not_passed"] == ["a"]


def test_after_allows_only_proof_files_to_change(tmp_path):
    root, gen, run, log = fake(tmp_path)
    assert C.before(run, log, SHA, root=root, generated=gen, head=SHA)[0]
    proof = root / "issues/issue_001/production/candidate-2026-12-14/proof-art20261214/PROOF_MANIFEST.json"
    proof.parent.mkdir(parents=True)
    proof.write_text("{}")
    ok, rows = C.after(log, root=root)
    assert ok and rows["proof_files_written"]["count"] == 1
    (root / "issues/issue_001/production/page-1-portland/v006/p1.png").write_bytes(b"changed")
    (root / "issues/issue_001/production/pages-5-10/_generated/new.png").write_bytes(b"new")
    ok, rows = C.after(log, root=root)
    assert not ok
    assert rows["steps_01_to_11_outputs_unchanged"]["changed_or_missing"] == ["issues/issue_001/production/page-1-portland/v006/p1.png"]
    assert rows["no_new_files_outside_proof_folders"]["added"] == ["issues/issue_001/production/pages-5-10/_generated/new.png"]


def runner():
    return RUNNER.read_text(encoding="utf-8")


def test_runner_outputs_match_the_tool():
    block = re.search(r"\$Outputs = @\((.*?)\n\)", runner(), re.S).group(1)
    got = [x.replace("$Sprint", r"issues\issue_001\production\sprint-2026-12-13").replace("\\", "/")
           for x in re.findall(r'"([^"]+)"', block)]
    assert got == C.OUTPUTS


def test_runner_step_names_match_and_resume_skips_only_rendering():
    src = runner()
    names = re.findall(r'Invoke-Step "([0-9][0-9a-z_]*)"', src)
    first = [n for n in dict.fromkeys(names) if n != "00_preflight"]
    assert first[:first.index("12_pytest")] == C.DONE_STEPS
    skipped = src[src.index("if (-not $Resume) {"):src.index("# 3.5 Checks")]
    rendering = re.findall(r'Invoke-Step "([0-9][0-9a-z_]*)"', skipped)
    assert rendering == C.DONE_STEPS[:C.DONE_STEPS.index("08_sprint_checks")]
    tail = src[src.index("# 3.5 Checks"):]
    for step in ("08_sprint_checks", "09_page1_guard", "09a_page1_v006", "09b_candidate_copy", "09c_candidate_art_copy",
                 "10_validate_repo", "11_puzzle_styled", "12_pytest", "13_ten_page_proof", "13a_proof_2026_12_14",
                 "13b_proof_art_2026_12_14", "14_integrity", "R08_validation_compare", "R13_continuity_after"):
        assert f'"{step}"' in tail
    assert src.index('"R13_continuity_after"') < src.index('Invoke-Step "14_integrity"')
    assert src.index('"R0_continuity_before"') < src.index("pip-freeze.txt")


def test_runner_never_writes_into_the_failed_run():
    src = runner()
    assert not re.search(r"(Set-Content|Out-File|Remove-Item|Copy-Item|Move-Item)[^\n]*\$ResumeRun", src)
    assert "$Log = Join-Path $Out (\"run-$Stamp\"" in src and "-resume" in src
    assert src.count("{") == src.count("}") and src.count("(") == src.count(")")
