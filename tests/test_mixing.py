from fractions import Fraction as F
import hashlib
from itertools import combinations, product
import json
from pathlib import Path
import subprocess
import sys
import tempfile
import unittest

from competition_purpose.mixing import (
    Block, boolean_witnesses, joint, prevalence_union, receiver_cash_range, sender_cash_utility, support,
)
from competition_purpose.reputation import Case, candidates
from competition_purpose.reputation_runner import validate

ROOT = Path(__file__).resolve().parents[1]
CONFIG = ROOT / "configs/noisy_reputation.json"
REFERENCE = ROOT / "examples/mixing"
ZERO, ONE = F(0), F(1)
UNIT = (ZERO, ONE)


def faces(bound, cuts):
    """Endpoint singletons and open adjacent chambers with rational sample."""
    edges = sorted({*bound, *(p for p in cuts if bound[0] <= p <= bound[1])})
    yield from ((x, x, x) for x in edges)
    yield from ((x, y, (x+y)/2) for x,y in zip(edges, edges[1:]))


def clip_box(bounds, coefs, slab):
    """Independent 1D inverse image: cut the four specified box sides directly."""
    lower, upper, _ = slab
    def linear(p):
        return sum(x*y for x,y in zip(p,coefs))
    pts = {p for p in product(*bounds) if lower <= linear(p) <= upper}
    for i, j in ((0,1),(1,0)):
        if not coefs[j]:
            continue
        for known, edge in product(bounds[i], (lower, upper)):
            alt = (edge - known*coefs[i])/coefs[j]
            if bounds[j][0] <= alt <= bounds[j][-1]:
                pts.add((known, alt) if i == 0 else (alt, known))
    if lower < upper and (not pts or max(map(linear, pts)) <= lower or min(map(linear, pts)) >= upper):
        return ()
    return tuple(sorted(pts))


def best(gap):
    return (ONE,) if gap > 0 else (ZERO,) if gap < 0 else UNIT


def oracle(case, institution):
    """Complete scalar chambers, independent of production mode enumeration.

    In a chamber, all best-response boxes are fixed; intersect each box with
    its own scalar chamber exactly. Discard intersections on an excluded edge,
    then take closure because the complementarity solution itself is closed.
    """
    pi, h, f, r = vars(case).values()
    cash_slope = r*(h-f)
    sender_cuts = () if not cash_slope else (1/cash_slope, F(1,4)/cash_slope)
    receiver_cuts = (f/(h+f), (1-f)/(2-h-f))
    info = []
    for m in faces(UNIT, receiver_cuts):
        m0 = m[-1]
        qbox = ((ONE,), (ZERO,)) if institution == "binding_positive" else (
            best(m0*h - (1-m0)*f), best(m0*(1-h) - (1-m0)*(1-f)))
        for d in faces((-ONE, ONE), sender_cuts):
            d0 = d[-1]
            abox = (best(cash_slope*d0-1), best(cash_slope*d0-F(1,4)))
            a = clip_box(abox, (1-pi, pi), m)
            q = clip_box(qbox, (ONE, -ONE), d)
            if a and q:
                info.append((a,q))
    return info


def hull_contains(vertices, p):
    def direction(a,b,c):
        return (b[0]-a[0])*(c[1]-a[1]) - (b[1]-a[1])*(c[0]-a[0])
    if p in vertices:
        return True
    for a,b in combinations(vertices, 2):
        if direction(a,b,p) == 0 and all(min(x,y) <= z <= max(x,y) for x,y,z in zip(a,b,p)):
            return True
    for a,b,c in combinations(vertices, 3):
        if direction(a,b,c):
            sides = (direction(a,b,p), direction(b,c,p), direction(c,a,p))
            if all(x >= 0 for x in sides) or all(x <= 0 for x in sides):
                return True
    return False


def literal_gaps(case, a, q):
    pi,h,f,r = vars(case).values()
    per_type = []
    signal_payoff = [ZERO,ZERO]
    for i, (ptype, own_mix) in enumerate(zip((1-pi,pi),a)):
        choices = []
        for act, share, signal_h in (("D", own_mix, h), ("N",1-own_mix,f)):
            gain = ZERO
            for j, p in enumerate((signal_h,1-signal_h)):
                gain += p*(r*q[j] - (act == "D") + (F(3,4) if (act == "D" and i == 1) else 0))
                signal_payoff[j] += p*ptype*share*(1 if act == "D" else -1)
            choices.append(gain)
        per_type.append(choices[0]-choices[1])
    return per_type, signal_payoff


def exact_box_check(case, block, institution):
    a, q = block.sender, block.receiver
    for coordinate, gap_side, own, other in [(0,0,a,q),(1,0,a,q),(0,1,q,a),(1,1,q,a)]:
        if gap_side and institution == "binding_positive":
            if q != ((ONE,ZERO),):
                return False
            continue
        supports = {p[coordinate] for p in own}
        # Positive probability of both actions anywhere in the hull (including
        # a mixture of its vertices) requires a zero gap for every other-side vertex.
        can_zero = min(supports) < 1
        can_one = max(supports) > 0
        for vertex in other:
            gap = (literal_gaps(case, a[0], vertex) if not gap_side else literal_gaps(case, vertex, q[0]))[gap_side][coordinate]
            if (can_zero and gap > 0) or (can_one and gap < 0):
                return False
    return True


