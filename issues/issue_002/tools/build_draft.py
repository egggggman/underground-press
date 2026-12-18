"""Compile the ten-page editorial draft and previous answer key from pinned source.

This is a reusable editorial/layout smoke test, not the production proof builder.
Generated output belongs outside the repo; accepted Issue 001 masters are read-only.
"""
from pathlib import Path
import argparse
import html
import json
import re
import sys
from validate_issue import pinned_sources, validate_all, read, ISSUE, ROOT, BASE

E=html.escape
def paras(xs):return "".join(f"<p>{E(x)}</p>" for x in xs)
def table(rows,css="",numbers=None,blank=False):
    numbers=numbers or {}
    return '<table class="'+css+'">'+''.join('<tr>'+''.join(
        '<td class="blocked"></td>' if val=="#" else
        '<td>'+ (f'<sup>{numbers[r,c]}</sup>' if (r,c) in numbers else '')+
        ('' if blank or val=="." else E(val))+'</td>' for c,val in enumerate(row))+'</tr>'
        for r,row in enumerate(rows))+'</table>'
def box(title,body,color="green"):return f'<section class="mod {color}"><h3>{E(title)}</h3><div class="inside">{body}</div></section>'

def puzzle_page(data):
    x,s,n,c=(data[k] for k in ("crossword","sudoku","neighborhood_search","pizza_cipher"))
    nums={(e["row"]-1,e["col"]-1):e["number"] for e in x["entries"]}
    cluehtml="".join("<div><b>"+label+"</b>"+''.join(f'<p>{e["number"]}. {E(e["clue"])} ({len(e["answer"])})</p>' for e in x["entries"] if e["dir"]==dr)+"</div>" for dr,label in [("A","ACROSS"),("D","DOWN")])
    crossword=box("CROSSWORD",table(x["grid"],"cross",nums,True))
    clues=box("CLUES",'<div class="clues">'+cluehtml+'</div>',"red")
    sudoku=box("SUDOKU",'<p class="instructions">Every row, column and 3 × 3 box holds 1 to 9 once.</p>'+table(s["givens"],"sudoku"))
    search=box("NEIGHBORHOOD SEARCH",table(n["grid"],"search")+f'<p class="instructions">{E(n["rule"])}</p><div class="words">'+''.join(f'<span>{E(w)}</span>' for w in sorted(n["words"]))+'</div><p>MESSAGE: '+('□ '*12)+'</p>')
    cipher=box("PIZZA CIPHER",'<p class="instructions">Move each coded letter three letters backward in the alphabet. Keep the spaces. Example: S → P, K → H.</p><div class="alphabet">ABCDEFGHIJKLMNOPQRSTUVWXYZ<br>XYZABCDEFGHIJKLMNOPQRSTUVW</div><div class="cipher">'+''.join(f'<p>{E(s)}</p>' for s in c["ciphertext_lines"])+'</div><p>DECODED:</p><p class="write-line"> </p><p class="write-line"> </p>',"red")
    return '<div class="puzzle-columns"><div>'+crossword+box("PUZZLE TIP","<p>Pencil first. Ink later.</p>")+search+'</div><div>'+clues+sudoku+cipher+'</div></div>'

def prior_answers(data):
    x,s,n,c=(data[k] for k in ("crossword","sudoku","neighborhood_search","pizza_cipher"))
    a=box("ISSUE 001 CROSSWORD",table(x["grid"],"key-grid")+ '<div class="answer-list">'+''.join(f'<span>{e["number"]}{e["dir"]} {E(e["answer"])}</span>' for e in x["entries"])+'</div>')
    b=box("ISSUE 001 SUDOKU",table(s["solution"],"key-sudoku"))
    d=box("ISSUE 001 NEIGHBORHOOD SEARCH",table(n["grid"],"key-search")+'<p><b>Hidden message:</b> '+E(n["message"])+'</p><div class="answer-list">'+''.join(f'<span>{E(w)}: {n["placements"][w]["row"]},{n["placements"][w]["col"]} {n["placements"][w]["dir"]}</span>' for w in n["words"])+'</div>')
    f=box("ISSUE 001 PIZZA CIPHER",paras(c["plaintext_lines"]),"red")
    return '<div class="puzzle-columns"><div>'+a+d+'</div><div>'+b+f+box("PUZZLE BENCH","<p>These answers are for Issue 001 only. Keep Issue 002 answers covered.</p>")+'</div></div>'

