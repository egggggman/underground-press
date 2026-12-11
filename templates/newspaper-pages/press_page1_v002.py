#!/usr/bin/env python3
"""UP-019 Portland Front Page CANDIDATE v002 (denser, more varied, more illustrated). v001 and the Golden Image are untouched.

Words are verbatim sentences from accepted Page 2 / Page 3 copy (after the UP-019 reader-facing copy edits), the UP-018 poll frame,
inventory records and the real ten-page map. The lead art slot is a vector STAND-IN for commission AD-P01-01; it deliberately shows
no countable figures and no identifiable person. Not final art; not promoted without HQ visual approval.

    python press_page1_v002.py     # writes issues/issue_001/production/page-1-portland/v002/
"""
from __future__ import annotations

import json
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import press_pages as P
import press_pages_5_10 as Q
import press_props as pp
import up018 as U

e = Q.e
VER = "v002"
OUT = P.PROD / "page-1-portland" / VER
Q.RELPATH = "../" * 5
NAME = "issue_001_page_1_portland_candidate_v002"
CAP_SVG = Q.RELPATH + "templates/puzzle-dojo/golden-skin/components/sewer-cap.svg"      # the exact approved No. 001 artwork used on Page 9

C2 = P.parse_copy(P.PROD / "city-beat/COPY.md")
C3 = P.parse_copy(P.PROD / "neighborhood-watch/COPY.md")

INDEX = [("City Beat", "2"), ("Crime & Neighborhood Watch", "3"), ("Editorial & Opinion", "4"), ("Arts, Music & Entertainment", "5"),
         ("Business & Neighborhood Life", "6"), ("Community & Classifieds", "7"), ("Puzzle Dojo", "8-9"), ("Back Page", "10")]

# (source, text): every string must appear verbatim in the named accepted copy
STORY = [("city-beat", "Two residents reported quick steps near a locked waterfront service entrance after midnight. One believed there were four people; the other heard “maybe two, moving badly.” Neither saw faces."),
         ("neighborhood-watch", "A shopkeeper near the waterfront said a rear latch was bent inward sometime after the last delivery. The shopkeeper heard two sets of steps and later found three muddy marks. “That does not make three people,” the shopkeeper said. “It makes three marks.” Nothing was reported missing."),
         ("neighborhood-watch", "The descriptions overlap at the edges—dark clothing, quick movement, little conversation—but none supplies a clear face, name, or shared destination."),
         ("neighborhood-watch", "The newsroom has not confirmed that such a group caused these incidents—or that the name identifies a real organization at all.")]
KNOW = ("neighborhood-watch", "Confirmed: neighbors filed multiple accounts; several latches were damaged or worn; closing routines changed. Unconfirmed: a single group caused every incident; the black clothing matches; “Foot Clan” names an organization; pizza orders identify anybody involved.")
PULL = ("neighborhood-watch", "“That does not make three people,” the shopkeeper said. “It makes three marks.”")
WEATHER = ("city-beat", "Fog may erase the far end of the block before breakfast.")
TRANSIT = [("city-beat", "Step-free passage remains open by the long ramp; expect a short wait."),
           ("city-beat", "The first below-street delivery loop is running one bell-cycle behind while crews walk loads through the fog.")]
S2_DEK = ("city-beat", "On the working waterfront and in the passages below it, shorter sightlines make ordinary sounds carry more of the load. Neighbors agree on caution. They do not always agree on what they heard.")
S2_BODY = ("city-beat", "The fog came in low enough to erase the end of a wharf before the first coffee had cooled. Aboveground, chains knocked against metal posts and a ferry horn arrived from somewhere beyond the white.")
ADVICE = ("city-beat", "slow down at blind corners, keep lamps below the line of sight, answer a neighborhood bell once, and give carts the wall side.")
FOGLINE = ("city-beat", "Fog carries sound. It does not carry certainty.")
NOTES = [("LATCH TABLE", "neighborhood-watch-or-city", "Volunteer repair crews checked eleven shop latches and found three that needed a second screw. Owners were shown the repair before it was made. No fee; donations of usable hardware accepted."),
         ("RETURNED", "city-beat", "A produce crate missing from the press drop reappeared beside the long ramp, empty, dry, and carrying a note that read, “WRONG TURN.” Nobody has claimed the handwriting. The desk is treating it as a found item, not a threat.")]
