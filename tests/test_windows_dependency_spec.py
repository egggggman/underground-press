"""Windows Proof Defect 006 (HQ, 2026-12-17): the Windows render's Python packages.

Step 12 (pytest) failed on Windows because reportlab was not installed: tests/test_tooling.py loads
scripts/build_component_library.py, which imports reportlab. These tests keep the dependency list, the preflight and the
repository's imports in step, and show that the preflight fails when a pinned package is missing or at another version.
"""
import ast
import subprocess
import sys
from pathlib import Path

import pytest

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "tools"))
import render_preflight as RP  # noqa: E402

WR = ROOT / "issues/issue_001/production/sprint-2026-12-13/windows-render"
REQ = WR / "requirements-windows.txt"
# Third-party imports that no runner step and no test reaches, with the only files that use them.
NOT_IN_RENDER = {"img2pdf": {"tools/assemble_issue_proof.py"}, "zstandard": {"tools/fig_native/fig_decode.py"}}


def tracked_py():
    out = subprocess.run(["git", "ls-files", "*.py"], cwd=ROOT, capture_output=True, text=True, check=True).stdout
    return [f for f in out.splitlines() if f]


def third_party_imports():
    files = tracked_py()
    local = {Path(f).stem for f in files} | {part for f in files for part in Path(f).parts[:-1]}
    std = set(sys.stdlib_module_names) | {"__future__"}
    users = {}
    for f in files:
        tree = ast.parse((ROOT / f).read_text(encoding="utf-8"), filename=f)
        for node in ast.walk(tree):
            if isinstance(node, ast.Import):
                names = [a.name for a in node.names]
            elif isinstance(node, ast.ImportFrom) and node.level == 0 and node.module:
                names = [node.module]
            else:
                continue
            for n in names:
                top = n.split(".")[0]
                if top not in std and top not in local:
                    users.setdefault(top, set()).add(f)
    return users


def test_requirements_pin_reportlab_and_every_package_exactly():
    pins = RP.pins(REQ)
    assert pins["reportlab"] == "5.0.1" and pins["charset-normalizer"] == "3.5.1"
    assert pins == {"playwright": "1.66.0", "pillow": "13.0.0", "numpy": "2.5.3", "scipy": "1.18.1", "pytest": "9.1.1",
                    "fonttools": "4.69.1", "reportlab": "5.0.1", "charset-normalizer": "3.5.1"}
    assert set(pins) <= set(RP.MODULE), "every pin needs its import name in render_preflight.MODULE"


def test_every_third_party_import_is_pinned_or_outside_the_render():
    pinned_modules = {RP.MODULE[n] for n in RP.pins(REQ)}
    users = third_party_imports()
    unpinned = {m: sorted(f) for m, f in users.items() if m not in pinned_modules and m not in NOT_IN_RENDER}
    assert not unpinned, f"add these to requirements-windows.txt (or prove they are outside the render): {unpinned}"
    assert "reportlab" in users and "scripts/build_component_library.py" in users["reportlab"]
    for m, files in NOT_IN_RENDER.items():
        assert users.get(m, set()) <= files, f"{m} is now used by {sorted(users[m] - files)}"


def test_modules_outside_the_render_are_reached_by_no_test_or_runner_step():
    runner = (WR / "render_issue001.ps1").read_text(encoding="utf-8")
    tests = {f: (ROOT / f).read_text(encoding="utf-8") for f in tracked_py() if f.startswith("tests/")}
    for files in NOT_IN_RENDER.values():
        for f in files:
            stem = Path(f).stem
            assert stem not in runner
            hits = [t for t, src in tests.items() if stem in src and t != "tests/test_windows_dependency_spec.py"]
            assert not hits, f"{f} is reached by {hits}"


def test_step_12_tooling_test_loads_the_reportlab_script():
    src = (ROOT / "tests/test_tooling.py").read_text(encoding="utf-8")
    assert "build_component_library" in src
    assert "reportlab" in (ROOT / "scripts/build_component_library.py").read_text(encoding="utf-8")


def test_windows_setup_installs_the_requirements_file():
    doc = (WR / "RENDER_WINDOWS.md").read_text(encoding="utf-8")
    assert r"-m pip install -r issues\issue_001\production\sprint-2026-12-13\windows-render\requirements-windows.txt" in doc
    assert "pip install playwright==1.66.0 pillow" not in doc


def ok(_module):
    return True


def test_preflight_fails_when_reportlab_is_missing():
    have = {"playwright": "1.66.0", "pillow": "13.0.0", "numpy": "2.5.3", "scipy": "1.18.1", "pytest": "9.1.1",
            "fonttools": "4.69.1", "charset-normalizer": "3.5.1"}
    rows = RP.package_checks(RP.pins(REQ), pkg=have.get, importable=ok)
    bad = [r for r in rows if not r["ok"]]
    assert [r["check"] for r in bad] == ["package reportlab==5.0.1"] and bad[0]["required"]
    assert "missing" in bad[0]["detail"] and "requirements-windows.txt" in bad[0]["detail"]


def test_preflight_fails_on_another_version_or_an_unimportable_module():
    have = dict(RP.pins(REQ))
    have["charset-normalizer"] = "3.5.3"
    rows = {r["check"]: r for r in RP.package_checks(RP.pins(REQ), pkg=have.get, importable=ok)}
    assert not rows["package charset-normalizer==3.5.1"]["ok"]
    rows = {r["check"]: r for r in RP.package_checks(RP.pins(REQ), pkg=dict(RP.pins(REQ)).get,
                                                    importable=lambda m: m != "reportlab")}
    assert not rows["package reportlab==5.0.1"]["ok"] and "not importable" in rows["package reportlab==5.0.1"]["detail"]
    # a local build suffix is the same release (Pillow 13.0.0.post1 on the cloud computer)
    have = dict(RP.pins(REQ)); have["pillow"] = "13.0.0.post1"
    assert all(r["ok"] for r in RP.package_checks(RP.pins(REQ), pkg=have.get, importable=ok))


def test_pins_reject_a_loose_requirement(tmp_path):
    f = tmp_path / "r.txt"
    f.write_text("reportlab>=5\n", encoding="utf-8")
    with pytest.raises(ValueError):
        RP.pins(f)


def test_preflight_package_rows_are_required_in_the_real_check():
    rows = [r for r in RP.checks() if r["check"].startswith("package ")]
    assert {r["check"] for r in rows} == {f"package {n}=={v}" for n, v in RP.pins(REQ).items()}
    assert all(r["required"] for r in rows)