def compile_html(sources,issue,data):
    p1=next(name for name in sources if name.endswith("issue_001_page_1_portland_candidate_v006.html"))
    raw=sources[p1].decode("utf-8")
    master_css=re.search(r"<style[^>]*>([\s\S]+?)</style>",raw,re.I).group(1)
    # Use the actual prior font-face declarations (output only) and the common
    # press palette; do not import Issue 001 copy or art.
    fonts="\n".join(re.findall(r"@font-face\s*\{[^}]*\}",master_css))
    css=fonts+"""
@page{size:11in 17in;margin:0}
*{box-sizing:border-box}
body{margin:0;background:#4b4943;font-family:'PT Serif',Georgia,serif;color:#171812}
.page{position:relative;width:792pt;height:1224pt;margin:0 auto 16pt;background:#e9d9ab;
padding:14pt 22pt 50pt;break-after:page;overflow:hidden}
.page:last-child{break-after:auto}
@media print{body{background:white}.page{margin:0}}
.strip{background:#8c2118;color:#fff8df;display:flex;justify-content:space-between;
padding:5pt 9pt;font-family:'Bebas Neue',sans-serif;letter-spacing:1.2pt;font-size:13.5pt;border:1.6pt solid #0b0b08}
.title{font-family:Bangers,Impact,sans-serif;font-size:45pt;line-height:.95;letter-spacing:.8pt;
margin:10pt 0 5pt;text-shadow:2.4pt 2.4pt #d9a441}
.rule{border-top:2.4pt solid #171812;border-bottom:1pt solid #171812;height:5pt;margin:5pt 0 10pt}
.headline{font-family:Bangers,Impact,sans-serif;font-size:35pt;line-height:1;margin:0 0 5pt;color:#8c2118}
.dek{font-size:13pt;font-style:italic;font-weight:bold;margin:5pt 0 12pt;line-height:1.25}
.editorial{display:grid;grid-template-columns:1.55fr 1fr;gap:10pt;margin-top:12pt}
.story{font-size:15pt;line-height:1.35;padding:10pt 12pt;border-top:2pt solid #171812;border-bottom:1pt solid #171812}
.story p:first-child:first-letter{font-family:Bangers;font-size:30pt;color:#8c2118;float:left;padding-right:4pt;line-height:1}
.mod{border:2pt solid #171812;background:#f2e6c0;margin-bottom:9pt;box-shadow:inset 0 0 0 2pt #e4d3a0;overflow:hidden}
.mod h3{font-family:Bangers,Impact,sans-serif;font-size:17pt;letter-spacing:.7pt;margin:0;padding:4pt 8pt;background:#1f4d36;color:#fff8df}
.mod.red h3{background:#8c2118}.inside{padding:8pt 10pt;font-size:13pt;line-height:1.3}.inside p{margin:0 0 5pt}
.art{margin-top:12pt;border:1.6pt dashed #8c2118;padding:12pt;font-size:13pt;background:#f2e6c0}
.art b{font-family:'Bebas Neue',sans-serif;color:#8c2118;letter-spacing:1pt}
.note{margin-top:12pt;border:2pt solid #171812;background:#d9a441;font-family:Bangers;font-size:19pt;padding:10pt;text-align:center}
.motto{position:absolute;bottom:18pt;left:14pt;right:14pt;background:#8c2118;color:#fff8df;font-family:Bangers;
font-size:19pt;letter-spacing:1.3pt;text-align:center;border:1.6pt solid #171812;padding:4pt}
.folio{position:absolute;bottom:4pt;left:0;right:0;text-align:center;font-family:'Bebas Neue';font-size:9pt;letter-spacing:1.2pt}
.puzzle-columns{display:grid;grid-template-columns:1.22fr 1fr;gap:9pt}
.puzzle-columns .inside{font-size:10pt;padding:6pt}
table{border-collapse:collapse;margin:3pt auto;table-layout:fixed;font-family:'PT Sans Narrow',sans-serif}
td{position:relative;border:1pt solid #171812;text-align:center;padding:0;font-weight:bold}
td.blocked{border:0;background:#e9d9ab}
.cross td{width:26pt;height:26pt;font-size:13pt}.cross sup{position:absolute;top:1pt;left:2pt;font:7pt 'PT Sans Narrow'}
.sudoku td{width:23pt;height:23pt;font:15pt 'PT Serif'}
.sudoku td:nth-child(3n){border-right-width:2pt}.sudoku tr:nth-child(3n) td{border-bottom-width:2pt}
.search td{width:21pt;height:21pt;font-size:12pt}.key-grid td{width:18pt;height:18pt;font-size:10pt}
.key-sudoku td{width:20pt;height:20pt;font-size:11pt}.key-search td{width:18pt;height:18pt;font-size:10pt}
.clues{display:grid;grid-template-columns:1fr 1fr;gap:7pt;font-family:'PT Sans Narrow';font-size:9pt;line-height:1.14}
.clues p{margin:0 0 2pt}.instructions{font-size:10pt}.words,.answer-list{display:grid;grid-template-columns:repeat(4,1fr);font:10pt 'PT Sans Narrow';gap:2pt}
.answer-list{grid-template-columns:repeat(3,1fr)}
.alphabet{font:11pt monospace;text-align:center;border:1pt solid #171812;padding:8pt}
.cipher{font:18pt 'PT Sans Narrow';font-weight:bold;text-align:center;padding:6pt;border:1pt solid #171812;margin:8pt 0}
.write-line{height:16pt;border-bottom:1pt solid #171812}
.draft{font:10pt 'Bebas Neue';letter-spacing:1pt;color:#8c2118;text-align:right;margin-top:4pt}
.credit{font:11pt 'PT Sans Narrow';text-align:center}
"""
    prior={name:json.loads(sources[f"{BASE}/original-v1/data/{name}.json"]) for name in data}
    out=["<!doctype html><html lang='en'><head><meta charset='utf-8'><title>The Underground Press — Issue 002 editorial draft</title><style>",css,"</style></head><body>"]
    for p in issue["pages"]:
        n=p["page"];dept=p["department"]
        out.append(f'<article class="page" data-page="{n}"><div class="strip"><span>{E(dept.upper())} / PAGE {n}</span><span>PORTLAND ABOVE / PORTLAND BELOW</span><span>ISSUE 002</span></div><div class="draft">EDITORIAL DRAFT — NOT A PRINT PROOF</div><div class="title">{E("THE UNDERGROUND PRESS" if n==1 else dept.upper())}</div><div class="rule"></div>')
        if n not in (8,9):
            out.append(f'<h1 class="headline">{E(p["headline"])}</h1><div class="dek">{E(p["dek"])}</div><div class="editorial"><div class="story">{paras(p["body"])}</div><div>'+box("ALSO IN THE NEIGHBORHOOD",paras([p["secondary"]]))+f'<div class="art"><b>ART BRIEF — NOT ARTWORK</b><p>{E(p["art_brief"])}</p></div></div></div><div class="note">{E(p["discovery"])}</div>')
            if n==1:
                out.append(box("INSIDE THIS ISSUE",'<p>'+" · ".join(f'{E(z["department"])} {z["page"]}' for z in issue["pages"][1:])+'</p>')+f'<div class="credit">{E(issue["credit"])}</div>')
        elif n==8:
            out.append(puzzle_page(data))
        else:
            out.append(f'<div class="dek">{E(p["dek"])}</div>'+prior_answers(prior))
        out.append(f'<div class="motto">{E(issue["motto"].upper())}</div><div class="folio">THE UNDERGROUND PRESS / ISSUE 002 / {E(dept.upper())} / PAGE {n}</div></article>')
    out.append("</body></html>")
    return "".join(out)

