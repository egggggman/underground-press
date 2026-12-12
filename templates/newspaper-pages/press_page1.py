#!/usr/bin/env python3
"""UP-018 Portland Front Page CANDIDATE (ER-01/02/03/04). A separate, versioned review candidate.

The locked Golden Image (design-system/references/the-underground-press-golden-image.png) is never read for writing, modified
or replaced. Words are verbatim sentences from accepted Page 2 / Page 3 copy, the UP-018 poll frame, and the real ten-page map.

    python press_page1.py            # writes issues/issue_001/production/page-1-portland/v001/
"""
from __future__ import annotations

import json
import re
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import press_pages as P
import press_pages_5_10 as Q
import press_props as pp
import up018 as U

e = Q.e
VER = "v001"
OUT = P.PROD / "page-1-portland" / VER
Q.RELPATH = "../" * 5        # issues/issue_001/production/page-1-portland/v001/ -> repo root
NAME = "issue_001_page_1_portland_candidate"

# the real production page map (Pages 8-9 are the two-page Puzzle Dojo spread)
INDEX = [("City Beat", "2"), ("Crime & Neighborhood Watch", "3"), ("Editorial & Opinion", "4"), ("Arts, Music & Entertainment", "5"),
         ("Business & Neighborhood Life", "6"), ("Community & Classifieds", "7"), ("Puzzle Dojo", "8-9"), ("Back Page", "10")]

STORY = [  # verbatim from accepted copy: (source, text)
    ("city-beat", "Two residents reported quick steps near a locked waterfront service entrance after midnight. One believed there were four people; the other heard “maybe two, moving badly.” Neither saw faces."),
    ("neighborhood-watch", "A shopkeeper near the waterfront said a rear latch was bent inward sometime after the last delivery. The shopkeeper heard two sets of steps and later found three muddy marks. “That does not make three people,” the shopkeeper said. “It makes three marks.” Nothing was reported missing."),
    ("neighborhood-watch", "The descriptions overlap at the edges—dark clothing, quick movement, little conversation—but none supplies a clear face, name, or shared destination."),
    ("neighborhood-watch", "The newsroom has not confirmed that such a group caused these incidents—or that the name identifies a real organization at all."),
]
KNOW = ("neighborhood-watch", "Confirmed for this fictional Issue 001 report: neighbors filed multiple accounts; several latches were damaged or worn; closing routines changed. Unconfirmed: a single group caused every incident; the black clothing matches; “Foot Clan” names an organization; pizza orders identify anybody involved.")
WEATHER = ("city-beat", "Fog may erase the far end of the block before breakfast.")
TRANSIT = [("city-beat", "Step-free passage remains open by the long ramp; expect a short wait."),
           ("city-beat", "The first below-street delivery loop is running one bell-cycle behind while crews walk loads through the fog.")]
NOTE = "THREE MARKS ARE NOT THREE PEOPLE."
HEAD = ("QUICK STEPS AT THE", "WATERFRONT DOOR")
DEK = "Four people, or maybe two. Nobody saw a face."


def figures() -> str:
    sh = pp.shadow_figures(58, 190, 4, 2.2, "#14151a")
    return ("<svg xmlns='http://www.w3.org/2000/svg' viewBox='0 0 300 270' width='100%' height='100%' preserveAspectRatio='xMidYMid slice'>"
            "<defs><linearGradient id='fg' x1='0' y1='0' x2='0' y2='1'><stop offset='0' stop-color='#3b4a47'/><stop offset='1' stop-color='#9aa59c'/></linearGradient></defs>"
            "<rect width='300' height='270' fill='url(#fg)'/><rect x='168' y='60' width='70' height='150' fill='#242823' stroke='#171812' stroke-width='3'/>"
            "<rect x='176' y='72' width='54' height='132' fill='#30352f' stroke='#171812' stroke-width='2'/><circle cx='224' cy='140' r='3' fill='#d9a441'/>"
            "<circle cx='60' cy='70' r='9' fill='#e9d9ab' opacity='.9'/><rect x='58' y='78' width='4' height='60' fill='#171812'/>"
            "<ellipse cx='150' cy='215' rx='170' ry='36' fill='#dfe5dc' opacity='.55'/>" + sh +
            "<rect x='0' y='212' width='300' height='58' fill='#171812' opacity='.35'/></svg>")