HEAD = ("QUICK STEPS AT THE", "WATERFRONT DOOR")
DEK = "Four people, or maybe two. Nobody saw a face."
CAPTION = "Fog at the waterfront service door."
TICKER = "Meet beneath the green lamp at seven."          # CLS-016 copy (verbatim)


def stand_in() -> str:
    """Vector stand-in for AD-P01-01: fog, a locked service door, a hanging lamp, and soft overlapping shadows with NO countable figures."""
    return ("<svg xmlns='http://www.w3.org/2000/svg' viewBox='0 0 326 230' width='100%' height='100%' preserveAspectRatio='xMidYMid slice'>"
            "<defs><linearGradient id='fg' x1='0' y1='0' x2='0' y2='1'><stop offset='0' stop-color='#33423f'/><stop offset='.7' stop-color='#8d9a93'/><stop offset='1' stop-color='#c9d0c4'/></linearGradient>"
            "<radialGradient id='gl'><stop offset='0' stop-color='#f2d27a' stop-opacity='.95'/><stop offset='1' stop-color='#f2d27a' stop-opacity='0'/></radialGradient>"
            "<filter id='bl'><feGaussianBlur stdDeviation='3.2'/></filter></defs>"
            "<rect width='326' height='230' fill='url(#fg)'/>"
            "<rect x='196' y='40' width='84' height='150' fill='#202420' stroke='#171812' stroke-width='3'/><rect x='205' y='52' width='66' height='132' fill='#2b302a' stroke='#171812' stroke-width='2'/>"
            "<rect x='205' y='118' width='66' height='5' fill='#171812'/><circle cx='262' cy='140' r='3.2' fill='#d9a441'/><path d='M222 62h22v10h-22z' fill='#171812'/>"
            "<line x1='60' y1='0' x2='60' y2='58' stroke='#171812' stroke-width='3'/><rect x='52' y='58' width='16' height='22' rx='3' fill='#d9a441' stroke='#171812' stroke-width='2'/>"
            "<circle cx='60' cy='70' r='44' fill='url(#gl)'/>"
            "<ellipse cx='110' cy='200' rx='190' ry='40' fill='#e3e8de' opacity='.7'/>"
            "<g filter='url(#bl)' fill='#14151a' opacity='.82'><ellipse cx='118' cy='168' rx='15' ry='38'/><ellipse cx='150' cy='176' rx='19' ry='34'/><ellipse cx='176' cy='170' rx='12' ry='30'/><ellipse cx='136' cy='190' rx='40' ry='14'/></g>"
            "<ellipse cx='170' cy='208' rx='190' ry='30' fill='#e3e8de' opacity='.62'/>"
            "<path d='M0 214c60-12 120 4 190-6s100 4 136-2v24H0z' fill='#171812' opacity='.28'/></svg>")


def story_html() -> str:
    return "".join(f"<p style='margin:0 0 .55em'>{e(t)}</p>" for _, t in STORY) + "<p style='margin:0'><b>See THREE CORRIDORS, Page 3.</b></p>"


