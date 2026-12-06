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

