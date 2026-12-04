"""More original vector spot art and dominant-art placeholders for Issue 001 Pages 4, 5, 6, 7 and 10.

Generic objects and an original gull only (no existing characters). Flat colour, ink outline, same house style as
press_props.py. All are placeholder-quality and meant to be replaced by approved artwork later."""
from __future__ import annotations

from press_props import CREAM, GREEN, INK, MUSTARD, PAPER, RED, SW, pencil, pin, svg

CORK = "#b98a55"


def _cork(w, h, uid):
    return (f'<defs><filter id="{uid}" x="0" y="0" width="100%" height="100%"><feTurbulence type="fractalNoise" baseFrequency="0.9" numOctaves="3" seed="7"/>'
            '<feColorMatrix values="0 0 0 0 .45  0 0 0 0 .3  0 0 0 0 .15  0 0 0 .55 0"/><feComposite in2="SourceGraphic" operator="in"/></filter></defs>'
            f'<rect x="3" y="3" width="{w-6}" height="{h-6}" rx="6" fill="{CORK}" stroke="{INK}" stroke-width="5"/>'
            f'<rect x="3" y="3" width="{w-6}" height="{h-6}" rx="6" fill="{CORK}" filter="url(#{uid})"/>'
            f'<rect x="3" y="3" width="{w-6}" height="{h-6}" rx="6" fill="none" stroke="#6b4a22" stroke-width="3" opacity=".6"/>')


def gull(x, y, s=1.0, flip=False):
    sx = -s if flip else s
    return (f'<g transform="translate({x} {y}) scale({sx} {s})">'
            f'<path d="M-6 52 V74 M6 52 V74 M-12 74 h12 M0 74 h12" stroke="{MUSTARD}" stroke-width="4" stroke-linecap="round" fill="none"/>'
            f'<path d="M-6 52 V74 M6 52 V74" stroke="{INK}" stroke-width="1.2" fill="none"/>'
            f'<path d="M-40 34 C-34 8 -8 0 14 6 C34 12 42 30 36 46 C28 60 -6 62 -26 56 C-38 52 -42 44 -40 34Z" fill="#f7f1df" stroke="{INK}" stroke-width="{SW}" stroke-linejoin="round"/>'
            f'<path d="M-30 30 C-14 22 8 24 26 38 C12 50 -14 52 -30 42Z" fill="#9aa0a8" stroke="{INK}" stroke-width="{SW}" stroke-linejoin="round"/>'
            f'<path d="M-38 36 L-58 44 L-40 46Z" fill="#9aa0a8" stroke="{INK}" stroke-width="{SW}" stroke-linejoin="round"/>'
            f'<circle cx="26" cy="-4" r="15" fill="#f7f1df" stroke="{INK}" stroke-width="{SW}"/>'
            f'<path d="M38 -6 L62 0 L38 6Z" fill="{MUSTARD}" stroke="{INK}" stroke-width="{SW}" stroke-linejoin="round"/>'
            f'<path d="M52 0.5 L62 0 L55 5Z" fill="{RED}"/>'
            f'<circle cx="30" cy="-7" r="2.8" fill="{INK}"/><circle cx="31" cy="-8" r=".9" fill="#fff"/>'
            f'<path d="M20 -16 q6 -4 12 -1" fill="none" stroke="{INK}" stroke-width="1.8" stroke-linecap="round"/></g>')


def note_card(x, y, w, h, rot, tint="#f4e8c6", lines=3, pinc=RED):
    ls = "".join(f'<path d="M{x+8} {y+18+i*10} H{x+w-8-(i%2)*14}" stroke="{INK}" stroke-width="1.6" stroke-linecap="round" opacity=".55"/>' for i in range(lines))
    return (f'<g transform="rotate({rot} {x+w/2} {y+h/2})"><rect x="{x+3}" y="{y+4}" width="{w}" height="{h}" fill="#000" opacity=".25"/>'
            f'<rect x="{x}" y="{y}" width="{w}" height="{h}" fill="{tint}" stroke="{INK}" stroke-width="{SW}"/>{ls}'
            f'<g transform="translate({x+w/2} {y+3})">{pin(pinc, 4.5)}</g></g>')