class MixingTests(unittest.TestCase):
    def test_independent_scalar_chambers_cover_all_270_institutions(self):
        for case in validate(json.loads(CONFIG.read_bytes())):
            for institution in ("discretion", "binding_positive"):
                got = support(case, institution)
                expected = oracle(case, institution)
                self.assertTrue(expected)
                for a,q in expected:
                    self.assertTrue(any(all(hull_contains(b.sender,p) for p in a)
                                        and all(hull_contains(b.receiver,p) for p in q) for b in got),
                                    (case,institution,a,q))
                self.assertTrue(all(exact_box_check(case, b, institution) for b in got), (case,institution))
                self.assertEqual(len(got), len(set(got)))

    def test_complete_pure_projection_on_grid_and_frozen_receipt(self):
        import csv
        with (ROOT / "examples/reputation/cases-01.csv").open(newline="") as file:
            previous = list(csv.DictReader(file))
        self.assertEqual(len(previous), 135)
        for row, case in zip(previous, validate(json.loads(CONFIG.read_bytes())), strict=True):
            self.assertEqual(tuple(F(row[k]) for k in ("prior_p","hit","false_alarm","renewal_return")),
                             tuple(vars(case).values()))
            for i in ("discretion","binding_positive"):
                pure = boolean_witnesses(support(case, i))
                self.assertEqual(pure, {(r.type_map,r.receiver) for r in candidates(case,i) if r.supported})
                self.assertEqual(pure, {tuple(s.split("/")) for s in row[f"{i}_support"].split("|")})

    def test_exact_disconnected_benchmark_and_payoffs(self):
        case = Case("1/2","3/4","1/4",4)
        mixed = ((F(1,2),ONE),(ONE,F(1,2)))
        blocks = support(case,"discretion")
        self.assertIn(Block((mixed[0],),(mixed[1],)),blocks)
        self.assertEqual(prevalence_union(case,blocks), ((ZERO,ZERO),(F(1,4),F(1,4)),(F(3,4),F(3,4))))
        dpos,dneg = joint(case,mixed[0])
        self.assertEqual((dpos[0]/sum(dpos),dneg[0]/sum(dneg)),(F(9,10),F(1,2)))
        self.assertEqual(literal_gaps(case,*mixed), ([ZERO,F(3,4)],[F(1,2),ZERO]))
        self.assertEqual(receiver_cash_range(case,blocks),(ZERO,F(1,2)))
        self.assertEqual(sender_cash_utility(case,*mixed),((F(5,2),F(5,2)),(F(5,2),F(13,4))))

    def test_closed_interval_exact_ties_and_uninformative(self):
        tied = Case("1/2","3/4","1/4",2)
        self.assertEqual(prevalence_union(tied,support(tied,"binding_positive")), ((F(1,2),ONE),))
        equal = Case("1/2","1/2","1/2",5)
        self.assertEqual(prevalence_union(equal,support(equal,"discretion")), ((ZERO,ZERO),))
        self.assertEqual(prevalence_union(equal,support(equal,"binding_positive")), ((ZERO,ZERO),))

    def test_reverse_evidence_mixes_but_binding_cannot_help_delivery(self):
        reversed_case = Case("1/2","1/4","3/4",4)
        flipped = Case("1/2","3/4","1/4",4)
        reverse_blocks = set(support(reversed_case,"discretion"))
        self.assertEqual(reverse_blocks,
                         {Block(b.sender,tuple(sorted((y,x) for x,y in b.receiver)))
                          for b in support(flipped,"discretion")})
        self.assertEqual(prevalence_union(reversed_case,support(reversed_case,"binding_positive")),((ZERO,ZERO),))

    def test_cli_index_replay_and_headlines(self):
        with tempfile.TemporaryDirectory() as work:
            out = Path(work)
            subprocess.run([sys.executable,"-m","competition_purpose","mixing","--config",str(CONFIG),
                            "--output",str(out)],cwd=ROOT,check=True,capture_output=True)
            generated = json.loads((out/"summary.json").read_bytes())
            reference = json.loads((REFERENCE/"summary.json").read_bytes())
            for item in (generated,reference):
                item.pop("provenance")
            self.assertEqual(generated,reference)
            self.assertEqual({p.name for p in out.iterdir()},{"summary.json",*generated["artifacts"]})
            for name, metadata in generated["artifacts"].items():
                body=(out/name).read_bytes()
                self.assertEqual(body,(REFERENCE/name).read_bytes())
                self.assertEqual(metadata,{"bytes":len(body),"sha256":hashlib.sha256(body).hexdigest()})
                self.assertLessEqual(len(body),90000)
            self.assertEqual(generated["distinct_geometry_blocks"],499)
            d = generated["totals"]["all"]["institutions"]["discretion"]
            self.assertEqual((d["new_prevalence_support"],d["positive_without_positive_pure"],
                              d["disconnected"],d["supports_full_prevalence"]),(72,44,78,0))
