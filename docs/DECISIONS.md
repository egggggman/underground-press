# Production Decisions

## D-001: Source assets are the repository record

Editable SVG, structured data, documentation, and production scripts are versioned. Proof PDFs, preview renders, screenshots, temporary exports, and transport archives are not.

## D-002: SVG is the visual master format

Reusable components remain editable vectors with live content fields written as `[[FIELD_NAME]]`. Print-only outlined copies must not replace the masters.

## D-003: Generated output stays separate

Generated catalogs, issue proofs, print exports, and previews are reproducible output. Published milestones may be archived only through an explicit editorial decision.

## D-004: Every page tells three stories

Layouts should carry a primary story, a secondary story, and a discovery element. Unused space should become meaningful editorial texture rather than stretched content.

## D-005: Controlled imperfection is part of the system

Small rotations, registration drift, paper texture, and ink variation may support the 1991 offset-print character, but never at the expense of readability.

## D-006: Licensed fonts are not stored

Font stacks are documented as tokens. Font binaries remain outside the repository and are handled during production or press handoff.

## D-007: Portland, Maine is the official setting

**Decision:** The Underground Press is officially set in Portland, Maine.

**Reason:** Portland provides a distinctive identity while preserving the TMNT-inspired underground setting.

**Status:** **LOCKED**

## D-008: Reader-facing time uses Sliding Time

**Decision:** The Underground Press publishes on a biweekly cadence, while reader-facing issues display no calendar year or date. Continuity advances through publication order and story consequences rather than a visible dated calendar.

**Reason:** Sliding Time preserves the rooted 1991 identity while allowing the neighborhood's ongoing story to breathe.

**Status:** **LOCKED**

## D-009: Canon follows publication

**Decision:** Foundational rules may be locked editorially, but non-foundational recurring features earn canon through successful publication.

**Reason:** Issue testing keeps promising ideas flexible until readers and editors have seen them function in the newspaper.

**Status:** **LOCKED**

## D-011: Puzzles must clear functional acceptance gates before approval

**Decision:** Every puzzle must pass source-data validation, independent solution verification, answer-key verification, printed-content fidelity, instruction completeness, physical legibility and human playtesting (`docs/PUZZLE_ACCEPTANCE_GATES.md`). Functional validation, visual approval and print approval are tracked as separate statuses. Issue 001 Prototype v0.1 Pages 8-9 are preserved as evidence; corrections live in the separately versioned `functional-v1` set.

**Reason:** Prototype v0.1 passed every existing validator, yet the editor could not solve the puzzles. Hashes and zone checks do not prove solvability.

**Status:** **LOCKED** (gates); functional-v1 content awaits editorial approval.

## D-012 - Puzzle Dojo originals are generated, seeded and independently validated (UP-009)

Status: proposed for HQ acceptance. Recurring Puzzle Dojo features use original, deterministic puzzles built from project vocabulary and canon, never an unidentified published puzzle. The repaired v0.1 crossword and sample Sudoku stay as regression fixtures. Acceptance gates G8 (provenance), G9 (originality) and G10 (difficulty assessment) are added to `docs/PUZZLE_ACCEPTANCE_GATES.md`. Automated validation never substitutes for human playtesting, and no puzzle is visually, print or publication approved by this decision.


## D-013 — UP-014 editorial closure (HQ, 2026-12-06)

**Accepted decisions, not publication approval.** Preserve UP-013A at `8aee7b93b00590485634790d223b61b34f60b316`, UP-012A, UP-011 and every earlier prototype. Accept the reported legacy dilation failure and corrected regression results as engineering closure; no further treatment architecture absent a concrete visual defect.

