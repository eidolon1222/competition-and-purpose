from collections import defaultdict
import csv
from fractions import Fraction as F
import hashlib
from itertools import combinations, product
import json
from pathlib import Path
import subprocess
import sys
import tempfile
import unittest

from competition_purpose.matched_verification import build,gross_support,net_choice,sender_at
from competition_purpose.reputation import Case

ROOT = Path(__file__).resolve().parents[1]
CONFIG = ROOT/"configs/costly_verification.json"
SNAPSHOT = ROOT/"examples/matched-verification"


def spans(text):
    return tuple(tuple(map(F,x.strip("[]").split(","))) for x in text.split("|")) if text else ()


def verts(text):
    return tuple(tuple(map(F,x.split(","))) for x in text.split("|"))


def frozen():
    cases = {}
    with (ROOT/"examples/verification/continuations-01.csv").open(newline="") as file:
        for r in csv.DictReader(file):
            cases[int(r["continuation_id"])] = tuple(F(r[k]) for k in ("prior_p","hit","false_alarm","renewal_return"))
    blocks = defaultdict(list)
    with (ROOT/"examples/verification/blocks-01.csv").open(newline="") as file:
        for r in csv.DictReader(file):
            key = cases[int(r["continuation_id"])]
            blocks[key].append((verts(r["sender_vertices"]),verts(r["receiver_vertices"])))
    return blocks


def cash(key,a,q):
    p,h,f,_=key
    return sum(ps*psa*sgn*(l*q[0]+(1-l)*q[1])
               for ps,d in zip((1-p,p),a) for psa,sgn,l in [(d,1,h),(1-d,-1,f)])


def prevalence(key,a):
    return sum(p*d for p,d in zip((1-key[0],key[0]),a))


def union(ranges):
    # Reconstruct the image via coverage on elementary open intervals and points.
    cuts = sorted({x for pair in ranges for x in pair})
    ret = []
    for edge in cuts:
        if ret and any(a <= (ret[-1][1]+edge)/2 <= b for a,b in ranges):
            ret[-1] = (ret[-1][0],edge)
        else:
            ret.append((edge,edge))
    return tuple(ret)


def oracle(a,b,ab,bb,tolerance):
    ranges=[]
    for (av,aq),(bv,bq) in product(ab,bb):
        ax,ay=[min(prevalence(a,z) for z in av),max(prevalence(a,z) for z in av)]
        bx,by=[min(prevalence(b,z) for z in bv),max(prevalence(b,z) for z in bv)]
        # Evaluate endpoint images with fixed archived receiver coordinates, not
        # the production positive-part function or kink-rectangle decomposition.
        def difference(x,y):
            def lerp(key,vertices,m):
                low,high=sorted(vertices,key=lambda v:prevalence(key,v))[0],sorted(vertices,key=lambda v:prevalence(key,v))[-1]
                width=prevalence(key,high)-prevalence(key,low)
                t=(m-prevalence(key,low))/width if width else 0
                return tuple((1-t)*u+t*v for u,v in zip(low,high))
            return cash(b,lerp(b,bv,y),bq[-1])-cash(a,lerp(a,av,x),aq[-1])
        planes=[(1,0,ay),(-1,0,-ax),(0,1,by),(0,-1,-bx)]
        if tolerance is not None:
            planes.extend(((-1,1,tolerance),(1,-1,tolerance)))
        image=[]
        for (u,v,w),(i,j,k) in combinations(planes,2):
            det=u*j-v*i
            if det:
                x,y=F(w*j-k*v,det),F(k*u-w*i,det)
                if all(i*x+j*y <= k for i,j,k in planes):
                    image.append(difference(x,y))
        if image:
            ranges.append((min(image),max(image)))
    return union(ranges)


