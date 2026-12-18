"""Issue 002 draft continuity and puzzle-source gate; not a publication gate."""
from __future__ import annotations
import argparse
import hashlib
import html
from html.parser import HTMLParser
import json
from pathlib import Path
import re
import subprocess
import sys
import tempfile
from collections import deque

ISSUE = Path(__file__).resolve().parents[1]
ROOT = ISSUE.parents[1]
BASE = "issues/issue_001/assets/puzzle-dojo"
DEPARTMENTS = ["Front Page","City Beat","Crime & Neighborhood Watch","Editorial & Opinion",
               "Arts, Music & Entertainment","Business & Neighborhood Life","Community & Classifieds",
               "Puzzle Dojo","Puzzle Dojo — Side Quests","Back Page"]
COMMIT="8cd0d7d2ce598b0e627cd324f3fed12dbe659bdc"


def read(path):
    return json.loads(path.read_text(encoding="utf-8"))

def need(condition, message):
    if not condition:
        raise ValueError(message)

class Visible(HTMLParser):
    def __init__(self):
        super().__init__(convert_charrefs=True)
        self.skip=0
        self.parts=[]
    def handle_starttag(self, tag, attrs):
        if tag in {"script","style"}: self.skip+=1
    def handle_endtag(self,tag):
        if tag in {"script","style"} and self.skip:self.skip-=1
    def handle_data(self,data):
        if not self.skip:self.parts.append(data)

def normalized(data):
    return " ".join(html.unescape(data).replace("’","'").replace("‘","'").replace("“",'"').replace("”",'"').split())

def visible(raw,path):
    text=raw.decode("utf-8")
    if path.endswith((".html",".svg")):
        parser=Visible();parser.feed(text);text=" ".join(parser.parts)
    else:
        # Markdown bold and inline code markers are not part of evidence words.
        text=text.replace("**","").replace("`","")
    return normalized(text)

def blob_sha(raw):
    return hashlib.sha1(b"blob "+str(len(raw)).encode()+b"\0"+raw).hexdigest()

def pinned_sources(root, mirror=None):
    manifest=read(ISSUE/"editorial/source_manifest.json")
    need(manifest["commit"]==COMMIT,"wrong prior baseline")
    result={}
    for row in manifest["sources"]:
        path=row["path"]
        need(path not in result and not Path(path).is_absolute() and ".." not in Path(path).parts,"invalid source path")
        if mirror:
            raw=(mirror/path).read_bytes()
        else:
            raw=subprocess.check_output(["git","-C",str(root),"show",f"{COMMIT}:{path}"])
        need(blob_sha(raw)==row["sha"],f"prior source mismatch: {path}")
        result[path]=raw
    return result

