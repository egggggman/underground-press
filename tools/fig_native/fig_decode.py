#!/usr/bin/env python3
"""Read-only decoder for native Figma `.fig` files (fig-kiwi). UP-016C.

    python3 -I tools/fig_native/fig_decode.py FILE.fig OUTDIR [--dump-json]

Writes to OUTDIR (never touches FILE.fig):
  manifest.json        source SHA-256, size, fig-kiwi version, chunk sizes, node/type counts
  canvases.csv         every page (CANVAS) and its top-level frames with size and position
  text_nodes.csv       every TEXT node: frame path, characters, font, size, line height, tracking, fills, x/y
  paints.csv           solid and image paints per node (image hash -> images/ file)
  images.csv           images/ files, size, SHA-256, referencing node names
  specs/<name>.md      Figma "spec block" documents (headings, paragraphs, lists, tables) as Markdown
  images/              the embedded rasters (copied out of the archive, named by hash)
  message.json         full decoded Message (only with --dump-json; ~100 MB)

Not a Figma replacement: no rendering, no write-back. Transforms are composed for translation only
(rotation/scale on ancestors is ignored; see docs/figma-native-recovery/README.md).
Dependencies: Python 3.9+ stdlib; zstd via the `zstandard` package, the `zstd` CLI, or Node >= 22.15.
"""
import csv, hashlib, json, re, shutil, struct, subprocess, sys, zipfile, zlib
from collections import Counter, defaultdict
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import kiwi_decode as K  # noqa: E402


def zstd_decompress(data: bytes) -> bytes:
    try:
        import zstandard
        return zstandard.ZstdDecompressor().decompressobj().decompress(data)
    except ImportError:
        pass
    if shutil.which("zstd"):
        return subprocess.run(["zstd", "-dc"], input=data, capture_output=True, check=True).stdout
    if shutil.which("node"):
        js = "const z=require('zlib');const c=[];process.stdin.on('data',d=>c.push(d)).on('end',()=>process.stdout.write(z.zstdDecompressSync(Buffer.concat(c))))"
        return subprocess.run(["node", "-e", js], input=data, capture_output=True, check=True).stdout
    raise SystemExit("need one of: python 'zstandard', the 'zstd' CLI, or Node >= 22.15")


def read_canvas(blob: bytes):
    if blob[:8] != b"fig-kiwi":
        raise SystemExit("not a fig-kiwi canvas (magic %r)" % blob[:8])
    version = struct.unpack("<I", blob[8:12])[0]
    chunks, i = [], 12
    while i + 4 <= len(blob):
        n = struct.unpack("<I", blob[i:i + 4])[0]; i += 4
        chunks.append(blob[i:i + n]); i += n
    schema_raw = zlib.decompress(chunks[0], -15)           # raw deflate
    data = chunks[1]
    data_raw = zstd_decompress(data) if data[:4] == b"\x28\xb5\x2f\xfd" else zlib.decompress(data, -15)
    return version, [len(c) for c in chunks], schema_raw, data_raw


def decode(path: Path):
    z = zipfile.ZipFile(path)
    names = z.namelist()
    version, sizes, schema_raw, data_raw = read_canvas(z.read("canvas.fig"))
    defs = K.schema(schema_raw)
    root = next(i for i, d in enumerate(defs) if d["name"] == "Message")
    r = K.R(data_raw)
    msg = K.rd(r, defs, root)
    assert r.i == len(data_raw), "decoder did not consume the whole data chunk"
    return z, names, version, sizes, defs, msg, len(data_raw)


def spec_text(n):
    c = n.get("specBlockContent") or {}
    b = c.get("historyStringContentBuffer") or []
    return bytes(b).decode("utf8", "replace").strip("\x00") if b else ""


