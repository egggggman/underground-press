"""UP-013: build the Art Desk transfer package (six self-contained commission folders + manifest + zip)."""
import hashlib, json, re, shutil, zipfile
from pathlib import Path
from PIL import Image, ImageDraw
ROOT = Path(__file__).resolve().parents[1]
AD = ROOT / "issues/issue_001/art-desk"
OUT = AD / "transfer"
GEN = AD / "_generated"
sys_path = ROOT / "tools"
import importlib.util
spec = importlib.util.spec_from_file_location("scan", sys_path / "art_register_scan.py"); scan = importlib.util.module_from_spec(spec); spec.loader.exec_module(scan)
S = json.load(open(AD / "scan.json"))
PACKETS = {"AD-P03-01": (3, 0), "AD-P05-01": (5, 0), "AD-P06-01": (6, 0), "AD-P07-01": (7, 0), "AD-P09-01": (9, 5), "AD-P10-01": (10, 0)}


def sha(p):
    return hashlib.sha256(Path(p).read_bytes()).hexdigest()


def main():
    if OUT.exists():
        shutil.rmtree(OUT)
    OUT.mkdir(parents=True); GEN.mkdir(exist_ok=True)
    manifest = {}
    for pid, (pg, idx) in PACKETS.items():
        d = OUT / pid; d.mkdir()
        shutil.copy(AD / "packets" / f"{pid}.md", d / "BRIEF.md")
        crop = S[str(pg)][idx]["crop"].replace(".jpg", "")
        shutil.copy(AD / "packets" / f"{crop}.existing.jpg", d / "existing_art_crop.jpg")
        if pid == "AD-P09-01":
            shutil.copy(AD / "packets" / "p09_05.source_raster_1536x1024.png", d / "source_raster_1536x1024.png")
        html, png = scan.PAGES[pg]
        it = S[str(pg)][idx]
        im = Image.open(png).convert("RGB"); sx = im.width / 792
        dr = ImageDraw.Draw(im)
        box = [it["x"] * sx, it["y"] * sx, (it["x"] + it["w"]) * sx, (it["y"] + it["h"]) * sx]
        dr.rectangle(box, outline=(210, 30, 30), width=10)
        im.resize((880, round(im.height * 880 / im.width)), Image.LANCZOS).save(d / f"context_page_{pg}_slot_outlined.jpg", quality=86)
        b = (d / "BRIEF.md").read_text()
        b = b.replace("`packets/", "`").replace(f"{crop}.existing.jpg", "existing_art_crop.jpg").replace("p09_05.source_raster_1536x1024.png", "source_raster_1536x1024.png")
        (d / "BRIEF.md").write_text(b)
        manifest[pid] = {f.name: {"sha256": sha(f), "bytes": f.stat().st_size} for f in sorted(d.iterdir())}
    (OUT / "README.md").write_text("""# Art Desk transfer package (UP-013, Issue 001)

Six self-contained commissions. Each folder holds BRIEF.md (editorial content, exact slot size, house style, acceptance criteria), the existing art crop, a page render with the slot outlined in red, and for AD-P09-01 the approved source raster to be corrected.
Order: AD-P09-01 (correction, lowest risk) -> AD-P10-01 -> AD-P07-01 -> AD-P03-01 -> AD-P05-01 -> AD-P06-01 (Quality Shop facts need human verification before print; see ../EDITORIAL_VERIFICATION.md).
Rules: nothing here is approved art; nothing replaces approved art without an explicit HQ decision; no readable text in the art unless the brief lists it; no New York or real-business signage; Page One (the Golden Image) is reference only.
Integrity: `manifest.json` lists sha256 for every file; the same folder is zipped as `_generated/UP-013_art_desk_transfer.zip` (not tracked).
""")
    (OUT / "manifest.json").write_text(json.dumps(manifest, indent=1))
    z = GEN / "UP-013_art_desk_transfer.zip"
    with zipfile.ZipFile(z, "w", zipfile.ZIP_DEFLATED) as zf:
        for f in sorted(OUT.rglob("*")):
            if f.is_file():
                zf.write(f, f.relative_to(OUT.parent))
        zf.write(AD / "EDITORIAL_VERIFICATION.md", "art-desk/EDITORIAL_VERIFICATION.md") if (AD / "EDITORIAL_VERIFICATION.md").exists() else None
        zf.write(AD / "ART_DESK_REGISTER.md", "art-desk/ART_DESK_REGISTER.md")
    print(z, z.stat().st_size, {k: len(v) for k, v in manifest.items()})


if __name__ == "__main__":
    main()
