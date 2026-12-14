#!/usr/bin/env python3
"""Issue 001 Pages 4, 5, 6, 7 and 10 in the Pages 2-3 look.

Every word on a page comes from the approved editorial inventories under content/ (or an approved ad), with
inventory ids recorded per page in the sidecar JSON. Where the inventory holds a placeholder (day/date/time,
location, response window) the page shows a clearly marked GAP tag rather than invented detail.
Approved ad art is placed unchanged (proportional fit inside a mat; never cropped, recoloured or redrawn).
"""
from __future__ import annotations

import json
import re
from html import escape
from pathlib import Path

import press_pages as P
import press_props as pp
import press_props2 as p2
import up018 as U

ROOT = P.ROOT
LIB = ROOT / "design-system/ad-library"
CONTENT = ROOT / "content"
PROD = P.PROD
INK, RED, GREEN, MUSTARD, BOX = P.INK, P.RED, P.GREEN, P.MUSTARD, P.BOX
BROWN = "#6b4a22"
RELPATH = "../../../../"  # from issues/issue_001/production/pages-5-10/ to repo root

EXTRA_CSS = """
.box{display:flex;flex-direction:column}
.box .bd{flex:1;min-height:0;overflow:hidden}
.box .it{margin:0 0 .55em}.box .it b{font-size:1.04em}
.box .bd .sub2{font-family:'PT Sans Narrow',sans-serif;font-weight:bold;letter-spacing:.4pt;text-transform:uppercase;font-size:.92em}
.box .gap{display:inline-block;background:%(mustard)s;color:%(ink)s;border:1pt solid %(ink)s;font-family:'Bebas Neue',sans-serif;letter-spacing:.8pt;font-size:.82em;padding:0 4pt;margin-top:2pt}
.black h3{background:%(ink)s}.brown h3{background:#6b4a22}
.adframe{background:%(box)s;border:2pt solid %(ink)s;box-shadow:2.4pt 2.4pt 0 rgba(23,24,18,.8);display:flex;flex-direction:column;overflow:hidden}
.adframe .tab span{white-space:nowrap;overflow:hidden;text-overflow:ellipsis}.adframe .tab{font-family:'Bebas Neue',sans-serif;letter-spacing:1pt;font-size:10pt;gap:6pt;color:#fff8df;background:%(ink)s;padding:2pt 7pt;display:flex;justify-content:space-between}
.adframe .mat{flex:1;min-height:0;padding:4pt;background:#f2e6c0}
.adframe img{display:block;width:100%%;height:100%%;object-fit:contain}
.kicker{font-family:'Bebas Neue',sans-serif;letter-spacing:1.6pt;font-size:12pt;color:%(red)s}
.pull{font-family:'PT Serif',serif;font-weight:bold;font-style:italic;line-height:1.25}
.cols3 .it{break-inside:avoid;margin:0 0 .8em}
.auto{}
"""