def build() -> str:
    b = P.chrome("FIRST EDITION!", "PORTLAND ABOVE / PORTLAND BELOW", "50¢")
    b += ("<div class='abs title autow' data-max='88' data-min='40' style='left:18pt;top:40pt;width:700pt;height:80pt;white-space:nowrap'>THE UNDERGROUND PRESS</div>")
    b += ("<svg class='abs' style='left:724pt;top:44pt;width:54pt;height:54pt' viewBox='-30 -30 60 60'><circle r='27' fill='#2a2418' stroke='#171812' stroke-width='1.6'/>"
          "<circle r='23' fill='none' stroke='#c9b27c' stroke-width='1' stroke-dasharray='2 1.6'/><circle r='19' fill='none' stroke='#c9b27c' stroke-width='.8'/>"
          "<text y='7' text-anchor='middle' font-family='Bangers' font-size='21' fill='#e9d6a4'>UP</text></svg>")
    b += "<div class='abs sub' style='left:20pt;top:112pt'>INDEPENDENT. INQUISITIVE. OCCASIONALLY PIZZA-STAINED.</div>"
    b += "<div class='abs rule2' style='top:132pt'></div>"
    b += ("<div class='abs sub' style='left:20pt;top:142pt;width:752pt;display:flex;justify-content:space-between'><span>ISSUE 001</span>"
          "<span>PORTLAND ABOVE / PORTLAND BELOW</span><span>FIRST EDITION</span></div>")
    # row 1: varied furniture
    b += Q.bx("green", "TODAY'S WEATHER", f"<p class='it'><b>FOG / LIGHT DRIZZLE.</b> {e(WEATHER[1])} <i>Details on Page 2.</i></p>", pp.cloud(26), mx=12)(14, 166, 200, 108)
    b += Q.bx("red", "TRANSIT WATCH", "".join(f"<p class='it'>{e(t)}</p>" for _, t in TRANSIT), pp.bell(18), mx=10.5)(222, 166, 238, 108)
    b += Q.bx("black", "PRESS STATUS", "<p class='it' style='font-family:Bangers;font-size:25pt;color:#8c2118;line-height:1;margin:2pt 0'>FIRST RUN</p><p class='it'><i>Mind the wet ink.</i></p>", "", mx=12)(468, 166, 132, 108)
    b += Q.at(608, 166, 170, 216, "adframe", f"<div class='mat' style='height:100%'><img src='{CAP_SVG}' alt='Portland Sewer Cap No. 001' style='width:100%;height:100%;object-fit:contain'></div>")
    b += (f"<div class='abs lead' style='left:14pt;top:282pt;width:586pt;height:104pt'><span class='l1 autow' data-max='54' data-min='26' style='width:586pt;white-space:nowrap'>{e(HEAD[0])}</span>"
          f"<span class='l2 autow' data-max='54' data-min='26' style='width:586pt;white-space:nowrap'>{e(HEAD[1])}</span></div>")
    b += f"<div class='abs dek auto' data-max='16' data-min='11' style='left:14pt;top:388pt;width:586pt;height:30pt'>{e(DEK)}</div>"
    # main band
    b += f"<div class='abs cols auto' data-max='11.2' data-min='8' style='left:14pt;top:430pt;width:216pt;height:342pt;column-count:1'><div style='font-family:Bebas Neue;letter-spacing:1.2pt;color:#1f4d36;margin-bottom:4pt'>BY THE UNDERGROUND PRESS NEWSROOM</div>{story_html()}</div>"
    b += Q.at(238, 430, 324, 226, "", f"<div style='width:100%;height:100%;border:2.4pt solid {Q.INK};box-shadow:3pt 3pt 0 rgba(23,24,18,.85);overflow:hidden'>{stand_in()}</div>")
    b += Q.at(238, 660, 324, 22, "cap", f"<b>{e(CAPTION)}</b>")
    b += (f"<div class='abs' style='left:238pt;top:690pt;width:324pt;height:82pt;border-top:3pt double {Q.INK};border-bottom:3pt double {Q.INK};display:flex;align-items:center;'>"
          f"<div class='auto' data-max='20' data-min='11' style='font-family:Bangers;color:{Q.RED};line-height:1.05;text-align:center;width:100%;height:100%;display:flex;align-items:center;justify-content:center'>{e(PULL[1])}</div></div>")
    b += Q.bx("red", "WHAT WE KNOW / WHAT WE DO NOT", f"<p class='it'>{e(KNOW[1])}</p>", pp.lantern(18), mx=11)(570, 430, 208, 176)
    b += Q.bx("brown", "FOR THE FOG SPELL", f"<p class='it'>The practical advice is smaller than the rumors: {e(ADVICE[1])} <i>{e(FOGLINE[1])}</i></p>", pp.bell(16), mx=11)(570, 614, 208, 158)
    # second band
    b += Q.bx("green", "WHEN THE FOG MOVES IN, THE BLOCK LISTENS", f"<p class='it'><b>{e(S2_DEK[1])}</b> {e(S2_BODY[1])} <i>Page 2.</i></p>", pp.cloud(20), mx=11)(14, 780, 336, 158)
    notes = "".join(f"<p class='it'><b>{e(t)}.</b> {e(x)}</p>" for t, _, x in NOTES)
    b += Q.bx("brown", "AROUND THE BLOCK", notes, pp.crate(18), mx=10.5)(358, 780, 200, 158)
    idx = "".join(f"<p class='it' style='display:flex;justify-content:space-between;margin:0 0 .25em'><span>{e(n)}</span><b>{p}</b></p>" for n, p in INDEX)
    b += Q.bx("black", "INSIDE THIS ISSUE", idx, "", mx=11)(566, 780, 212, 158)
    # third band: approved ads + teasers
    b += Q.adb("crust-bucket", "THE CRUST BUCKET")(14, 946, 200, 150)
    b += Q.adb("tonys-donuts", "TONY'S DONUTS")(222, 946, 200, 150)
    b += Q.bx("green", "PUZZLE DOJO", "<p class='it'>Crossword, sudoku, a pizza cipher and a neighborhood search wait on Pages 8-9.</p>", pp.crate(18), mx=11)(430, 946, 168, 150)
    b += Q.bx("red", "READER POLLS", f"<p class='it'>{e(U.POLL['instruction'])} {e(U.POLL['drop_box'])}</p>", pp.cloud(16), mx=10)(606, 946, 172, 150)
    b += P.pencil_note(14, 1104, 764, 52, TICKER.upper(), pp.lantern(30, 8))
    b += P.footer("THE UNDERGROUND PRESS / ISSUE 001 / FIRST EDITION / PAGE 1")
    css = P.CSS % {"paper": P.PAPER, "ink": Q.INK, "red": Q.RED, "green": Q.GREEN, "box": Q.BOX, "mustard": Q.MUSTARD, "grain": P.grain_uri()} \
        + Q.EXTRA_CSS % {"mustard": Q.MUSTARD, "ink": Q.INK, "box": Q.BOX, "red": Q.RED}
    return (f"<!doctype html><html lang='en'><head><meta charset='utf-8'><title>Issue 001 Page 1 Portland candidate {VER}</title>"
            f"<style>{P.font_css()}{css}</style></head><body><div class='page' id='page'>{b}<div class='grain'></div><div class='vig'></div></div><script>{Q.JS}</script></body></html>")


def main() -> int:
    OUT.mkdir(parents=True, exist_ok=True)
    h = OUT / f"{NAME}.html"
    h.write_text(build(), encoding="utf-8")
    import build_pages_5_10 as B
    rep, cov = B.render(h, OUT / f"{NAME}.png", OUT / f"{NAME}.pdf")
    from PIL import Image
    Image.open(OUT / f"{NAME}.png").convert("RGB").resize((1056, 1632), Image.LANCZOS).save(OUT / f"{NAME}.preview.jpg", quality=88)
    (OUT / f"{NAME}.fit.json").write_text(json.dumps({"page": "1-candidate", "version": VER, "metrics": cov, "fit": rep}, indent=1) + "\n")
    over = [r for r in rep if r["over"]]
    print("fitted zones", len(rep), "overflowing", len(over), cov)
    for r in over:
        print("  OVER", r["t"][:40], r["size"], r["fill"])
    return 1 if over else 0


if __name__ == "__main__":
    sys.exit(main())
