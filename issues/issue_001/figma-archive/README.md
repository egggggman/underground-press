# Figma archive — Issue 001

**Status: archived visual-design reference. Not a production dependency (UP-016C).**
GitHub production sources are the sole authoritative implementation foundation.

Contents of `recovered/` (decoded by `tools/fig_native/fig_decode.py` from the `.fig` with SHA-256 `f06357bf…a40e0`, see `docs/FIGMA_NATIVE_RECOVERY.md`):
- `specs/` — Directive 003, 004, 004A and **005** notes (final design handoff and measured layout specification tables) as Markdown. Links point to Figma and may stop working; the text and tables are the durable record.
- `canvases.csv`, `text_nodes.csv`, `paints.csv`, `images.csv`, `manifest.json` — inventories of pages/frames, every text node (characters, font, size, leading, tracking, position), colours, and embedded raster mapping.
Embedded rasters are not committed (review proxies, 30 MB); they are reproducible from the `.fig`.

Rules that still apply to anything read from this archive: Page One is locked; no review proxy may replace a production asset; Directive 005 describes accepted layout decisions, not print approval or publication permission.