JS = """
function over(e){return e.scrollHeight>e.clientHeight+1||e.scrollWidth>e.clientWidth+1}
function fit(e,mx,mn){let lo=mn,hi=mx;e.style.fontSize=hi+'pt';if(!over(e))return;for(let i=0;i<16;i++){const m=(lo+hi)/2;e.style.fontSize=m+'pt';if(over(e))hi=m;else lo=m}e.style.fontSize=lo+'pt'}
function fitw(e,mx,mn){let lo=mn,hi=mx;e.style.fontSize=hi+'pt';for(let i=0;i<16;i++){const m=(lo+hi)/2;e.style.fontSize=m+'pt';if(e.scrollWidth>e.clientWidth+1)hi=m;else lo=m}e.style.fontSize=lo+'pt'}
function run(){document.querySelectorAll('.auto').forEach(e=>fit(e,+(e.dataset.max||12.4),+(e.dataset.min||8)));
document.querySelectorAll('.autow').forEach(e=>fitw(e,+(e.dataset.max||60),+(e.dataset.min||24)));
window.__cov=(()=>{const p=document.getElementById('page').getBoundingClientRect();const g=8,W=Math.ceil(p.width/g),H=Math.ceil(p.height/g);const c=new Uint8Array(W*H);let mods=0;document.querySelectorAll('#page > .abs').forEach(e=>{const r=e.getBoundingClientRect();if(r.width<40||r.height<24)return;mods++;for(let y=Math.floor((r.top-p.top)/g);y<Math.ceil((r.bottom-p.top)/g);y++)for(let x=Math.floor((r.left-p.left)/g);x<Math.ceil((r.right-p.left)/g);x++)if(x>=0&&y>=0&&x<W&&y<H)c[y*W+x]=1});const m=Math.round(14*1.3333/g);let tot=0,f=0;for(let y=m;y<H-m;y++)for(let x=m;x<W-m;x++){tot++;f+=c[y*W+x]}const sizes=new Set([...document.querySelectorAll('#page *')].filter(e=>e.children.length==0&&e.textContent.trim()).map(e=>Math.round(parseFloat(getComputedStyle(e).fontSize)/2)*2));return {modules:mods,occupancy:+(f/tot).toFixed(3),type_scales:sizes.size}})();window.__report=[...document.querySelectorAll('.auto')].map(e=>({t:(e.closest('[data-name]')||e).dataset.name||'',size:parseFloat(e.style.fontSize),fill:+(e.scrollHeight/e.clientHeight).toFixed(2),over:over(e)}));document.body.dataset.ready='1'}
document.fonts.ready.then(()=>setTimeout(run,50));
"""


# ------------------------------------------------------------------ content
def inv(name):
    d = json.loads((CONTENT / name / "inventory.json").read_text(encoding="utf-8"))
    return {x["id"]: x for x in d}


EDT, LTR, POL, CLS, BSP, CAL = (inv(n) for n in ("editorials", "letters", "polls", "classifieds", "business_spotlights", "community_calendar"))
# UP-016/UP-019: versioned copy revisions (originals stay in inventory.json as evidence); later files override earlier ones.
for _inv_name, _store in (("business_spotlights", BSP), ("letters", LTR)):
    for _rp in sorted((CONTENT / _inv_name / "revisions").glob("*.json")) if (CONTENT / _inv_name / "revisions").exists() else []:
        _r = json.loads(_rp.read_text(encoding="utf-8"))
        _store[_r["id"]] = dict(_store[_r["id"]], **{k: _r[k] for k in ("body", "headline", "byline", "related_business", "dek") if k in _r}, revision=_r["revision"])
# HQ 2026-12-14 Decision 21: classified overrides (inventory.json unchanged)
for _cid, _ov in U.CLS_OVERRIDES.items():
    CLS[_cid] = dict(CLS[_cid], **_ov)
AD_LIB = {a["id"]: a for a in json.loads((LIB / "ad_library.json").read_text(encoding="utf-8"))["ads"]}


def ad_path(aid: str) -> str:
    v2 = LIB / "approved_v2" / f"{aid}-v2.png"
    return RELPATH + (f"design-system/ad-library/approved_v2/{aid}-v2.png" if v2.exists() else "design-system/ad-library/" + AD_LIB[aid]["file"])


def sentences(t):
    return [s.strip() for s in re.split(r"(?<=[.!?])\s+", t) if s.strip()]


def e(s):
    return escape(s, quote=False)


# ------------------------------------------------------------------ blocks (each returns fn(x,y,w,h)->html)
def at(x, y, w, h, cls, inner, extra=""):
    return f"<div class='abs {cls}' style='left:{x}pt;top:{y}pt;width:{w}pt;height:{h}pt;{extra}'>{inner}</div>"


def bx(colour, title, body, icon="", name="", mx=12.4, mn=8):
    def f(x, y, w, h):
        return at(x, y, w, h, f"box {colour}", f"<h3><span>{e(title)}</span>{icon}</h3><div class='bd auto' data-max='{mx}' data-min='{mn}'>{body}</div>", "") \
            .replace("<div class='abs", f"<div data-name='{e(name or title)}' class='abs", 1)
    return f


