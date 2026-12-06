from collections import defaultdict
import csv
from fractions import Fraction as F
import hashlib
from itertools import product
import json
from pathlib import Path
import subprocess
import sys
import tempfile
import unittest

from competition_purpose.reputation import Case
from competition_purpose.verification import compare, continuation, independent_differences
from competition_purpose.verification_runner import build, validate

ROOT = Path(__file__).resolve().parents[1]
CONFIG = ROOT / "configs/costly_verification.json"
REFERENCE = ROOT / "examples/verification"


def intervals(encoded):
    return tuple(tuple(map(F, part.strip("[]").split(","))) for part in encoded.split("|")) if encoded else ()


def vertices(encoded):
    return tuple(tuple(map(F, part.split(","))) for part in encoded.split("|"))


def union_oracle(raw):
    """Cover adjacent elementary segments only if their midpoints are covered."""
    endpoints = sorted({x for pair in raw for x in pair})
    runs = []
    for x in endpoints:
        if runs and any(a <= (runs[-1][-1]+x)/2 <= b for a,b in raw):
            runs[-1] = runs[-1][0], x
        else:
            runs.append((x,x))
    return tuple(runs)


def payoff_from_terminals(pi,h,f,a,q):
    states = []
    for type_p,delivery_prob in zip((1-pi,pi),a):
        for delivered,action_p,hit in ((True,delivery_prob,h),(False,1-delivery_prob,f)):
            for s,renew in enumerate(q):
                signal = hit if s == 0 else 1-hit
                states.append(type_p*action_p*signal*renew*(1 if delivered else -1))
    return sum(states)


def prior_receipts():
    with (ROOT / "examples/mixing/cases-01.csv").open(newline="") as file:
        by_id = {int(row["case_id"]):tuple(F(row[x]) for x in ("prior_p","hit","false_alarm","renewal_return"))
                 for row in csv.DictReader(file)}
    raw = defaultdict(list)
    with (ROOT / "examples/mixing/blocks-01.csv").open(newline="") as file:
        for row in csv.DictReader(file):
            if row["institution"] != "discretion":
                continue
            key = by_id[int(row["case_id"])]
            sender, receiver = vertices(row["sender_vertices"]), vertices(row["receiver_vertices"])
            pi,h,f,_ = key
            p = [payoff_from_terminals(pi,h,f,a,q) for a,q in product(sender,receiver)]
            raw[key].append((sender,receiver,min(p),max(p)))
    return raw


