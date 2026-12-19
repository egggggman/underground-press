# Workstation storage policy

Source: HQ Workstation Storage Consolidation Directive 001 (2026-12-19). Decision D-017.

## Rules

1. `C:\projects` is the mandatory root for every new local project workspace. Create no new project directory directly
   under `C:\`. This applies to people, Claude and Codex alike.
2. Underground Press work goes in the folder that fits:

   | Folder under `C:\projects\underground-press\` | Holds |
   |---|---|
   | `active` | current checkouts and render clones |
   | `archive` | historical checkouts, kept as evidence |
   | `diagnostics` | probe and diagnosis folders |
   | `packages` | unzipped render packages |
   | `evidence` | migration manifests, evidence bundles, patches and status snapshots |
   | `print-ready` | files for physical deliverables |

3. Do not modify or delete archived evidence, and do not recreate a relocated checkout at its old path.
4. Evidence records, directives and manifests keep the path where the work actually ran. Do not rewrite them; use the
   table below to find the folder today.
5. Never run a render inside `archive`. Use a new clone under `active`.

## Relocated on 2026-12-19

Workstation manifest: `C:\projects\underground-press\evidence\migration-20261219-110828.csv`.

| Historical path | Now under `C:\projects\underground-press\` | Commit |
|---|---|---|
| `C:\up-proof-001` | `archive\up-proof-001` | `0f12444c9de11d8e2bb78c91928f15192e61df25` |
| `C:\up-v006` | `archive\up-v006` | `348763bf74611b8040db2d970152e2448fdab7cb` |
| `C:\up-pr48` | `archive\up-pr48` | `63baf651f65ecd8c398c5b541a6cd07348f5b66e` |
| `C:\up-pr48b` | `archive\up-pr48b` | `dedfb71e6954be06c86d35e74d0c954078761c52` |
| `C:\up-f2-diagnosis` | `diagnostics\up-f2-diagnosis` | |
| `C:\up-f2-focus` | `diagnostics\up-f2-focus` | |
| `C:\up-f2-probe-dedfb71` | `diagnostics\up-f2-probe-dedfb71` | |
| `C:\up-render-package-63baf65` | `packages\up-render-package-63baf65` | |
| `C:\up-render-package-dedfb71` | `packages\up-render-package-dedfb71` | |

## Temporary exception: `C:\up-pr48c`

This clone holds the accepted Windows production run (`8cd0d7d`). It stays where it is. Status on 2026-12-19: **not
cleared to move.** No evidence bundle was found on the workstation, and no branch records a completed transfer.

Before it moves to `archive\up-pr48c`:

1. The read-only collector has run, and its zip parts are stored outside the clone (use `evidence`).
2. The transferred files pass the checks in
   [PRODUCTION_VALIDATION_ACCEPTANCE_2026-12-18.md](../issues/issue_001/production/sprint-2026-12-13/PRODUCTION_VALIDATION_ACCEPTANCE_2026-12-18.md),
   and the result is recorded there.
3. Visual acceptance and print approval are recorded. HQ confirmed this stronger hold on 2026-12-19: a verified transfer
   alone does not release the folder.
4. HQ authorizes the relocation.

Move it, never re-clone it: most outputs are untracked or git-ignored, so a new clone would not contain them.

## Python virtual environments

A `.venv` is not portable. After a move, `python.exe` still starts, but the launchers in `.venv\Scripts` (`pip.exe`,
`pytest.exe`, `playwright.exe`) and the activate scripts still point to the old path.

- Never repair or rebuild a `.venv` inside archived evidence.
- For new work, create a new `.venv` in the new clone from its pinned requirements file. Do not copy one across.
- Always call `.venv\Scripts\python.exe -m pip` (or `-m pytest`), not the launchers.
- The clones `up-proof-001`, `up-pr48`, `up-pr48b` and `up-pr48c` all use the base interpreter in
  `C:\projects\tmt-current\.durable001-environment\python31315`. Moving or deleting that folder breaks all four.