def adb(aid, label=None, tabcls=""):
    ad = AD_LIB[aid]
    label = label or ad["business"].upper()
    def f(x, y, w, h):
        return at(x, y, w, h, "adframe", f"<div class='tab'><span>{e(label)}</span><span>AD</span></div>"
                  f"<div class='mat'><img src='{ad_path(aid)}' alt='{e(ad['business'])} approved advertisement'></div>")
    return f


def art(svg_html, border=True):
    def f(x, y, w, h):
        return at(x, y, w, h, "", svg_html)
    return f


def text(inner, cls="pull", mx=15, mn=9, extra=""):
    def f(x, y, w, h):
        return at(x, y, w, h, f"{cls} auto", inner, extra).replace("class='abs", f"data-max='{mx}' data-min='{mn}' class='abs", 1)
    return f


def stack(x, y, w, blocks, gap=8):
    out = ""
    for h, b in blocks:
        out += b(x, y, w, h)
        y += h + gap
    return out


def row(x, y, ws, h, blocks, gap=8):
    out = ""
    for w, b in zip(ws, blocks):
        out += b(x, y, w, h)
        x += w + gap
    return out


def item(title, body, extra=""):
    return f"<p class='it'>{('<b>' + e(title) + '.</b> ') if title else ''}{e(body)}{extra}</p>"


def cal_line(cid):
    r = U.CAL[cid]
    return f"{e(r['when'])}. {e(r['where'])}."


def cal_box(ids):
    return f"<p class='it'><i>{e(U.INVITE)}</i></p>" + "".join(cal_item(i) for i in ids)


def cal_item(cid):
    c = CAL[cid]
    return f"<p class='it'><b>{e(c['title']).upper()}.</b> {cal_line(cid)}</p>"


def letter(lid):
    l = LTR[lid]
    return f"<p class='it'><b>{e(l['headline']).upper()}</b><br>{e(l['body'])} <i>&mdash; {e(l['byline'])}</i></p>"


def poll_html(pid):
    p = POL[pid]
    opts = "".join(f"<p class='it' style='margin:0 0 .35em'>&#9744; {e(o)}</p>" for o in p["options"])
    return (f"<p class='it'><b>{e(p['prompt'])}</b></p>{opts}<p class='it' style='margin-top:.5em'>{e(U.POLL['instruction'])} "
            f"{e(U.POLL['drop_box'])} <i>{e(U.POLL['disclaimer'])}</i></p>")


def classified(cid, plain=False):
    c = CLS[cid]
    tag = "" if plain else f"<b>{c['category'].upper().replace('-', ' ')}.</b> "
    return f"<p class='it'>{tag}{e(c['copy'])} <i>{e(c['contact'])}</i></p>"


# ------------------------------------------------------------------ page chrome
def page(slug, folio_name, accent, title_lines, badges, lead, dek, body, note, sub=None, note_icon="", ids=None, strip_mid="PORTLAND ABOVE / PORTLAND BELOW"):
    css = P.CSS % {"paper": P.PAPER, "ink": INK, "red": RED, "green": GREEN, "box": BOX, "mustard": MUSTARD, "grain": P.grain_uri()} \
        + EXTRA_CSS % {"mustard": MUSTARD, "ink": INK, "box": BOX, "red": RED}
    b = P.chrome(f"{folio_name} / PAGE {slug}", strip_mid, "ISSUE 001").replace("class='abs strip'", f"class='abs strip' style='background:{accent}'")
    size = 66 if len(title_lines) == 1 else 50
    lh = ".9" if len(title_lines) == 1 else ".82"
    b += f"<div class='abs title' style='left:18pt;top:40pt;font-size:{size}pt;line-height:{lh}'>{'<br>'.join(e(t) for t in title_lines)}</div>"
    if sub:
        b += f"<div class='abs sub' style='left:20pt;top:104pt'>{e(sub)}</div>"
    b += "<div class='abs rule2' style='top:122pt'></div>"
    bx = "".join(f"<div class='badge' style='font-size:12.5pt;padding:3pt 8pt'>{e(t)}</div>" for t in badges)
    b += f"<div class='abs' style='left:470pt;top:48pt;width:308pt;display:flex;gap:7pt;flex-wrap:wrap;justify-content:flex-end'>{bx}</div>"
    b += lead + dek + body
    b += P.pencil_note(14, 1104, 764, 52, note, note_icon)
    b += P.footer(f"THE UNDERGROUND PRESS / ISSUE 001 / {folio_name} / PAGE {slug}")
    html = (f"<!doctype html><html lang='en'><head><meta charset='utf-8'><title>Issue 001 {e(folio_name)} Page {slug}</title>"
            f"<style>{P.font_css()}{css}</style></head><body><div class='page' id='page'>{b}<div class='grain'></div><div class='vig'></div></div>"
            f"<script>{JS}</script></body></html>")
    return html, ids or []