def validate_continuity(ledger,issue,sources):
    need(ledger["baseline_commit"]==COMMIT and ledger["previous_issue"]=="001" and ledger["next_issue"]=="002","baseline / sequence mismatch")
    need(issue["issue"]=="002" and issue["status"]=="editorial-draft" and issue["edition"]=="regular","draft/issue status mismatch")
    need(issue["date_policy"]=="sliding-time","printed time policy changed")
    need(issue["motto"]=="We're all looking for a place to land.","motto changed")
    need(issue["credit"]=="Published by Nobody / Contributors Everybody / Approved by Myrtle","anonymous credit changed")
    facts={f["id"]:f for f in ledger["facts"]}
    need(len(facts)==len(ledger["facts"]),"duplicate continuity fact")
    for f in facts.values():
        need(f["status"] in {"locked","prior-candidate","rumor"} and f["guard"].strip(),"invalid continuity status")
        need(f["source"] in sources,f"{f['id']} missing pinned source")
        txt=visible(sources[f["source"]],f["source"])
        for anchor in [f["anchor"],*f.get("additional_anchors",[])]:
            need(normalized(anchor) in txt,f"{f['id']} source anchor missing: {anchor}")
    need(facts["C-007"]["status"]=="rumor","unconfirmed organization escalated")
    threads={t["id"]:t for t in ledger["threads"]}
    need(len(threads)==len(ledger["threads"]) and all(t["facts"] and set(t["facts"])<=facts.keys() for t in threads.values()),"thread links missing")
    need(threads["T-01"]["state"]=="open" and threads["T-02"]["state"]=="open","mystery prematurely resolved")
    need(threads["T-08"]["state"]=="owed" and 9 in threads["T-08"]["pages"],"previous solution obligation missing")
    need(threads["T-09"]["state"]=="awaiting real feedback","false reader-feedback status")
    pages=issue["pages"]
    need([p["page"] for p in pages]==list(range(1,11)),"not the ten-page sequence")
    need([p["department"] for p in pages]==DEPARTMENTS,"department order changed")
    for p in pages:
        for k in ("headline","dek","body","secondary","discovery","art_brief"):
            need(bool(p[k]),f"page {p['page']} missing {k}")
        need(p["continuity_refs"] and set(p["continuity_refs"])<=facts.keys(),f"page {p['page']} unknown fact")
        need(p["thread_refs"] and set(p["thread_refs"])<=threads.keys(),f"page {p['page']} unknown thread")
        for t in p["thread_refs"]:
            # Page 8 carries the answer separation for T-08, page 9 carries the published key.
            need(p["page"] in threads[t]["pages"] or (t=="T-08" and p["page"]==8),f"page/thread disagreement: {t}")
        for claim in p["new_claims"]:
            need(claim["status"]=="proposed","draft event treated as approved")
        copy=" ".join([p["headline"],p["dek"],*p["body"],p["secondary"],p["discovery"]])
        need(not re.search(r"\b(?:19\d\d|20\d\d)\b|\b(?:January|February|March|April|May|June|July|August|September|October|November|December)\s+\d{1,2}\b",copy),"reader-facing date/year")
    for t in threads.values():
        need(all(t["id"] in pages[n-1]["thread_refs"] for n in t["pages"]),f"unaddressed thread {t['id']}")
    caps=ledger["cap_ledger"]
    need([(x["number"],x["issue"],x["page"]) for x in caps]==[(1,"001",9),(2,"001",10),(3,"002",10)],"cap sequence/reuse")
    need(caps[-1]["status"]=="proposed" and issue["cap_number"]==3,"cap prematurely accepted or misnumbered")
    need("No. 003" in pages[9]["dek"],"cap text disagrees")
    return len(facts),len(threads),len(pages)

def validate_crossword(x,prior,issue):
    w,h=x["width"],x["height"];g=x["grid"]
    need(0<w<=13 and 0<h<=13 and len(g)==h and all(len(r)==w and re.fullmatch(r"[A-Z#]+",r) for r in g),"crossword dimensions")
    cells={(r,c):ch for r,row in enumerate(g) for c,ch in enumerate(row) if ch!="#"}
    runs={}
    for r,c in cells:
        for direction,dr,dc in [("A",0,1),("D",1,0)]:
            if (r-dr,c-dc) in cells or (r+dr,c+dc) not in cells:continue
            rr,cc=r,c;word=""
            while (rr,cc) in cells:
                word+=cells[rr,cc];rr+=dr;cc+=dc
            runs[direction,r+1,c+1]=word
    entries={(e["dir"],e["row"],e["col"]):e["answer"] for e in x["entries"]}
    need(len(entries)==len(x["entries"]) and runs==entries,"crossword entry/run mismatch")
    starts=sorted({(r,c) for _,r,c in runs})
    n={start:i+1 for i,start in enumerate(starts)}
    need(all(e["number"]==n[e["row"],e["col"]] and len(e["answer"])>=3 for e in x["entries"]),"crossword number or length mismatch")
    seen=set();q=deque([next(iter(cells))])
    while q:
        r,c=q.popleft()
        if (r,c) in seen or (r,c) not in cells:continue
        seen.add((r,c));q.extend([(r-1,c),(r+1,c),(r,c-1),(r,c+1)])
    need(seen==cells.keys(),"disconnected crossword")
    need(len(entries)>=26 and len(set(entries.values()))==len(entries),"crossword answer count/repetition")
    old_answers={e["answer"].upper() for data in prior for e in data["entries"]}
    old_clues={e["clue"].strip().casefold() for data in prior for e in data["entries"]}
    need(not old_answers.intersection(entries.values()) and not old_clues.intersection(e["clue"].strip().casefold() for e in x["entries"]),"prior crossword content repeated")
    lore=[e for e in x["entries"] if e["kind"]=="lore"]
    need(len(lore)>=7,"lore count")
    for e in lore:
        m=re.fullmatch(r"Issue 002 draft Page (\d+)",e["provenance"])
        need(m is not None,"missing lore provenance")
        p=issue["pages"][int(m.group(1))-1]
        hay=re.sub(r"[^A-Z]",""," ".join([p["headline"],p["dek"],*p["body"],p["secondary"],p["discovery"]]).upper())
        need(e["answer"] in hay,f"crossword lore answer not on cited page: {e['answer']}")
    return len(entries),len(lore)