- Sewer Cap numbering is continuous across issues; retain No. 001 PORTLAND unchanged. No. 002 uses Portland maritime and municipal inspiration and is fictional collectible art, not a documented infrastructure object. Do not infer approval of special-edition suffix rules.
- Seagullotine AD-P09-01: preserve composition and character; correct all three unsupported NYC signs and replace subway-style map with fictional Portland utility/service tunnels. Retain Mystery Chamber headline unchanged. Preserve original raster and SVG.
- Preserve historical crossword clue correction overlay `issues/issue_001/assets/puzzle-dojo/functional-v1/data/clue_corrections.json`; do not modify retired masters.
- Retain Crust Bucket secondary spotlight (BSP-001) on Page 6 and advertisement on Page 9.
- Retain Quality Shop in development; withhold unsupported Shamos-family claims before publication. Apply [real-world editorial policy](EDITORIAL_REAL_WORLD_POLICY.md).
- B2 (`restrained_b2`) preferred, not visually accepted. Preserve all comparison samples; no whole-issue propagation until editor accepts.
- Six commissions may enter artwork production; integration requires separate approved version and proof. See [integration register](../issues/issue_001/art-desk/INTEGRATION_UP014.md).

PR #38 stays draft/unmerged; no publication or print approval.

## D-014 — UP-016C Figma integration closed (HQ directive, 2026-12-10)

Figma design integration is **complete**: the native `.fig` was decoded (UP-016B) and the only accepted design deltas not already in production — Page 8–9 lower masthead rule `#8C2118` and footer strip `#143F2C` — are applied through `templates/puzzle-dojo/styled-v1/build_decor_up016c.py`. GitHub production sources are the sole authoritative implementation foundation; Figma is an archived visual-design reference (`issues/issue_001/figma-archive/`). Native-file reading is preserved in [FIGMA_NATIVE_RECOVERY.md](FIGMA_NATIVE_RECOVERY.md). Remaining work is tracked in `issues/issue_001/production/up-016c/PRODUCTION_REGISTER.md`. Not print approval, not publication approval; PR #38 stays draft.

## D-015 — UP-018 editorial closure (HQ directive, 2026-12-10)

HQ decisions on ER-01..ER-16 are recorded in `issues/issue_001/production/up-018/editorial_decisions.json` with separate fields for HQ decision, implementation, verification and creative status. Recording a decision does not resolve it. The Golden Image remains permanently locked; a separate Portland Front Page candidate needs HQ visual approval. Issue 001 / First Edition / 50¢ / no printed date. Quality Shop quotation (LTR-010) stays on hold and publication is blocked while unresolved. PR #38 stays draft; no merge, print approval or publication authorization.

## D-016 — UP-019 artistic and editorial completion (HQ directive, 2026-12-10)

The seven UP-018 HQ approvals are recorded in `issues/issue_001/production/up-019/editorial_decisions.json`, with approved direction, implemented change, pending artwork, visual acceptance, technical validation, print acceptance and publication authorization kept as separate fields. Structural acceptance of the Portland Front Page v001 is not visual approval of v002. Harbor Wrap & Roll and The Wandering Gull Tap replace the unsupported Quality Shop and Great Lost Bear features by versioned overlays (originals and historical records retained); **ER-10 is closed** (this removes one blocker only). The crossword is unchanged (`up-019/CROSSWORD_DEPENDENCY_FINDING.md`). Seven independent Art Desk briefs are under `issues/issue_001/art-desk/briefs-up019/`; no final art was generated. The Golden Image checksum discrepancy is explained, not modified (`up-019/GOLDEN_IMAGE_CHECKSUM_INVESTIGATION.md`). PR #38 stays draft; no merge, print approval or publication authorization.

## D-017 — Workstation storage root (HQ Directive 001, 2026-12-19)

`C:\projects` is the mandatory root for all new local project workspaces; Underground Press uses `C:\projects\underground-press`. Historical execution paths in evidence records stay as written, and archived evidence is not modified, deleted or recreated. `C:\up-pr48c` is a temporary exception: it stays in place until its evidence transfer is verified, visual acceptance and print approval are recorded, and HQ authorizes the move. Rules, relocated paths and virtual environment limits: [WORKSTATION_STORAGE.md](WORKSTATION_STORAGE.md). Authorizes no rendering, production change, print approval or publication.