class VerificationTests(unittest.TestCase):
    def test_exact_frozen_continuations_and_all_720_differences(self):
        _,data = build(json.loads(CONFIG.read_bytes()))
        old = prior_receipts()
        unions = {}
        for row in data["continuations"]:
            key = tuple(F(row[x]) for x in ("prior_p","hit","false_alarm","renewal_return"))
            expected = old[key]
            self.assertTrue(expected)
            cid = row["continuation_id"]
            found = [(vertices(b["sender_vertices"]),vertices(b["receiver_vertices"]),
                      F(b["receiver_cash_low"]),F(b["receiver_cash_high"]))
                     for b in data["blocks"] if b["continuation_id"] == cid]
            self.assertEqual(found, expected)
            unions[cid] = union_oracle([(low,high) for _,_,low,high in expected])
            self.assertEqual(intervals(row["receiver_gross_union"]),unions[cid])
            self.assertEqual(row["all_n_decline_witness"],1)
        self.assertEqual(len(data["cells"]),720)
        for row in data["cells"]:
            fee,budget = F(row["fee"]),F(row["verifier_budget"])
            possible = fee <= budget
            self.assertEqual(row["purchase_feasible"],int(possible))
            self.assertEqual(row["refusal_only_feasible"],int(not possible))
            if not possible:
                self.assertEqual(row["independent_increment_union"],"")
                self.assertEqual(row["independent_status"],"purchase_infeasible")
                self.assertFalse(any(row[name] for name in ("strict_buy_possible","weak_buy_possible",
                                                           "strict_refusal_possible","weak_refusal_possible",
                                                           "exact_tie_possible")))
            else:
                expected = []
                for basic,confirm in product(unions[row["basic_id"]],unions[row["confirming_id"]]):
                    corner_values = [y-x-fee for x,y in product(basic,confirm)]
                    expected.append((min(corner_values),max(corner_values)))
                expected = union_oracle(expected)
                self.assertEqual(intervals(row["independent_increment_union"]),expected)
                lo,hi = expected[0][0],expected[-1][1]
                conditions = (("strict_buy_possible",hi>0),("strict_refusal_possible",lo<0),
                              ("weak_buy_possible",hi>=0),("weak_refusal_possible",lo<=0),
                              ("strictly_robust_buy",lo>0),("strictly_robust_refusal",hi<0),
                              ("weakly_robust_buy",lo>=0),("weakly_robust_refusal",hi<=0),
                              ("opposite_strict_choices_possible",lo<0<hi),
                              ("exact_tie_possible",any(a<=0<=b for a,b in expected)))
                for name,flag in conditions:
                    self.assertEqual(row[name],int(flag))
            if row["basic_id"] == row["confirming_id"]:
                self.assertEqual(intervals(row["matched_equal_technology_increment_union"]),
                                 ((-fee,-fee),) if possible else ())
            else:
                self.assertEqual(row["matched_equal_technology_status"],"")

    def test_disconnected_opposite_strict_choices_are_not_tie(self):
        basic = Case("1/2","1/2","1/2",4)
        confirming = Case("1/2","3/4","1/4",4)
        price = compare(basic,confirming,"1/4",1)
        self.assertEqual(price.increment_union,((F(-1,4),F(-1,4)),(F(1,4),F(1,4))))
        self.assertEqual(price.status,"opposite_strict_choices")
        self.assertFalse(price.flags["exact_tie_possible"])
        at_value = compare(basic,confirming,"1/2",1)
        self.assertEqual(at_value.status,"refusal_or_tie")
        self.assertTrue(at_value.flags["weak_buy_possible"])
        self.assertFalse(at_value.flags["strict_buy_possible"])

    def test_zero_fee_and_unfunded_price_remain_distinct(self):
        basic,confirming = Case("1/2","1/2","1/2",4),Case("1/2","3/4","1/4",4)
        free = compare(basic,confirming,0,0)
        self.assertEqual(free.status,"buy_or_tie")
        self.assertTrue(free.flags["weakly_robust_buy"])
        self.assertFalse(free.flags["strictly_robust_buy"])
        constrained = compare(basic,confirming,"1/4",0)
        self.assertTrue(constrained.flags["refusal_only_feasible"])
        self.assertIsNone(constrained.increment_union)
        self.assertFalse(constrained.flags["exact_tie_possible"])

    def test_identical_technology_independent_and_coherent_are_distinct(self):
        case = Case("1/2","3/4","1/4",4)
        independent = compare(case,case,"1/4",1)
        coherent = compare(case,case,"1/4",1,matched_same_technology=True)
        self.assertEqual(independent.increment_union,tuple((a,a) for a in map(F,("-3/4","-1/4","1/4"))))
        self.assertEqual(coherent.increment_union,((F(-1,4),F(-1,4)),))
        self.assertEqual(coherent.status,"strictly_robust_refusal")
        self.assertEqual(compare(case,case,0,0,matched_same_technology=True).status,"tie_only")

    def test_interval_images_merge_touching_but_not_separated(self):
        basic = ((F(0),F(1,4)),(F(1),F(1)))
        confirming = ((F(1,2),F(1)),)
        self.assertEqual(independent_differences(basic,confirming,F(1,4)),
                         ((F(-3,4),F(-1,4)),(F(0),F(3,4))))
        edge = ((F(0),F(1,2)),(F(1),F(1)))
        self.assertEqual(independent_differences(edge,confirming,F(0)),((F(-1,2),F(1)),))
        case = Case("1/4","3/4","1/4",1)
        self.assertTrue(continuation(case).pooling_no_delivery_decline)

    def test_invalid_budget_mismatched_comparison_and_configs(self):
        case = Case("1/2","3/4","1/4",4)
        with self.assertRaises(ValueError):
            compare(case,case,-1,0)
        with self.assertRaises(ValueError):
            compare(case,Case("1/2","1/4","3/4",4),0,1,matched_same_technology=True)
        with self.assertRaises(ValueError):
            compare(case,Case("1/4","3/4","1/4",4),0,1)
        raw = json.loads(CONFIG.read_bytes())
        for fields in ({"schema_version":True},{"fees":[0,"0"]},
                       {"technology_pairs":{"bad":[[0,1],[1,1]]}},
                       {"technology_pairs":{"all":[["1/2","1/2"],["3/4","1/4"]]}},
                       {"verifier_budgets":[]},):
            with self.assertRaises(ValueError):
                validate({**raw,**fields})

    def test_cli_replays_indexed_artifacts_and_headlines(self):
        with tempfile.TemporaryDirectory() as work:
            out = Path(work)
            subprocess.run([sys.executable,"-m","competition_purpose","verification","--config",str(CONFIG),
                            "--output",str(out)],cwd=ROOT,check=True,capture_output=True)
            generated = json.loads((out/"summary.json").read_bytes())
            referred = json.loads((REFERENCE/"summary.json").read_bytes())
            for item in (generated,referred):
                item.pop("provenance")
            self.assertEqual(generated,referred)
            self.assertEqual({p.name for p in out.iterdir()},{"summary.json",*generated["artifacts"]})
            for name,metadata in generated["artifacts"].items():
                body = (out/name).read_bytes()
                self.assertEqual(body,(REFERENCE/name).read_bytes())
                self.assertEqual(metadata,{"bytes":len(body),"sha256":hashlib.sha256(body).hexdigest()})
                self.assertLessEqual(len(body),90_000)
            summary = generated["totals"]["all"]
            counts = summary["independent_flags"]
            self.assertEqual((summary["cells"],summary["funded"],counts["strict_buy_possible"],
                              counts["opposite_strict_choices_possible"],counts["strictly_robust_buy"],
                              counts["strictly_robust_refusal"]), (720,420,227,158,0,112))
            self.assertEqual(generated["label_reversal_matched_cells"],180)
            self.assertEqual(summary["matched_equal_technology_status_counts"],
                             {"purchase_infeasible":75,"strictly_robust_refusal":60,"tie_only":45})