def lead_head(l1, l2, accent=RED, size=58, top=132):
    return (f"<div class='abs lead' style='left:14pt;top:{top}pt;width:764pt;height:{size*2+6}pt'><span class='l1 autow' data-max='{size}' data-min='26' style='width:764pt;white-space:nowrap'>{e(l1)}</span>"
            f"<span class='l2 autow' data-max='{size}' data-min='26' style='color:{accent};width:764pt;white-space:nowrap'>{e(l2)}</span></div>")


def lead_one(l1, accent=RED, size=70, top=132):
    return (f"<div class='abs lead' style='left:14pt;top:{top}pt;width:764pt;height:{size+8}pt'><span class='l2 autow' data-max='{size}' data-min='26' style='color:{accent};width:764pt;white-space:nowrap'>{e(l1)}</span></div>")


def dek(t, top, h=40, size=11.6):
    return f"<div class='abs dek auto' data-max='{size}' data-min='9' style='left:14pt;top:{top}pt;width:764pt;height:{h}pt'>{t}</div>"


def kicker(t, top=124):
    return ""


# ------------------------------------------------------------------ PAGE 4
def page4_alt():
    """ALTERNATE composition for Page 4 (the official Page 4 prototype is PR #34). Kept as a preserved iteration."""
    t = EDT["EDT-003"]
    s = sentences(t["body"])
    seag = ["EDT-004", "EDT-002", "EDT-009"]
    sg = "".join(f"<p class='it'><b>{e(EDT[i]['headline'].replace('The Seagullotine: ', '')).upper()}.</b> {e(EDT[i]['body'])}</p>" for i in seag)
    letters = ["LTR-001", "LTR-015", "LTR-007", "LTR-014", "LTR-018", "LTR-006"]
    lt = "".join(letter(i) for i in letters)
    board = "".join(f"<p class='it'><b>{e(EDT[i]['headline']).upper()}.</b> {e(EDT[i]['body'])} <i>&mdash; {e(EDT[i]['byline'])}</i></p>" for i in ["EDT-001", "EDT-005"])
    body = ""
    body += f"<div class='abs kicker' style='left:16pt;top:126pt'></div>"
    body += art(p2.editorial_cartoon(470, 300))(14, 268, 470, 300)
    body += text(f"<b>&ldquo;{e(sentences(EDT['EDT-002']['body'])[0])}&rdquo;</b> <i>&mdash; {e(EDT['EDT-002']['byline'])}</i>", "cap", 10.5, 8)(14, 574, 470, 24)
    body += bx("red", "THE SEAGULLOTINE", sg, pp.bell(18), mx=12.4)(494, 268, 284, 330)
    body += text(e(" ".join(s[2:])), "pull", 18, 11)(14, 604, 764, 44)
    cols = f"<div class='cols3' style='column-count:3;column-gap:12pt;column-rule:.8pt solid rgba(23,24,18,.55);height:100%'>{lt}</div>"
    body += bx("black", "LETTERS TO THE EDITOR", cols, "", mx=11.2)(14, 654, 764, 214)
    body += bx("green", "THE EDITORIAL BOARD", board, pp.lantern(20))(14, 876, 400, 220)
    body += bx("red", "READER POLL", poll_html("POL-006"), pp.cloud(26), mx=12)(422, 876, 356, 220)
    ld = lead_one(t["headline"].upper(), RED, 72)
    dk = dek(e(" ".join(s[:2])), 214, 44, 19)
    ids = ["EDT-003", "EDT-004", "EDT-002", "EDT-009", "EDT-001", "EDT-005", "EDT-010", *letters, "POL-006"]
    return page("4", "EDITORIAL & OPINION", RED, ["EDITORIAL", "& OPINION"], ["OPINION", "LETTERS", "THE SEAGULLOTINE"], ld, dk, body,
                " ".join(sentences(EDT["EDT-010"]["body"])[-2:]), ids=ids)


