# Native Figma (`.fig`) recovery — procedure, limits, reuse

Status: **archival capability** (UP-016C). Figma is no longer a production dependency of The Underground Press; this document keeps the ability to read a native `.fig` file if one is ever supplied again. It is deliberately not a Figma replacement: read-only, no rendering, no write-back.

## Verified source
| Item | Value |
|---|---|
| File | `The Underground Press — Issue 001.fig` (uploaded as `37058ecc-The_Underground_Press___Issue_001.fig`) |
| Size | 31,222,705 bytes |
| SHA-256 | `f06357bf644b03d608e2ccb45bee062c5b5d1928d670b4a9538048bfb24a40e0` |
| Exported (meta.json) | 2026-12-11T00:34:21Z |
| Container | ZIP, stored; 45 entries (incl. the `images/` directory): `canvas.fig`, `thumbnail.png`, `meta.json`, `images/<sha1>` ×41 |
| `canvas.fig` | magic `fig-kiwi`, **version 110**, 2,453,773 bytes |
| Decoded | 675 schema definitions; 14,461,143 data bytes (all consumed); 12,709 nodes; 4,073 blobs |

The `.fig` itself is not stored in the repository (31 MB, third-party design file). The inventories decoded from it are in `issues/issue_001/figma-archive/recovered/`.

## Procedure (what `tools/fig_native/fig_decode.py` automates)
1. Open the `.fig` as a ZIP. `canvas.fig` is the design; `images/` holds raster fills named by SHA-1 content hash; `meta.json` holds file name, export time and render size.
2. `canvas.fig`: 8-byte magic `fig-kiwi`, `uint32` little-endian version (110 here), then chunks, each `uint32` little-endian length followed by that many bytes.
3. Chunk 0 is the **Kiwi schema**, compressed as raw deflate (`zlib.decompress(b, -15)`). Chunk 1 is the **data message**, compressed with zstd (magic `28 b5 2f fd`; older files use raw deflate).
4. Parse the schema with Kiwi's binary encoding: `varuint` (LEB128) count, then per definition `string name`, `byte kind` (0 ENUM, 1 STRUCT, 2 MESSAGE), `varuint` field count and per field `string name`, `varint type` (negative = built-in: bool, byte, int, uint, float, string, int64, uint64; otherwise a definition index), `byte isArray`, `varuint value`.
5. Decode the data chunk as the schema's `Message`. Floats are Kiwi's rotated 32-bit form (first byte 0 means 0.0; otherwise rotate left 23 bits). Messages are `(field id varuint, value)` pairs ended by id 0. `tools/fig_native/kiwi_decode.py` implements this; success means the reader finishes exactly at the end of the data.
6. `Message.nodeChanges` is a flat list of nodes linked by `parentIndex.guid` and ordered by `parentIndex.position`. Rebuild the tree from it. Useful fields: `type` (DOCUMENT, CANVAS, FRAME, TEXT, VECTOR, ROUNDED_RECTANGLE, INSTANCE, SYMBOL, SPEC_BLOCK, VARIABLE…), `name`, `size{x,y}`, `transform{m02,m12}` (translation), `fillPaints`/`strokePaints` (SOLID colour 0–1 floats; IMAGE `image.hash` → `images/<hex>`), TEXT: `textData.characters`, `fontName`, `fontSize`, `lineHeight`, `letterSpacing`, `textData.styleOverrideTable` (per-run fonts), `derivedTextData` (baselines, glyph positions, outline blob ids).
7. `Message.blobs[i]` holds vector commands and glyph outlines referenced by id.
8. "Spec block" documents (the Directive notes) store text in `specBlockContent.historyStringContentBuffer` (UTF-8 bytes, Markdown inline syntax already present); structure is in the SPEC_BLOCK child tree (HEADING_n, PARAGRAPH, list items, TABLE → TABLE_ROW → TABLE_CELL → PARAGRAPH).

Run: `python3 -I tools/fig_native/fig_decode.py FILE.fig OUTDIR [--dump-json]` (about 12 s). Outputs `manifest.json`, `canvases.csv`, `text_nodes.csv`, `paints.csv`, `images.csv`, `specs/*.md`, `images/`.

## Dependencies
Python 3.9+ standard library only, plus one zstd decompressor: the `zstandard` package, the `zstd` CLI, or Node ≥ 22.15 (`zlib.zstdDecompressSync`). The last was used for the first recovery because package registries were unreachable. Treat `.fig` files as untrusted input: extract into a fresh directory and run with `python3 -I`.

## Known limitations
- Format version 110 only has been verified. Figma may change the schema; the embedded schema makes the decode self-describing, but field meanings can drift.
- Read-only. No render, no `.fig` writing, no Figma Make/Sites/Slides content.
- Transforms: `text_nodes.csv` positions add translations only; rotated or scaled ancestors are not composed.
- Auto-layout, constraints, component overrides, variables modes and effects are stored as raw fields and not interpreted.
- Fonts are not embedded; only family/style names (Figma may substitute fallbacks, e.g. Inter Bold on the Page 9 cipher sample).
- Imported SVG text may be split into positioned runs; duplicate outline/stroke text layers appear as repeated strings.
- `images/` are the rasters used in the file, which here are review proxies, never production masters.
- No bleed, CMYK or press data exists in a `.fig`.

## Reuse for other projects (no new application)
The decoder is generic to any fig-kiwi file, so a Cardcade GUI, DECKDAEMON or Field Guide design file can be read with the same command. Practical uses:
- **Tokens:** the file's `VARIABLE`/`VARIABLE_SET` nodes (this file carries "Field Guide Tokens": `color/cream`, `color/ink`, `color/mutagen-green`, `color/sewer-green`, `color/comic-red`, radii, spacing) and named text styles (`Field Guide/Display|Heading|Body|Caption`) are listed by `paints.csv`/`text_nodes.csv` and can seed CSS variables or JSON tokens.
- **Layout spec:** `canvases.csv` and `text_nodes.csv` give frame sizes and text geometry for comparing a built GUI against the design.
- **Spec notes:** `specs/*.md` turns designer notes and tables into repository Markdown.
- **Assets:** `images.csv` maps content hashes to node names so embedded art can be traced to its source.
Treat any output as a reference, then implement in the project's own sources. Do not add editing, rendering or sync features.