def solve_sudoku(givens):
    """Independent constraint search, no generator calls."""
    board=[list(r.replace(".","0")) for r in givens];digits=set("123456789")
    need(len(board)==9 and all(len(r)==9 and set(r)<=digits|{"0"} for r in board),"sudoku dimensions/characters")
    def units():
        return board+[[board[r][c] for r in range(9)] for c in range(9)]+[[board[r][c] for r in range(a,a+3) for c in range(b,b+3)] for a in (0,3,6) for b in (0,3,6)]
    need(all(len([v for v in u if v!="0"])==len(set(u)-{"0"}) for u in units()),"conflicting givens")
    sols=[]
    def visit():
        if len(sols)>=2:return
        best=None
        for r in range(9):
            for c in range(9):
                if board[r][c]!="0":continue
                used=set(board[r])|{board[i][c] for i in range(9)}|{board[i][j] for i in range(r//3*3,r//3*3+3) for j in range(c//3*3,c//3*3+3)}
                opts=digits-used
                if not opts:return
                if best is None or len(opts)<len(best[2]):best=(r,c,opts)
        if best is None:
            sols.append(["".join(row) for row in board]);return
        r,c,opts=best
        for v in sorted(opts):
            board[r][c]=v;visit();board[r][c]="0"
    visit();return sols

def validate_sudoku(s,prior):
    need(all(s["givens"]!=p["givens"] for p in prior),"repeated Sudoku")
    sols=solve_sudoku(s["givens"])
    need(sols==[s["solution"]],"Sudoku not uniquely solved by stored key")
    need(s["human_solvable_without_guessing"] and s["difficulty"] in {"Easy","Medium","Hard","Expert"},"missing difficulty evidence")
    return s["difficulty"]

def validate_search(s,prior):
    rows,cols=s["rows"],s["cols"];g=s["grid"]
    need((rows,cols)==(12,15) and len(g)==rows and all(len(r)==cols and re.fullmatch("[A-Z]+",r) for r in g),"word-search dimensions")
    need(all(g!=p["grid"] for p in prior),"repeated word-search grid")
    need(len(s["words"])==16==len(set(s["words"])) and set(s["placements"])==set(s["words"]),"word-search word list")
    dirs={"E":(0,1),"W":(0,-1),"S":(1,0),"N":(-1,0),"SE":(1,1),"SW":(1,-1),"NE":(-1,1),"NW":(-1,-1)}
    cover=set()
    for word in s["words"]:
        hits=[]
        for r in range(rows):
            for c in range(cols):
                for d,(dr,dc) in dirs.items():
                    cells=[(r+dr*i,c+dc*i) for i in range(len(word))]
                    if all(0<=a<rows and 0<=b<cols for a,b in cells) and "".join(g[a][b] for a,b in cells)==word:
                        hits.append((r+1,c+1,d,cells))
        need(len(hits)==1,f"word-search occurrence count: {word}")
        r,c,d,cells=hits[0]
        need(s["placements"][word]=={"row":r,"col":c,"dir":d},f"placement wrong: {word}")
        cover.update(cells)
    unused=[]
    for r in range(rows):
        a=[c for c in range(cols) if (r,c) not in cover]
        need(bool(a),"no unused cell")
        unused.append([r+1,a[0]+1])
    need(unused==s["message_cells"] and "".join(g[r-1][c-1] for r,c in unused)==s["message"],"message/key mismatch")
    need(not s["premarked_letters"] and "".join(r[0] for r in g)!=s["message"] and s["message"]!=prior[0]["message"],"message spoil/reuse")
    return len(s["words"])

def validate_cipher(c,prior):
    need(c["shift"]==3 and all(c["plaintext_lines"]!=p.get("plaintext_lines",p.get("plaintext")) for p in prior),"cipher shift or reuse")
    decode=lambda s:"".join(chr((ord(v)-65-c["shift"])%26+65) if "A"<=v<="Z" else v for v in s)
    need([decode(s) for s in c["ciphertext_lines"]]==c["plaintext_lines"],"cipher key mismatch")
    need(decode(c["wheel"]["example"]["coded"])==c["wheel"]["example"]["plain"],"cipher example mismatch")
    return True

def get_prior(sources,name):
    return [json.loads(sources[f"{BASE}/{v}/data/{name}.json"].decode()) for v in ("original-v1","functional-v1")]

def validate_all(root,mirror=None,replay=False):
    sources=pinned_sources(root,mirror)
    issue=read(ISSUE/"editorial/issue.json");ledger=read(ISSUE/"editorial/continuity.json")
    facts,threads,pages=validate_continuity(ledger,issue,sources)
    data={n:read(ISSUE/f"assets/puzzle-dojo/{n}.json") for n in ("crossword","sudoku","neighborhood_search","pizza_cipher")}
    x,l=validate_crossword(data["crossword"],get_prior(sources,"crossword"),issue)
    rating=validate_sudoku(data["sudoku"],get_prior(sources,"sudoku"))
    words=validate_search(data["neighborhood_search"],[json.loads(sources[f"{BASE}/original-v1/data/neighborhood_search.json"]),json.loads(sources[f"{BASE}/neighborhood-search.json"])])
    validate_cipher(data["pizza_cipher"],get_prior(sources,"pizza_cipher"))
    if replay:
        from generate_puzzles import generate
        # Replay exact verified blobs, not potentially dirty working-tree tools.
        with tempfile.TemporaryDirectory(prefix="up-i002-") as tmp:
            pinned=Path(tmp)
            for path,raw in sources.items():
                dest=pinned/path
                dest.parent.mkdir(parents=True,exist_ok=True)
                dest.write_bytes(raw)
            regenerated=generate(pinned,read(ISSUE/"assets/puzzle-dojo/puzzle_config.json"))
        need(regenerated==data,"seed replay mismatch")
    return {"source_blobs":len(sources),"facts":facts,"threads":threads,"pages":pages,"crossword_entries":x,"lore_clues":l,"sudoku":rating,"search_words":words,"cipher":"PASS","seed_replay":"PASS" if replay else "not run","status":"draft-source PASS; browser, full gates and playtest pending"}


def main():
    ap=argparse.ArgumentParser(description=__doc__)
    ap.add_argument("--repo",type=Path,default=ROOT)
    ap.add_argument("--source-mirror",type=Path,help="Verified source mirror for an isolated local smoke test")
    ap.add_argument("--replay",action="store_true")
    args=ap.parse_args()
    print(json.dumps(validate_all(args.repo.resolve(),args.source_mirror.resolve() if args.source_mirror else None,args.replay),indent=2))

if __name__=="__main__":
    main()