def main():
    parser=argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--repo",type=Path,default=ROOT)
    parser.add_argument("--source-mirror",type=Path)
    parser.add_argument("--out",type=Path,required=True)
    parser.add_argument("--render-pdf",action="store_true")
    a=parser.parse_args()
    repo=a.repo.resolve();out=a.out.resolve()
    if out.exists() or repo in out.parents or out==repo:
        raise SystemExit("STOP: use a new output folder outside the repository")
    evidence=validate_all(repo,a.source_mirror)
    sources=pinned_sources(repo,a.source_mirror)
    issue=read(ISSUE/"editorial/issue.json")
    data={n:read(ISSUE/f"assets/puzzle-dojo/{n}.json") for n in ("crossword","sudoku","neighborhood_search","pizza_cipher")}
    h=compile_html(sources,issue,data)
    assert re.findall(r'data-page="(\d+)"',h)==[str(i) for i in range(1,11)]
    # The new source keys are not emitted; old keys are deliberately emitted on P9.
    assert data["neighborhood_search"]["message"] not in h
    assert all(line not in h for line in data["pizza_cipher"]["plaintext_lines"])
    out.mkdir(parents=True)
    target=out/"Issue002_editorial_draft.html"
    target.write_bytes(h.encode("utf-8"))
    print("PASS ten ordered HTML draft pages; Issue 001 keys included on Page 9; current keys withheld")
    if a.render_pdf:
        from playwright.sync_api import sync_playwright
        with sync_playwright() as pw:
            browser=pw.chromium.launch()
            page=browser.new_page(viewport={"width":1056,"height":1632})
            page.goto(target.as_uri())
            page.evaluate("document.fonts.ready")
            bad=page.evaluate("""() => [...document.querySelectorAll('.page')].filter(p=>{
            const r=p.getBoundingClientRect(), b=p.querySelector('.motto').getBoundingClientRect();
            return p.scrollHeight>p.clientHeight+1 || [...p.children].filter(e=>!e.matches('.folio,.motto')).some(e=>e.getBoundingClientRect().bottom>b.top+1||e.getBoundingClientRect().right>r.right+1)
            }).map(p=>p.dataset.page)""")
            if bad:raise RuntimeError(f"STOP draft page overflow: {bad}")
            page.pdf(path=str(out/"Issue002_editorial_draft.pdf"),prefer_css_page_size=True,print_background=True)
            browser.close()
        evidence["browser_draft"]="PASS (draft layout only)"
    else:evidence["browser_draft"]="not run"
    (out/"draft_validation.json").write_text(json.dumps(evidence,indent=2)+"\n",encoding="utf-8")
if __name__=="__main__":
    main()