# ------------------------------------------------------------------ PAGE 5
def page5():
    c = CAL["CAL-050"]
    body = ""
    body += art(p2.music_scene(470, 300))(14, 262, 470, 300)
    body += text(f"<b>&ldquo;{e(CLS['CLS-035']['copy'])}&rdquo;</b>", "cap", 10.5, 8)(14, 568, 470, 24)
    body += row(494, 262, [138, 138], 164, [adb("brine-grinder", "BRINE & GRINDER"), adb("maine-comics", "MAINE COMICS")])
    body += adb("foghorn-tapes")(494, 434, 284, 158)
    events = ["CAL-050", "CAL-014", "CAL-017", "CAL-010", "CAL-032", "CAL-038"]
    notices = ["CLS-015", "CLS-020", "CLS-035", "CLS-019", "CLS-033"]
    A = U.ARTS
    article = "".join(f"<p class='it' style='margin:0 0 .55em'>{e(t)}</p>" for t in A["paragraphs"])
    body += bx("brown", "THE SINGALONG", article, pp.lantern(20), mx=12.5)(14, 600, 336, 304)
    body += bx("red", "ARTS & MUSIC NOTICES", "".join(classified(i) for i in notices), pp.crate(22), mx=11.5)(14, 912, 336, 184)
    body += bx("green", "ON THE BILL", cal_box(events), pp.bell(18), mx=12.5)(358, 600, 194, 496)
    body += bx("black", "FROM BELOW-STREET", letter("LTR-005"), "", mx=13)(560, 600, 218, 200)
    body += bx("green", "READER POLL", poll_html("POL-012"), pp.cloud(24), mx=13.5)(560, 808, 218, 288)
    ld = lead_one(A["headline"], GREEN, 66)
    dk = dek(e(A["dek"]), 208, 34, 13)
    ids = ["CAL-050", "CAL-014", "CAL-017", "CAL-010", "CAL-032", "CAL-038", "CLS-015", "CLS-020", "CLS-035", "CLS-019", "LTR-005", "CLS-033", "POL-012"]
    return page("5", "ARTS, MUSIC & ENTERTAINMENT", GREEN, ["ARTS, MUSIC &", "ENTERTAINMENT"], ["ON THE BILL", "LOCAL SOUNDS"], ld, dk, body,
                CLS["CLS-015"]["copy"].split(".")[0] + ".", ids=ids)


# ------------------------------------------------------------------ PAGE 6
def trim(body, keep):
    ss = sentences(body)
    return " ".join(ss[:keep])