class MatchedVerificationTests(unittest.TestCase):
    def test_exact_frozen_block_oracle_all_pairs_and_modes(self):
        _,data=build(json.loads(CONFIG.read_bytes()))
        support=frozen()
        for row in data["physical"]:
            p,r=F(row["prior_p"]),F(row["renewal_return"])
            a,b=((p,F(row[k+"_h"]),F(row[k+"_f"]),r) for k in ("basic","confirming"))
            for mode,tol in (("independent",None),("same_behavior",F(0)),("within_quarter",F(1,4))):
                expected=oracle(a,b,support[a],support[b],tol)
                self.assertEqual(spans(row[mode+"_gross"]),expected,(row,mode))
        self.assertEqual(len(data["physical"]),60)

    def test_every_endpoint_lifts_into_archived_block_and_realizes_difference(self):
        _,data=build(json.loads(CONFIG.read_bytes()))
        physical={r["pair_id"]:r for r in data["physical"]}
        archived=frozen()
        observed=set()
        for w in data["witnesses"]:
            row=physical[w["pair_id"]]
            span=spans(row[w["mode"]+"_gross"])[w["component_id"]-1]
            d=F(w["gross_increment"])
            self.assertEqual(d,span[0 if w["edge"]=="low" else 1])
            actual=[]
            amounts=[]
            for arm in ("basic","confirming"):
                case=tuple(F(row[k]) for k in ("prior_p",arm+"_h",arm+"_f","renewal_return"))
                pp=F(w[arm+"_m"])
                a,q=(tuple(map(F,w[arm+"_"+k].split(","))) for k in ("sender","receiver"))
                vv,qq=archived[case][w[arm+"_block"]-1]
                self.assertIn(q,qq)
                self.assertEqual(pp,prevalence(case,a))
                # Ordered-sender blocks are segments at most; membership on both coordinate bounds suffices.
                self.assertTrue(all(min(z[i] for z in vv)<=a[i]<=max(z[i] for z in vv) for i in (0,1)))
                self.assertEqual(cash(case,a,q),F(w[arm+"_cash"]))
                actual.append(a)
                amounts.append(pp)
            if w["mode"]=="same_behavior":
                self.assertEqual(actual[0],actual[1])
                self.assertEqual(amounts[0],amounts[1])
            elif w["mode"]=="within_quarter":
                self.assertLessEqual(abs(amounts[0]-amounts[1]),F(1,4))
            self.assertEqual(F(w["confirming_cash"])-F(w["basic_cash"]),d)
            observed.add((w["pair_id"],w["mode"],w["component_id"],w["edge"]))
        self.assertEqual(len(observed),len(data["witnesses"]))
        self.assertEqual(len(observed),sum(2*len(spans(r[m+"_gross"])) for r in physical.values()
                         for m in ("independent","same_behavior","within_quarter")))

    def test_worked_disconnected_and_affordability(self):
        a,b=Case("1/2","2/3","1/3",4),Case("1/2","9/10","1/10",4)
        match=gross_support(a,b,"same_behavior")
        slack=gross_support(a,b,"within_quarter")
        self.assertEqual(net_choice(match,"1/4",1).increment_union,((F(-1,4),F(-1,4)),))
        result=net_choice(slack,"1/4",1)
        self.assertEqual(result.increment_union,((F(-1,4),F(-1,4)),(F(13,60),F(13,60))))
        self.assertFalse(result.flags["exact_tie_possible"])
        self.assertFalse(net_choice(slack,"1/4",0).feasible)
        self.assertIsNone(net_choice(slack,"1/4",0).increment_union)

    def test_positive_price_below_grid_and_identical_placebo(self):
        a,b=Case("1/2","2/3","1/3",1),Case("1/2","9/10","1/10",1)
        candidate=gross_support(a,b,"same_behavior")
        self.assertEqual(net_choice(candidate,"1/5",1).increment_union,((F(-1,5),F(-1,5)),(F(1,30),F(1,30))))
        self.assertTrue(net_choice(candidate,"1/5",1).flags["strict_buy_possible"])
        c=Case("1/2","3/4","1/4",4)
        identical=gross_support(c,c,"same_behavior")
        self.assertEqual(net_choice(identical,"1/4",1).increment_union,((F(-1,4),F(-1,4)),))
        self.assertEqual(net_choice(identical,0,0).status,"tie_only")

    def test_ordered_lift_boundary_and_input_rejection(self):
        self.assertEqual(sender_at(F(1,4),F(1,4)),(0,1))
        self.assertEqual(sender_at(F(1,4),F(1,8)),(0,F(1,2)))
        self.assertEqual(sender_at(F(1,4),F(5,8)),(F(1,2),1))
        a=Case("1/2","3/4","1/4",4)
        with self.assertRaises(ValueError):
            gross_support(a,a,"unknown")
        with self.assertRaises(ValueError):
            gross_support(a,Case("1/4","3/4","1/4",4),"same_behavior")

    def test_exact_cli_replay_and_headlines(self):
        with tempfile.TemporaryDirectory() as work:
            out=Path(work)
            subprocess.run([sys.executable,"-m","competition_purpose.matched_verification","--config",
                            str(CONFIG),"--output",str(out)],cwd=ROOT,check=True,capture_output=True)
            actual=json.loads((out/"summary.json").read_bytes())
            expected=json.loads((SNAPSHOT/"summary.json").read_bytes())
            for value in (actual,expected):
                value.pop("provenance")
            self.assertEqual(actual,expected)
            self.assertEqual(set(actual["artifacts"])|{"summary.json"},{p.name for p in out.iterdir()})
            for name,meta in actual["artifacts"].items():
                body=(out/name).read_bytes()
                self.assertEqual(body,(SNAPSHOT/name).read_bytes())
                self.assertEqual(meta,{"bytes":len(body),"sha256":hashlib.sha256(body).hexdigest()})
            self.assertEqual(actual["cells"],720)
            self.assertEqual(actual["counts"]["affordable"],420)
            self.assertEqual([actual["counts"][m+"_positive_fee_strict_buy"]
                              for m in ("independent","same_behavior","within_quarter")],[92,0,22])
