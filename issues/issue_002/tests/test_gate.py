"""Independent failure fixtures for the Issue 002 scoped draft gate."""
import copy
import json
import os
from pathlib import Path
import sys
import unittest

ISSUE=Path(__file__).resolve().parents[1]
sys.path.insert(0,str(ISSUE/"tools"))
from validate_issue import (pinned_sources, read, validate_continuity,
                            validate_crossword, validate_sudoku, validate_search, validate_cipher,
                            get_prior, BASE, ROOT, blob_sha)
from build_draft import compile_html

class Issue002Gate(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        mirror=os.environ.get("UP_ISSUE002_SOURCE_MIRROR")
        cls.src=pinned_sources(ROOT,Path(mirror) if mirror else None)
        cls.ledger=read(ISSUE/"editorial/continuity.json")
        cls.issue=read(ISSUE/"editorial/issue.json")
        cls.data={n:read(ISSUE/f"assets/puzzle-dojo/{n}.json") for n in
                  ("crossword","sudoku","neighborhood_search","pizza_cipher")}
    def gate(self,ledger=None,issue=None,sources=None):
        return validate_continuity(ledger or self.ledger,issue or self.issue,sources or self.src)
    def test_valid_baseline(self):
        self.assertEqual(self.gate(),(26,9,10))
    def test_missing_evidence(self):
        s=dict(self.src);s.pop(self.ledger["facts"][0]["source"])
        with self.assertRaisesRegex(ValueError,"missing pinned source"):self.gate(sources=s)
    def test_source_anchor_fails(self):
        l=copy.deepcopy(self.ledger);l["facts"][0]["anchor"]="A fictional anchor that is absent"
        with self.assertRaisesRegex(ValueError,"source anchor missing"):self.gate(ledger=l)
    def test_rumor_escalation_fails(self):
        l=copy.deepcopy(self.ledger);next(f for f in l["facts"] if f["id"]=="C-007")["status"]="locked"
        with self.assertRaisesRegex(ValueError,"escalated"):self.gate(ledger=l)
    def test_mystery_resolution_fails(self):
        l=copy.deepcopy(self.ledger);l["threads"][0]["state"]="closed"
        with self.assertRaisesRegex(ValueError,"prematurely resolved"):self.gate(ledger=l)
    def test_cap_reuse_fails(self):
        a=copy.deepcopy(self.issue);a["cap_number"]=2
        with self.assertRaisesRegex(ValueError,"misnumbered"):self.gate(issue=a)
    def test_missing_page_fails(self):
        a=copy.deepcopy(self.issue);a["pages"].pop()
        with self.assertRaisesRegex(ValueError,"ten-page sequence"):self.gate(issue=a)
    def test_printed_date_fails(self):
        a=copy.deepcopy(self.issue);a["pages"][0]["headline"]="December 18, 1991"
        with self.assertRaisesRegex(ValueError,"date/year"):self.gate(issue=a)
    def test_new_claim_locked_fails(self):
        a=copy.deepcopy(self.issue);a["pages"][0]["new_claims"][0]["status"]="locked"
        with self.assertRaisesRegex(ValueError,"treated as approved"):self.gate(issue=a)
    def test_feedback_invention_fails(self):
        l=copy.deepcopy(self.ledger);next(t for t in l["threads"] if t["id"]=="T-09")["state"]="results received"
        with self.assertRaisesRegex(ValueError,"false reader-feedback"):self.gate(ledger=l)
    def test_missing_prior_answers_fails(self):
        l=copy.deepcopy(self.ledger);next(t for t in l["threads"] if t["id"]=="T-08")["state"]="waived"
        with self.assertRaisesRegex(ValueError,"obligation missing"):self.gate(ledger=l)
    def test_unknown_fact_fails(self):
        a=copy.deepcopy(self.issue);a["pages"][0]["continuity_refs"].append("C-999")
        with self.assertRaisesRegex(ValueError,"unknown fact"):self.gate(issue=a)
    def test_crossword_tamper_fails(self):
        a=copy.deepcopy(self.data["crossword"]);a["entries"][0]["answer"]="XXXX"
        with self.assertRaisesRegex(ValueError,"entry/run mismatch"):validate_crossword(a,get_prior(self.src,"crossword"),self.issue)
    def test_sudoku_tamper_fails(self):
        a=copy.deepcopy(self.data["sudoku"]);a["solution"][0]="123456789"
        with self.assertRaisesRegex(ValueError,"stored key"):validate_sudoku(a,get_prior(self.src,"sudoku"))
    def test_wordsearch_tamper_fails(self):
        a=copy.deepcopy(self.data["neighborhood_search"]);a["message"]="ABCDEFGHIJKL"
        prior=[json.loads(self.src[f"{BASE}/original-v1/data/neighborhood_search.json"]),json.loads(self.src[f"{BASE}/neighborhood-search.json"])]
        with self.assertRaisesRegex(ValueError,"message/key mismatch"):validate_search(a,prior)
    def test_cipher_tamper_fails(self):
        a=copy.deepcopy(self.data["pizza_cipher"]);a["ciphertext_lines"][0]="ABC"
        with self.assertRaisesRegex(ValueError,"cipher key mismatch"):validate_cipher(a,get_prior(self.src,"pizza_cipher"))
    def test_render_keys_not_leaked(self):
        result=compile_html(self.src,self.issue,self.data)
        self.assertEqual(result.count('data-page="'),10)
        prior=get_prior(self.src,"pizza_cipher")[0]
        self.assertIn(prior["plaintext_lines"][0],result)
        self.assertIn("FOUNDYOURWAY",result)
        self.assertNotIn(self.data["neighborhood_search"]["message"],result)
        for s in self.data["pizza_cipher"]["plaintext_lines"]:
            self.assertNotIn(s,result)
        page8=result.split('data-page="8"')[1].split('data-page="9"')[0]
        for row in self.data["sudoku"]["solution"]:
            self.assertNotIn("".join(f"<td>{v}</td>" for v in row),page8)
        self.assertNotIn("ISSUE 002 CROSSWORD ANSWERS",result)

if __name__=="__main__":unittest.main()