def page6():
    q = BSP["BSP-002"]
    qs = sentences(q["body"])
    body = ""
    body += art(p2.shop_scene(470, 300))(14, 262, 470, 300)
    body += text(f"<b>&ldquo;{e(sentences(LTR['LTR-010']['body'])[0])}&rdquo;</b> <i>&mdash; {e(U.CAPTION_CREDITS.get('P06-LTR-010', LTR['LTR-010']['byline']))}</i>", "cap", 10.5, 8)(14, 568, 470, 24)
    body += stack(494, 262, 284, [(161, adb("harbor-heights-hardware")), (161, adb("gull-ladle"))])
    sp = lambda i, n: f"<p class='it'><b>{e(BSP[i]['headline']).upper()}.</b> {e(trim(BSP[i]['body'], n))}</p>"
    body += bx("red", "THE WANDERING GULL TAP", sp("BSP-003", 3), pp.crate(22), mx=12)(14, 600, 250, 200)
    body += bx("green", "THE CRUST BUCKET", sp("BSP-001", 2), pp.lantern(20), mx=12)(272, 600, 250, 200)
    body += bx("black", "BUY LOCAL", f"<p class='it'><b>{e(EDT['EDT-007']['headline']).upper()}.</b> {e(EDT['EDT-007']['body'])} <i>&mdash; {e(EDT['EDT-007']['byline'])}</i></p>", "", mx=12)(530, 600, 248, 200)
    lt = "".join(letter(i) for i in ["LTR-002", "LTR-009", "LTR-019"])
    body += bx("brown", "LETTERS FROM THE COUNTER", lt, "", mx=11.5)(14, 808, 330, 288)
    body += stack(352, 808, 210, [(140, adb("portland-pipe-drain")), (140, adb("coastal-byte"))])
    body += bx("green", "READER POLL", poll_html("POL-013"), pp.cloud(24), mx=11)(570, 808, 208, 288)
    ld = lead_head(q["headline"].upper(), "QUALITY SHOP", BROWN, 46) if False else lead_one(q["headline"].upper(), BROWN, 66)
    dk = dek(e(" ".join(qs[:2])), 214, 44, 12.5)
    ids = ["BSP-002", "BSP-003", "BSP-001", "EDT-007", "LTR-010", "LTR-002", "LTR-009", "LTR-019", "POL-013"]
    return page("6", "BUSINESS & NEIGHBORHOOD LIFE", BROWN, ["BUSINESS &", "NEIGHBORHOOD LIFE"], ["BUSINESS SPOTLIGHT", "LETTERS"], ld, dk, body,
                sentences(LTR["LTR-002"]["body"])[-1], ids=ids)


# ------------------------------------------------------------------ PAGE 7
def page7():
    t = EDT["EDT-002"]
    ts = sentences(t["body"])
    body = ""
    body += art(p2.classifieds_board(470, 300))(14, 262, 470, 300)
    body += text(f"<b>&ldquo;{e(CLS['CLS-018']['copy'])}&rdquo;</b>", "cap", 10.5, 8)(14, 568, 470, 24)
    body += stack(494, 262, 284, [(161, adb("alice-alterations")), (161, adb("quality-cuts"))])
    cl = lambda ids: "".join(classified(i, True) for i in ids)
    A = [("red", "MARKETPLACE", ["CLS-001", "CLS-002", "CLS-004"], 168), ("green", "HELP WANTED", ["CLS-006", "CLS-008"], 150), ("black", "SERVICES", ["CLS-012", "CLS-013"], 150)]
    B = [("green", "LOST & FOUND", ["CLS-021", "CLS-022", "CLS-024"], 170), ("red", "ODDITIES", ["CLS-026", "CLS-028"], 150), ("brown", "WANTED & FREE", ["CLS-042", "CLS-046"], 148)]
    body += stack(14, 600, 250, [(h, bx(c, t_, cl(ids), "", mx=11.5)) for c, t_, ids, h in A])
    body += stack(272, 600, 250, [(h, bx(c, t_, cl(ids), "", mx=11.5)) for c, t_, ids, h in B])
    body += stack(530, 600, 248, [
        (200, bx("red", "COMMUNITY CALENDAR", cal_box(["CAL-001", "CAL-002", "CAL-011", "CAL-020"]), pp.lantern(20), mx=11)),
        (120, lambda x, y, w, h: row(x, y, [120, 120], h, [adb("myrtle-suds", "MYRTLE ST. SUDS"), adb("gull-taxi", "SEAGULL CAB CO.")])),
        (160, bx("green", "THIS WEEK'S POLL", poll_html("POL-017"), pp.cloud(24), mx=10.5))])
    ld = lead_one(t["headline"].upper(), GREEN, 58)
    dk = dek(e(ts[0] + " " + ts[1] + " " + ts[2]) + f" <i>&mdash; {e(t['byline'])}</i>", 200, 52, 17)
    ids = ["EDT-002", "CLS-018", "CLS-001", "CLS-002", "CLS-004", "CLS-006", "CLS-008", "CLS-012", "CLS-013", "CLS-021", "CLS-022", "CLS-024",
           "CLS-026", "CLS-028", "CLS-042", "CLS-046", "CAL-001", "CAL-002", "CAL-011", "CAL-020", "POL-017"]
    return page("7", "COMMUNITY & CLASSIFIEDS", GREEN, ["COMMUNITY &", "CLASSIFIEDS"], ["TAKE ONE", "LEAVE ONE"], ld, dk, body,
                CLS["CLS-021"]["copy"].split(".")[0] + ".", ids=ids)