def editorial_cartoon(w=470, h=300):
    """A gull holding court over a bulletin board of unreadable notices (illustrates 'democracy with thumbtacks')."""
    b = _cork(w, h, "ck1")
    cards = [(22, 70, 92, 78, -4, "#f4e8c6", 3, RED), (126, 60, 84, 92, 3, "#e6d3a0", 4, GREEN),
             (222, 74, 96, 70, -2, "#f4e8c6", 2, RED), (330, 64, 110, 86, 2.5, "#dfe6d6", 4, "#2f7a3a"),
             (36, 168, 110, 96, 2, "#e6d3a0", 5, GREEN), (162, 176, 90, 84, -3, "#f4e8c6", 3, RED),
             (266, 170, 104, 100, 2, "#f4e8c6", 5, RED), (384, 176, 62, 78, -4, "#dfe6d6", 3, GREEN)]
    for c in cards:
        b += note_card(*c)
    b += f'<g transform="translate({w/2-40} 14)">{gull(40, 24, 1.15)}</g>'
    return svg(w, h, b)


def vinyl(cx, cy, r, label=RED):
    return (f'<circle cx="{cx+3}" cy="{cy+4}" r="{r}" fill="#000" opacity=".3"/>'
            f'<circle cx="{cx}" cy="{cy}" r="{r}" fill="#1b1c1f" stroke="{INK}" stroke-width="{SW}"/>'
            + "".join(f'<circle cx="{cx}" cy="{cy}" r="{r*f}" fill="none" stroke="#3a3c42" stroke-width="1"/>' for f in (.9, .8, .7, .6))
            + f'<path d="M{cx-r*.7} {cy-r*.3} A{r*.75} {r*.75} 0 0 1 {cx-r*.2} {cy-r*.72}" fill="none" stroke="#fff" stroke-width="2.4" opacity=".35" stroke-linecap="round"/>'
            f'<circle cx="{cx}" cy="{cy}" r="{r*.32}" fill="{label}" stroke="{INK}" stroke-width="{SW}"/><circle cx="{cx}" cy="{cy}" r="{r*.05}" fill="{CREAM}" stroke="{INK}" stroke-width="1.4"/>')


def cassette(x, y, w=150, rot=0):
    h = w * .64
    b = (f'<g transform="rotate({rot} {x+w/2} {y+h/2})"><rect x="{x+3}" y="{y+4}" width="{w}" height="{h}" rx="6" fill="#000" opacity=".28"/>'
         f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="6" fill="#d9a441" stroke="{INK}" stroke-width="{SW}"/>'
         f'<rect x="{x+w*.1}" y="{y+h*.1}" width="{w*.8}" height="{h*.42}" rx="3" fill="{CREAM}" stroke="{INK}" stroke-width="1.8"/>'
         f'<circle cx="{x+w*.3}" cy="{y+h*.31}" r="{h*.13}" fill="#1b1c1f" stroke="{INK}" stroke-width="1.6"/><circle cx="{x+w*.7}" cy="{y+h*.31}" r="{h*.13}" fill="#1b1c1f" stroke="{INK}" stroke-width="1.6"/>'
         f'<path d="M{x+w*.18} {y+h*.58} H{x+w*.82} L{x+w*.76} {y+h*.9} H{x+w*.24}Z" fill="#3b3d42" stroke="{INK}" stroke-width="1.8"/>'
         f'<circle cx="{x+w*.36}" cy="{y+h*.74}" r="{h*.05}" fill="{CREAM}"/><circle cx="{x+w*.64}" cy="{y+h*.74}" r="{h*.05}" fill="{CREAM}"/></g>')
    return b


