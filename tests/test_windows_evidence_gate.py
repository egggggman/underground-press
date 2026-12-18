"""Windows run evidence and the repository gate (runner step 10, tools/validate_repo.py).

At 4866783 the RED F2 probe output sat under issues/issue_001/production/, and its f2_diagnosis.txt prints OCR edit
lists such as [['insert', '', 'T']], which validate_repo reads as an unresolved production placeholder: step 10 of a
full Windows run would have failed.  The evidence now lives, byte for byte, under issues/issue_001/windows-evidence/.
These tests keep the gate itself unchanged, keep both evidence sets intact and prove the gate still catches the case.
"""
import hashlib, importlib.util, shutil, subprocess, sys
from pathlib import Path

import pytest

ROOT = Path(__file__).resolve().parent.parent
GATE = ROOT / "tools/validate_repo.py"
EVID = ROOT / "issues/issue_001/windows-evidence"
RED = EVID / "f2_dedfb71_red"
GREEN = EVID / "f2_focus_4866783_green"
GATE_SHA = "cf2233b4cc3e0e67e07ff8c08e15e1e2485e3baf068c5081c1d3904a5b39daf2"  # same file at dedfb71 and 4866783
ZIPS = {RED: "a328b2e6a83f48146814e2062cbe46eace944c3f1c275aba65ec9c3e339f5f80",
        GREEN: "8abb18d710233ce626a430d0053576f09a8428c5ef3ba5bab1e6c85d85e78b1c"}


def gate_module():
    spec = importlib.util.spec_from_file_location("validate_repo_gate", GATE)
    m = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(m)
    return m


def test_gate_unchanged():
    assert hashlib.sha256(GATE.read_bytes()).hexdigest() == GATE_SHA


def test_repository_gate_passes():
    r = subprocess.run([sys.executable, str(GATE)], cwd=ROOT, capture_output=True, text=True)
    assert r.returncode == 0, r.stdout[-2000:]


@pytest.mark.parametrize("folder", [RED, GREEN], ids=["red", "green"])
def test_evidence_intact(folder):
    lines = (folder / "MANIFEST.sha256").read_text(encoding="utf-8").splitlines()
    assert any(ZIPS[folder] in ln for ln in lines if ln.startswith("#"))
    entries = [ln.split("  ", 1) for ln in lines if ln and not ln.startswith("#")]
    assert len(entries) == {RED: 45, GREEN: 64}[folder]
    for digest, name in entries:
        assert hashlib.sha256((folder / name).read_bytes()).hexdigest() == digest, name
    listed = {name for _, name in entries} | {"MANIFEST.sha256"}
    on_disk = {p.relative_to(folder).as_posix() for p in folder.rglob("*") if p.is_file()}
    assert on_disk == listed


def test_green_result_is_the_accepted_one():
    text = (GREEN / "result/f2_focus.txt").read_text(encoding="utf-8")
    assert "RESULT: current F2 4/5, proposed F2 5/5 -> GREEN" in text
    assert "git status unchanged by the probe: yes" in text
    assert (GREEN / "result/git-status-before.txt").read_bytes() == (GREEN / "result/git-status-after.txt").read_bytes()


def test_red_evidence_would_trip_the_gate():
    text = (RED / "up-f2-diagnosis/f2_diagnosis.txt").read_text(encoding="utf-8")
    assert gate_module().PLACEHOLDER.search(text)


def test_no_windows_evidence_under_production():
    tracked = subprocess.run(["git", "ls-files"], cwd=ROOT, capture_output=True, text=True, check=True).stdout.split("\n")
    assert not [p for p in tracked if "/production/" in p and ("f2_dedfb71" in p or "f2_focus_4866783" in p)]


def test_gate_still_catches_it_under_production(tmp_path):
    """Deliberate failure: the same RED file placed under a production path fails the unchanged gate."""
    dest = tmp_path / "issues/issue_x/production/f2_diagnosis.txt"
    dest.parent.mkdir(parents=True)
    shutil.copyfile(RED / "up-f2-diagnosis/f2_diagnosis.txt", dest)
    subprocess.run(["git", "init", "-q"], cwd=tmp_path, check=True)
    subprocess.run(["git", "add", "-A"], cwd=tmp_path, check=True)
    r = subprocess.run([sys.executable, str(GATE), "--root", str(tmp_path)], capture_output=True, text=True)
    assert r.returncode != 0
    assert "issues/issue_x/production/f2_diagnosis.txt: unresolved production placeholder" in r.stdout