def build() -> str:
    b = P.chrome("FIRST EDITION!", "PORTLAND ABOVE / PORTLAND BELOW", "50¢")
    b += (f"<div class='abs title autow' data-max='88' data-min='40' style='left:18pt;top:40pt;width:700pt;height:80pt;white-space:nowrap'>THE UNDERGROUND PRESS</div>")
    b += ("<svg class='abs' style='left:724pt;top:44pt;width:54pt;height:54pt' viewBox='-30 -30 60 60'><circle r='27' fill='#2a2418' stroke='#171812' stroke-width='1.6'/>"
          "<circle r='23' fill='none' stroke='#c9b27c' stroke-width='1' stroke-dasharray='2 1.6'/><circle r='19' fill='none' stroke='#c9b27c' stroke-width='.8'/>"
          "<text y='7' text-anchor='middle' font-family='Bangers' font-size='21' fill='#e9d6a4'>UP</text></svg>")
    b += "<div class='abs sub' style='left:20pt;top:112pt'>INDEPENDENT. INQUISITIVE. OCCASIONALLY PIZZA-STAINED.</div>"
    b += "<div class='abs rule2' style='top:132pt'></div>"
    b += ("<div class='abs sub' style='left:20pt;top:142pt;width:752pt;display:flex;justify-content:space-between'><span>ISSUE 001</span>"
          "<span>PORTLAND ABOVE / PORTLAND BELOW</span><span>FIRST EDITION</span></div>")
    b += Q.bx("green", "TODAY'S WEATHER", f"<p class='it'><b>FOG / LIGHT DRIZZLE.</b> {e(WEATHER[1])} <i>Details on Page 2.</i></p>", pp.cloud(22), mx=11)(14, 166, 170, 108)
    b += Q.bx("red", "TRANSIT WATCH", "".join(f"<p class='it'>{e(t)}</p>" for _, t in TRANSIT) + "<p class='it'><i>Info on Page 2.</i></p>", pp.bell(16), mx=10.5)(192, 166, 250, 108)
    b += Q.bx("black", "PRESS STATUS", "<p class='it' style='font-family:Bangers;font-size:26pt;color:#8c2118;line-height:1;margin:2pt 0'>FIRST RUN</p><p class='it'><i>Mind the wet ink.</i></p>", "", mx=12)(450, 166, 150, 108)
    cap = Q.RELPATH + "issues/issue_001/assets/puzzle-dojo/art/sewer-cap-portland-001.svg"
    b += Q.at(608, 166, 170, 216, "adframe", f"<div class='tab'><span>THIS WEEK'S SEWER CAP</span><span>NO. 001</span></div><div class='mat'><img src='{cap}' alt='Portland Sewer Cap No. 001'></div>"
              "<div class='tab' style='font-size:8.5pt'><span>PORTLAND &middot; SEE PAGE 9</span></div>")
    b += (f"<div class='abs lead' style='left:14pt;top:282pt;width:586pt;height:104pt'><span class='l1 autow' data-max='54' data-min='26' style='width:586pt;white-space:nowrap'>{e(HEAD[0])}</span>"
          f"<span class='l2 autow' data-max='54' data-min='26' style='width:586pt;white-space:nowrap'>{e(HEAD[1])}</span></div>")
    b += f"<div class='abs dek auto' data-max='16' data-min='11' style='left:14pt;top:388pt;width:586pt;height:30pt'>{e(DEK)}</div>"
    story = "".join(f"<p style='margin:0 0 .6em'>{e(t)}</p>" for _, t in STORY) + "<p style='margin:0'><b>See THREE CORRIDORS, Page 3 &middot; WHEN THE FOG MOVES IN, Page 2.</b></p>"
    b += f"<div class='abs cols auto' data-max='11.6' data-min='8' style='left:14pt;top:430pt;width:240pt;height:342pt;column-count:1'><div style='font-family:Bebas Neue;letter-spacing:1.2pt;color:#1f4d36;margin-bottom:4pt'>BY THE UNDERGROUND PRESS NEWSROOM</div>{story}</div>"
    b += Q.at(262, 430, 300, 270, "", f"<div style='width:100%;height:100%;border:2.4pt solid {Q.INK};box-shadow:3pt 3pt 0 rgba(23,24,18,.85);overflow:hidden'>{figures()}</div>")
    b += Q.at(262, 706, 300, 30, "cap", "<b>Review stand-in sketch.</b> Front Page lead art is not yet commissioned.")
    b += Q.bx("red", "WHAT WE KNOW / WHAT WE DO NOT", f"<p class='it'>{e(KNOW[1])}</p>", pp.lantern(18), mx=11.5)(570, 430, 208, 342)
    idx = "".join(f"<p class='it' style='display:flex;justify-content:space-between;margin:0 0 .3em'><span>{e(n)}</span><b>{p}</b></p>" for n, p in INDEX)
    b += Q.bx("black", "INSIDE THIS ISSUE", idx, "", mx=11.5)(14, 780, 250, 150)
    b += Q.bx("green", "PUZZLE DOJO", "<p class='it'>Crossword, sudoku, a pizza cipher and a neighborhood search wait on Pages 8-9.</p>", pp.crate(20), mx=11.5)(272, 780, 250, 150)
    b += Q.bx("red", "READER POLLS", f"<p class='it'>{e(U.POLL['instruction'])} {e(U.POLL['drop_box'])} <i>{e(U.POLL['disclaimer'])}</i></p>", pp.cloud(20), mx=11)(530, 780, 248, 150)
    b += Q.adb("crust-bucket", "THE CRUST BUCKET")(14, 938, 237, 158)
    b += Q.adb("tonys-donuts", "TONY'S DONUTS")(259, 938, 237, 158)
    b += Q.bx("brown", "TINY ADS. BIG CITY.", "<p class='it'>Classifieds, lost and found, and the community calendar are on <b>Page 7</b>.</p>", "", mx=12)(504, 938, 274, 158)
    b += P.pencil_note(14, 1104, 764, 52, NOTE, pp.lantern(30, 8))
    b += P.footer("THE UNDERGROUND PRESS / ISSUE 001 / FIRST EDITION / PAGE 1 (CANDIDATE v001)")
    css = P.CSS % {"paper": P.PAPER, "ink": Q.INK, "red": Q.RED, "green": Q.GREEN, "box": Q.BOX, "mustard": Q.MUSTARD, "grain": P.grain_uri()} \
        + Q.EXTRA_CSS % {"mustard": Q.MUSTARD, "ink": Q.INK, "box": Q.BOX, "red": Q.RED}
    return (f"<!doctype html><html lang='en'><head><meta charset='utf-8'><title>Issue 001 Page 1 Portland candidate {VER}</title>"
            f"<style>{P.font_css()}{css}</style></head><body><div class='page' id='page'>{b}<div class='grain'></div><div class='vig'></div></div><script>{Q.JS}</script></body></html>")


def main() -> int:
    OUT.mkdir(parents=True, exist_ok=True)
    h = OUT / f"{NAME}.html"
    h.write_text(build(), encoding="utf-8")
    sys.path.insert(0, str(Path(__file__).resolve().parent))
    import build_pages_5_10 as B
    rep, cov = B.render(h, OUT / f"{NAME}.png", OUT / f"{NAME}.pdf")
    from PIL import Image
    Image.open(OUT / f"{NAME}.png").convert("RGB").resize((1056, 1632), Image.LANCZOS).save(OUT / f"{NAME}.preview.jpg", quality=88)
    (OUT / f"{NAME}.fit.json").write_text(json.dumps({"page": "1-candidate", "version": VER, "metrics": cov, "fit": rep}, indent=1) + "\n")
    over = [r for r in rep if r["over"]]
    print("fitted zones", len(rep), "overflowing", len(over), cov)
    for r in rep:
        print("  ", r["t"][:32], r["size"], r["fill"], "OVER" if r["over"] else "")
    return 1 if over else 0


if __name__ == "__main__":
    sys.exit(main())