def mic(x, y, s=1.0, rot=-14):
    return (f'<g transform="translate({x} {y}) rotate({rot}) scale({s})"><rect x="-5" y="40" width="10" height="64" rx="4" fill="#3b3d42" stroke="{INK}" stroke-width="{SW}"/>'
            f'<ellipse cx="0" cy="22" rx="20" ry="26" fill="#9aa0a8" stroke="{INK}" stroke-width="{SW}"/>'
            f'<path d="M-18 12 H18 M-20 22 H20 M-18 32 H18 M-8 -2 V46 M8 -2 V46" stroke="{INK}" stroke-width="1.4" opacity=".6"/>'
            f'<rect x="-9" y="44" width="18" height="8" fill="{RED}" stroke="{INK}" stroke-width="{SW}"/></g>')


def notes(x, y, s=1.0, col=CREAM):
    return (f'<g transform="translate({x} {y}) scale({s})" fill="{col}" stroke="{INK}" stroke-width="2.2" stroke-linejoin="round">'
            '<path d="M0 36 V4 L26 -2 V30" fill="none"/><ellipse cx="-5" cy="38" rx="8" ry="6"/><ellipse cx="21" cy="32" rx="8" ry="6"/>'
            '<path d="M0 4 L26 -2 V6 L0 12Z"/></g>')


def music_scene(w=470, h=300):
    """Record, cassette, microphone and notes on a halftone-green panel (placeholder arts spot)."""
    b = (f'<rect x="3" y="3" width="{w-6}" height="{h-6}" rx="6" fill="{GREEN}" stroke="{INK}" stroke-width="5"/>'
         + "".join(f'<circle cx="{14+i*18}" cy="{14+j*18}" r="2.2" fill="#2f6a4a" opacity=".7"/>' for i in range(int(w/18)) for j in range(int(h/18)))
         + f'<path d="M{w*.1} {h*.2} L{w*.3} {h*.1} L{w*.5} {h*.2} L{w*.7} {h*.1} L{w*.9} {h*.2}" stroke="{MUSTARD}" stroke-width="3" fill="none" stroke-dasharray="2 9" stroke-linecap="round"/>')
    b += vinyl(w*.34, h*.56, h*.36) + cassette(w*.52, h*.48, 150, 8) + mic(w*.86, h*.2, 1.25, -12)
    b += notes(w*.12, h*.18, 1.3, MUSTARD) + notes(w*.62, h*.12, 1.0, CREAM)
    return svg(w, h, b)


def sandwich(x, y, s=1.0, rot=-6):
    return (f'<g transform="translate({x} {y}) rotate({rot}) scale({s})">'
            f'<path d="M-70 14 Q-72 -22 -24 -26 H30 Q74 -24 74 14Z" fill="#d89b4a" stroke="{INK}" stroke-width="{SW}" stroke-linejoin="round"/>'
            f'<path d="M-66 14 H70 Q74 28 56 30 H-52 Q-70 28 -66 14Z" fill="#3a8a4a" stroke="{INK}" stroke-width="{SW}" stroke-linejoin="round"/>'
            f'<path d="M-62 30 H66 L60 44 H-56Z" fill="{RED}" stroke="{INK}" stroke-width="{SW}"/>'
            f'<path d="M-72 44 Q-72 62 -50 64 H50 Q72 62 72 44 Z" fill="#d89b4a" stroke="{INK}" stroke-width="{SW}" stroke-linejoin="round"/>'
            f'<path d="M-80 20 L80 -2 L80 14 L-80 36Z" fill="#f7f1df" stroke="{INK}" stroke-width="{SW}" opacity=".92"/>'
            f'<path d="M-60 24 L60 10" stroke="{INK}" stroke-width="1.4" opacity=".4"/></g>')