def spec_markdown(block, kids, key):
    out = []

    def table(node):
        rows = []
        for row in kids[key(node)]:
            rows.append([" ".join(spec_text(p).replace("\n", " ").replace("|", "\\|") for p in walk(c) if p.get("specBlockType") == "PARAGRAPH").strip()
                         for c in kids[key(row)]])
        if rows:
            out.append("| " + " | ".join(rows[0]) + " |"); out.append("|" + "---|" * len(rows[0]))
            out.extend("| " + " | ".join(x) + " |" for x in rows[1:]); out.append("")

    def walk(n):
        yield n
        for c in kids[key(n)]:
            yield from walk(c)

    num = Counter()
    for c in kids[key(block)]:
        t = c.get("specBlockType"); s = spec_text(c).replace("\n", "  \n")
        if t == "TABLE":
            out.extend([""] if out and out[-1] != "" else []); table(c); continue
        if t == "HEADING_1": out += ([""] if out and out[-1] != "" else []) + ["# " + s, ""]
        elif t == "HEADING_2": out += ([""] if out and out[-1] != "" else []) + ["## " + s, ""]
        elif t == "HEADING_3": out += ([""] if out and out[-1] != "" else []) + ["### " + s, ""]
        elif t == "ORDERED_LIST_ITEM": num[0] += 1; out.append(f"{num[0]}. {s}")
        elif t == "UNORDERED_LIST_ITEM": out.append("- " + s)
        else:
            if s: out += [s, ""] if t == "PARAGRAPH" else [f"<!-- {t} --> {s}", ""]
        if t in ("ORDERED_LIST_ITEM", "UNORDERED_LIST_ITEM"): pass
        else: num[0] = 0
    return "\n".join(out) + "\n"