# ------------------------------------------------------------------ PAGE 10
def page10():
    body = ""
    P10 = U.P10
    ph = (f"<div class='mat' style='display:flex;align-items:center;justify-content:center;text-align:center;border:1.6pt dashed {INK};margin:4pt'>"
          f"<span class='kicker' style='font-size:20pt;padding:10pt;line-height:1.05'>{e(P10['frame_head'])}<br><span style='font-size:11pt;letter-spacing:1.5pt'>{e(P10['placeholder'])}</span></span></div>")
    body += at(14, 262, 300, 330, "adframe", f"<div class='tab'><span>SEWER CAP FILE</span><span>{e(P10['tab'])}</span></div>{ph}")
    file_ = (f"<p class='it'><b>{e(P10['file_head'])}</b></p>" + "".join(f"<p class='it'>{e(t)}</p>" for t in P10["file_text"])
             + f"<p class='it'><i>{e(P10['distinction'])}</i></p>")
    body += bx("red", "COLLECTOR'S FILE", file_, "", mx=13)(322, 262, 200, 330)
    body += adb("cassiopeia-books")(530, 262, 248, 168)
    body += bx("green", "THE BENCH IS TRANSIT", f"<p class='it'>{e(EDT['EDT-008']['body'])} <i>&mdash; {e(EDT['EDT-008']['byline'])}</i></p>", pp.bell(18), mx=12)(530, 438, 248, 154)
    _p = POL["POL-008"]
    _opts = "".join(f"<span>&#9744; {e(o)}</span>" for o in _p["options"])
    _poll = (f"<div style='display:flex;gap:22pt;height:100%'><div style='flex:1'><p class='it'><b>{e(_p['prompt'])}</b></p>"
             f"<p class='it' style='display:flex;flex-wrap:wrap;gap:3pt 16pt'>{_opts}</p></div>"
             f"<div style='flex:1'><p class='it'>{e(U.POLL['instruction'])} {e(U.POLL['drop_box'])} <i>{e(U.POLL['disclaimer'])}</i></p></div></div>")
    body += bx("red", "THE READER POLL", _poll, pp.cloud(24), mx=12)(14, 604, 764, 112)
    feat = "".join(f"<div class='fcol'><p class='it'><b>{e(h)}.</b> {e(t)}</p></div>" for h, t in P10["feature"])
    body += bx("brown", P10["feature_title"], f"<div style='column-count:3;column-gap:16pt;height:100%'>{feat}</div>", pp.crate(22), mx=12)(14, 724, 764, 178)
    lt = letter("LTR-012") + letter("LTR-008") + letter("LTR-006")
    body += bx("black", "LAST WORD FROM THE READERS", f"<div style='column-count:3;column-gap:14pt;height:100%'>{lt}</div>", "", mx=12)(14, 910, 764, 130)
    body += text(e(U.NOTICE), "cap", 9.5, 6.5)(14, 1048, 764, 44)
    ld = lead_one("THIS WEEK'S SEWER CAP", RED, 68)
    dk = dek("CUT &bull; COLLECT &bull; TRADE", 214, 30, 13)
    ids = ["EDT-008", "LTR-012", "LTR-008", "LTR-006", "POL-008"]
    return page("10", "BACK PAGE", "#17130f", ["BACK PAGE"], ["SEWER CAP", "COMMUNITY"], ld, dk, body,
                sentences(LTR["LTR-012"]["body"])[0], sub="SEWER CAP & COMMUNITY FEATURES", ids=ids)


PAGES = {"4alt": page4_alt, "5": page5, "6": page6, "7": page7, "10": page10}