def awning(x, y, w, h=40):
    n = int(w // 26)
    sw = w / n
    s = ""
    for i in range(n):
        s += (f'<path d="M{x+i*sw} {y} H{x+(i+1)*sw} V{y+h-10} Q{x+(i+.5)*sw} {y+h+6} {x+i*sw} {y+h-10}Z" fill="{RED if i%2==0 else CREAM}" stroke="{INK}" stroke-width="{SW}" stroke-linejoin="round"/>')
    return s


def shop_scene(w=470, h=300):
    """Awning, counter and a paper-wrapped sandwich for the Business & Neighborhood Life lead (placeholder art)."""
    b = (f'<rect x="3" y="3" width="{w-6}" height="{h-6}" rx="6" fill="#e6d3a0" stroke="{INK}" stroke-width="5"/>'
         f'<rect x="18" y="62" width="{w-36}" height="{h-120}" fill="#cdb98a" stroke="{INK}" stroke-width="{SW}"/>'
         f'<path d="M18 120 H{w-18} M18 170 H{w-18}" stroke="{INK}" stroke-width="1.4" opacity=".35"/>')
    b += awning(14, 18, w - 28, 44)
    b += f'<rect x="14" y="{h-78}" width="{w-28}" height="60" fill="#6b4a22" stroke="{INK}" stroke-width="{SW}"/><rect x="14" y="{h-78}" width="{w-28}" height="10" fill="#8a6230" stroke="{INK}" stroke-width="{SW}"/>'
    b += sandwich(w*.36, h*.5, 1.25, -5)
    b += f'<g transform="translate({w*.72} {h*.26})">' + _lamp_bell() + '</g>'
    b += f'<g transform="translate({w*.12} {h*.3})"><rect x="0" y="0" width="64" height="74" fill="{CREAM}" stroke="{INK}" stroke-width="{SW}"/><path d="M8 18 H56 M8 30 H48 M8 42 H56 M8 54 H40" stroke="{INK}" stroke-width="1.6" opacity=".5"/><g transform="translate(32 4)">{pin(RED,4.5)}</g></g>'
    return svg(w, h, b)


def _lamp_bell():
    return (f'<path d="M0 0 V34" stroke="{INK}" stroke-width="2.4"/><path d="M-22 40 C-22 28 22 28 22 40 L28 62 H-28Z" fill="{MUSTARD}" stroke="{INK}" stroke-width="{SW}" stroke-linejoin="round"/>'
            f'<circle cx="0" cy="68" r="5" fill="#6b4a22" stroke="{INK}" stroke-width="{SW}"/>')


def classifieds_board(w=470, h=300):
    """Community noticeboard with category cards (labels are the inventory's own classified categories)."""
    b = _cork(w, h, "ck2")
    labels = [("HELP WANTED", RED), ("LOST / FOUND", GREEN), ("FREE", INK), ("WANTED", RED), ("SERVICES", GREEN), ("COMMUNITY", INK)]
    cw, ch = 132, 118
    for i, (t, c) in enumerate(labels):
        x = 20 + (i % 3) * (cw + 8); y = 22 + (i // 3) * (ch + 22)
        rot = (-2.4, 1.8, -1.2, 2.1, -1.6, 1.3)[i]
        b += (f'<g transform="rotate({rot} {x+cw/2} {y+ch/2})"><rect x="{x+3}" y="{y+4}" width="{cw}" height="{ch}" fill="#000" opacity=".28"/>'
              f'<rect x="{x}" y="{y}" width="{cw}" height="{ch}" fill="{CREAM}" stroke="{INK}" stroke-width="{SW}"/>'
              f'<rect x="{x}" y="{y}" width="{cw}" height="24" fill="{c}" stroke="{INK}" stroke-width="{SW}"/>'
              f'<text x="{x+cw/2}" y="{y+17}" text-anchor="middle" font-family="\'Bebas Neue\',sans-serif" font-size="15" letter-spacing="1.2" fill="#fff8df">{t}</text>'
              + "".join(f'<path d="M{x+10} {y+42+k*14} H{x+cw-10-(k%3)*16}" stroke="{INK}" stroke-width="2" stroke-linecap="round" opacity=".5"/>' for k in range(5))
              + f'<g transform="translate({x+cw/2} {y+3})">{pin(c if c!=INK else RED, 5)}</g></g>')
    return svg(w, h, b)


def small_cap(cx, cy, r):
    return (f'<circle cx="{cx}" cy="{cy}" r="{r}" fill="#1b1c1f" stroke="{INK}" stroke-width="{SW}"/>'
            f'<circle cx="{cx}" cy="{cy}" r="{r*.82}" fill="#7a6a4a" stroke="{INK}" stroke-width="1.6"/>')
