# Issue 002 — Phase A: editorial and continuity smoke test

**Status: draft / not production, print or publication approval.**

The first physical prototype has been printed and owner-reviewed (reported by Nick); outside reader feedback remains pending. Issue 001's accepted Windows source checkpoint is `8cd0d7d2ce598b0e627cd324f3fed12dbe659bdc`. The draft PR #48 tip adds the subsequent validation-acceptance and prototype instructions only. This Issue 002 draft is stacked separately on that branch; it does not edit any accepted Issue 001 assets, records, world canon, shared builders or validation thresholds. The final Windows proof evidence has not been independently transferred and audited here; the accepted source is the continuity baseline, not a claim of publication.

## Editorial direction

**A Place to Wait.** The previously requested bench is the proposed follow-up; the unresolved waterfront-door file and WRONG TURN note remain mysteries. Report on shared routines rather than inventing a perpetrator. New events and cap design are proposals, not new canon. All ten departments retain their order, the motto and anonymous attribution. New edition uses Sliding Time (no date/year). No outside-reader feedback or poll results are fabricated.

- [Phase B editorial roadmap](EDITORIAL_ROADMAP.md) — continue the existing threads, introduce a small Back Cove investigation and develop fictional modular advertising; no production authorization.
- [Continuity register](CONTINUITY_REGISTER.md) — human-readable facts, threads, source links and boundaries.
- `editorial/continuity.json` — authoritative draft register with pin, evidence anchors, guards and open-thread dispositions.
- `editorial/issue.json` — ten-page editorial copy seed, secondary packages, discovery lines, new claims and art briefs. These are editorial drafts, not final copy inventory.
- `editorial/source_manifest.json` — 31 known Git blobs from the exact accepted Issue 001 commit.
- `assets/puzzle-dojo/` — four new issue-specific source records and seed config. Contains new Issue 002 answers: facilitator/editor only. Page 9 returns Issue 001 answers from its accepted source records.
- `tools/` — standalone issue-scoped continuity gate, seeded generator adapter, and simple HTML draft compiler. The existing Issue 001 production builder and validators remain intact.
- `tests/test_gate.py` — passing and deliberately failing checks, including source mismatch, rumor escalation, reused cap number and answer leakage.

## Run the draft on a fresh clone of this branch

Use the existing Python installation; this phase needs no additional packages for the source gate or HTML compile. Run from repository root. The accepted checkpoint must exist in Git. The generation adapter is replayed from verified pinned blobs in a temporary directory.

```powershell
py -3.13 issues/issue_002/tools/validate_issue.py --replay
py -3.13 issues/issue_002/tests/test_gate.py
py -3.13 issues/issue_002/tools/build_draft.py --out C:\projects\underground-press\active\up-issue002-draft-a
```

All commands must pass. Choose a fresh output directory outside the checkout. Output is a self-contained ten-page sized HTML editorial smoke preview plus a JSON validation summary; this uses the pinned front-page font declarations and house colors rather than modifying the accepted press masters. No outputs are committed. The preview intentionally uses brief boxes instead of commissioned artwork; don't treat it as the finished production layout or a playtest proof.

Optional browser smoke: use the already installed, validated workstation Playwright/Chromium environment, a fresh output directory, and append `--render-pdf` to the last command. The runner rejects page overflow and emits an editorial-draft PDF if Chromium succeeds. Browser, actual-size legibility, print shape, and puzzle layout/press gates must still be checked; Chromium is absent in the current environment. Do not run the old Issue 001 runner for Issue 002.

## Continuity rule

Before any content is accepted: check world rules and locked decisions, verify the exact source claim (and distinguish a report, memory, rumor, or prior-candidate item), link all affected threads, record any change as a new proposed fact with approval status, and never silently rewrite a predecessor. The validator checks structured links, hashes, anchors, chronology, thread dispositions, cap numbering, answer reuse, puzzle correctness and replay; it cannot determine whether an arbitrary new prose sentence is semantically contradictory. The editor must read the copy against the register and source. Source approval and physical/publication approvals are separate.

## Gates remaining before next production candidate

1. Check outside feedback and collect/inspect the Issue 001 final Windows evidence; reconcile any continuity changes against the printed prototype without rewriting it.
2. Review and approve Issue 002 copy, decide proposed events, new cap No. 003, and schedule specifics. Create actual issue-specific inventory entries; clear rights and fictional-world policy.
3. Make shared builders safely issue-parameterized in a separate scoped change, including content inventory, paths, asset bindings, art and puzzle data. Do not point Issue 002 at Issue 001 output paths. This Phase A compiler demonstrates the new issue's source and editorial assembly, not every production builder.
4. Integrate new artwork and the separate Puzzle Dojo newspaper-match study if accepted. Validate through the existing page contract, every puzzle acceptance gate, current proof fidelity, repository tests, and Windows render/integrity checks. Full human playtest and physical proof required.
5. Only on explicit acceptance, record durable events in world canon/timeline. No merges or publication authorized.