def main(argv):
    args = [a for a in argv[1:] if not a.startswith("--")]
    if len(args) != 2:
        print(__doc__); return 2
    src, outdir = Path(args[0]), Path(args[1])
    outdir.mkdir(parents=True, exist_ok=True)
    z, names, version, sizes, defs, msg, data_len = decode(src)
    nc = msg["nodeChanges"]
    key = lambda n: (n["guid"]["sessionID"], n["guid"]["localID"])
    byid = {key(n): n for n in nc}
    kids = defaultdict(list)
    for n in nc:
        p = n.get("parentIndex")
        if p: kids[(p["guid"]["sessionID"], p["guid"]["localID"])].append(n)
    for v in kids.values(): v.sort(key=lambda n: n["parentIndex"]["position"])

    def abspos(n, top):
        x = y = 0.0
        while n is not None:
            t = n.get("transform") or {}; x += t.get("m02", 0.0); y += t.get("m12", 0.0)
            if n is top: break
            p = n.get("parentIndex"); n = byid.get((p["guid"]["sessionID"], p["guid"]["localID"])) if p else None
        return x, y

    def walk(n, path=()):
        yield n, path
        for c in kids[key(n)]:
            yield from walk(c, path + (n.get("name") or n["type"],))

    hexs = lambda c: "#%02X%02X%02X" % tuple(round(c[k] * 255) for k in "rgb")
    sha = lambda b: hashlib.sha256(b).hexdigest()
    manifest = {"source": src.name, "source_sha256": sha(src.read_bytes()), "source_bytes": src.stat().st_size,
                "archive_entries": len(names), "fig_kiwi_version": version, "chunk_sizes": sizes,
                "schema_definitions": len(defs), "data_bytes_decoded": data_len,
                "meta": json.loads(z.read("meta.json")) if "meta.json" in names else None,
                "message_keys": list(msg), "node_count": len(nc), "blob_count": len(msg.get("blobs", [])),
                "node_types": dict(Counter(n["type"] for n in nc))}
    (outdir / "manifest.json").write_text(json.dumps(manifest, indent=1, ensure_ascii=False))

    doc = next((n for n in nc if n["type"] == "DOCUMENT"), None)
    with open(outdir / "canvases.csv", "w", newline="", encoding="utf-8") as f, \
         open(outdir / "text_nodes.csv", "w", newline="", encoding="utf-8") as ft, \
         open(outdir / "paints.csv", "w", newline="", encoding="utf-8") as fp:
        w = csv.writer(f); w.writerow(["canvas", "frame", "type", "w", "h", "x", "y", "children", "text_nodes"])
        wt = csv.writer(ft); wt.writerow(["canvas", "frame", "path", "characters", "font", "style", "size", "line_height", "letter_spacing", "x", "y", "w", "h", "fill"])
        wp = csv.writer(fp); wp.writerow(["canvas", "frame", "node", "type", "role", "paint", "color_or_image_hash"])
        for cv in kids[key(doc)] if doc else []:
            for top in kids[key(cv)]:
                sz = top.get("size") or {}; tr = top.get("transform") or {}
                T = [(n, p) for n, p in walk(top) if n["type"] == "TEXT"]
                w.writerow([cv.get("name"), top.get("name"), top["type"], sz.get("x"), sz.get("y"), tr.get("m02"), tr.get("m12"), len(kids[key(top)]), len(T)])
                for n, p in T:
                    x, y = abspos(n, top); fn = n.get("fontName") or {}; lh = n.get("lineHeight") or {}; ls = n.get("letterSpacing") or {}
                    fills = [hexs(q["color"]) for q in n.get("fillPaints") or [] if q["type"] == "SOLID"]
                    wt.writerow([cv.get("name"), top.get("name"), " > ".join(p[1:]), (n.get("textData") or {}).get("characters", ""), fn.get("family"), fn.get("style"),
                                 n.get("fontSize"), f'{lh.get("value")}{lh.get("units","")}', f'{ls.get("value")}{ls.get("units","")}', round(x, 2), round(y, 2),
                                 (n.get("size") or {}).get("x"), (n.get("size") or {}).get("y"), ";".join(fills)])
                for n, p in walk(top):
                    for role, key_ in (("fill", "fillPaints"), ("stroke", "strokePaints")):
                        for q in n.get(key_) or []:
                            if q["type"] == "SOLID": wp.writerow([cv.get("name"), top.get("name"), n.get("name"), n["type"], role, "SOLID", hexs(q["color"])])
                            elif q["type"] == "IMAGE": wp.writerow([cv.get("name"), top.get("name"), n.get("name"), n["type"], role, "IMAGE", bytes(q["image"]["hash"]).hex()])

    # embedded images
    imgdir = outdir / "images"; imgdir.mkdir(exist_ok=True)
    users = defaultdict(set)
    for n in nc:
        for q in n.get("fillPaints") or []:
            if q["type"] == "IMAGE": users[bytes(q["image"]["hash"]).hex()].add(n.get("name") or "")
    with open(outdir / "images.csv", "w", newline="", encoding="utf-8") as f:
        w = csv.writer(f); w.writerow(["file", "bytes", "sha256", "referenced_by_count", "example_names"])
        for nm in sorted(x for x in names if x.startswith("images/") and not x.endswith("/")):
            b = z.read(nm); h = nm.split("/")[-1]; (imgdir / h).write_bytes(b)
            w.writerow([h, len(b), sha(b), len(users.get(h, ())), " | ".join(sorted(users.get(h, ()))[:3])])

    # spec blocks -> Markdown
    sdir = outdir / "specs"; sdir.mkdir(exist_ok=True)
    seen = Counter()
    for n in nc:
        if n["type"] == "SPEC_BLOCK" and n.get("name") and kids[key(n)] and n.get("size"):
            slug = re.sub(r"[^A-Za-z0-9]+", "_", n["name"]).strip("_")[:80] or "spec"
            seen[slug] += 1
            (sdir / (slug + (f"_{seen[slug]}" if seen[slug] > 1 else "") + ".md")).write_text(spec_markdown(n, kids, key), encoding="utf-8")
    if "--dump-json" in argv:
        (outdir / "message.json").write_text(json.dumps(msg, default=lambda o: o.hex() if isinstance(o, bytes) else str(o)))
    print(json.dumps({k: manifest[k] for k in ("source_sha256", "fig_kiwi_version", "node_count", "blob_count")}), "->", outdir)
    return 0


if __name__ == "__main__":
    raise SystemExit(main(sys.argv))
