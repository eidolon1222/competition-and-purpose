"""Restrict CP008's continuation comparisons to exact or nearby behavior."""

from __future__ import annotations

import argparse
from collections import defaultdict
from dataclasses import dataclass
from fractions import Fraction as F
from functools import lru_cache
import hashlib
from itertools import product
from pathlib import Path

from .mixing import prevalence, prevalence_by_block, receiver_cash
from .renewal_runner import _csv_parts, SHARD_BYTES
from .reputation import Case
from .runner import load_config, provenance, write_json
from .selection import rational
from .verification import Decision, compare, continuation
from .verification_runner import validate

SLACK = F(1, 4)
MODES = {"independent": None, "same_behavior": F(0), "within_quarter": SLACK}


@dataclass(frozen=True, order=True)
class Endpoint:
    basic_block: int
    confirming_block: int
    basic_m: F
    confirming_m: F
    basic_sender: tuple[F, F]
    confirming_sender: tuple[F, F]
    basic_receiver: tuple[F, F]
    confirming_receiver: tuple[F, F]
    basic_cash: F
    confirming_cash: F


@dataclass(frozen=True)
class Component:
    low: F
    high: F
    low_witness: Endpoint
    high_witness: Endpoint


def sender_at(prior: F, m: F) -> tuple[F, F]:
    """Unique feasible sender on the ordered best-response path, at given prevalence."""
    if not 0 < prior < 1 or not 0 <= m <= 1:
        raise ValueError("invalid prior or prevalence")
    return (F(0), m/prior) if m <= prior else ((m-prior)/(1-prior), F(1))


def partner_value(case: Case, m: F) -> F:
    """Discretionary optimum (all optimal rules, including ties, give the same cash)."""
    return max(0, (case.hit+case.false_alarm)*m-case.false_alarm) + max(
        0, (2-case.hit-case.false_alarm)*m-(1-case.false_alarm))


def _clipped_vertices(basic, confirming, slack):
    """Vertices of a rectangle intersected with |confirming−basic|<=slack."""
    x0,x1 = basic
    y0,y1 = confirming
    corners = set(product(basic,confirming))
    if slack is None:
        return sorted(corners)
    for k in (-slack,slack):
        corners.update((x,x+k) for x in basic)
        corners.update((y-k,y) for y in confirming)
    return sorted((x,y) for x,y in corners if x0<=x<=x1 and y0<=y<=y1 and abs(y-x)<=slack)


def _linear_segments(case, span):
    lo,hi = span
    cuts = {lo,hi}
    for cutoff in (case.false_alarm/(case.hit+case.false_alarm),
                   (1-case.false_alarm)/(2-case.hit-case.false_alarm)):
        if lo < cutoff < hi:
            cuts.add(cutoff)
    cuts = sorted(cuts)
    return tuple(zip(cuts,cuts[1:])) or ((lo,hi),)


def _merged(segments):
    result = []
    for c in sorted(segments, key=lambda a: (a.low, a.high)):
        if result and c.low <= result[-1].high:
            old = result[-1]
            high, witness = (c.high,c.high_witness) if c.high > old.high else (old.high,old.high_witness)
            result[-1] = Component(old.low,high,old.low_witness,witness)
        else:
            result.append(c)
    return tuple(result)


def _sender_span(case, block):
    # The ordered-types equation applies to every block point. A block
    # cannot contain a segment crossing the bend unless its path is affine.
    if any(sender_at(case.prior_p,prevalence(case,a)) != a for a in block.sender):
        raise RuntimeError("sender block violates the ordered delivery path")
    lo,hi = span = prevalence_by_block(case,block)
    if lo < case.prior_p < hi:
        raise RuntimeError("convex sender block crosses the ordered path bend")
    return span


def _witness(basic,confirming,ib,ic,bblock,cblock,x,y):
    a_b,a_c = sender_at(basic.prior_p,x),sender_at(confirming.prior_p,y)
    # Each archived block is a Cartesian product; the lifted sender is in its
    # hull, so its first receiver vertex is an attainable best response.
    q_b,q_c = bblock.receiver[0],cblock.receiver[0]
    cash_b,cash_c = receiver_cash(basic,a_b,q_b),receiver_cash(confirming,a_c,q_c)
    if (cash_b,cash_c) != (partner_value(basic,x),partner_value(confirming,y)):
        raise RuntimeError("archived receiver rule fails optimal-value witness check")
    return Endpoint(ib,ic,x,y,a_b,a_c,q_b,q_c,cash_b,cash_c)


@lru_cache(maxsize=256)
def gross_support(basic: Case, confirming: Case, mode: str) -> tuple[Component, ...]:
    """Complete compact gross contrast support with attainable component endpoints."""
    if mode not in MODES:
        raise ValueError("unknown continuation comparison mode")
    if (basic.prior_p,basic.renewal_return) != (confirming.prior_p,confirming.renewal_return):
        raise ValueError("prior and renewal return must agree")
    slack = MODES[mode]
    segments = []
    worlds = [continuation(case).blocks for case in (basic,confirming)]
    for (ib,bl),(ic,cl) in product(enumerate(worlds[0],1),enumerate(worlds[1],1)):
        spans = (_sender_span(basic,bl), _sender_span(confirming,cl))
        for sb,sc in product(_linear_segments(basic,spans[0]),_linear_segments(confirming,spans[1])):
            vertices = _clipped_vertices(sb,sc,slack)
            if vertices:
                scores = sorted((partner_value(confirming,y)-partner_value(basic,x),x,y) for x,y in vertices)
                lo,x,y = scores[0]
                hi,u,v = scores[-1]
                segments.append(Component(lo,hi,_witness(basic,confirming,ib,ic,bl,cl,x,y),
                                          _witness(basic,confirming,ib,ic,bl,cl,u,v)))
    result = _merged(segments)
    if not result:
        raise RuntimeError("common all-refrain/decline continuation is missing")
    if mode == "independent":
        actual = tuple((w.low,w.high) for w in result)
        expected = compare(basic,confirming,0,0).increment_union
        if actual != expected:
            raise RuntimeError("independent gross support fails CP008 replay")
    return result


def net_choice(components, fee, budget):
    fee,budget = rational(fee,"fee"),rational(budget,"budget")
    if min(fee,budget) < 0:
        raise ValueError("fee and budget must be nonnegative")
    return (Decision(True,tuple((c.low-fee,c.high-fee) for c in components)) if fee <= budget
            else Decision(False,None))


def _encode(intervals):
    return "" if intervals is None else "|".join(f"[{lo},{hi}]" for lo,hi in intervals)


def _point(x):
    return ",".join(map(str,x))


def build(config):
    priors,returns,fees,budgets,pairs = validate(config)
    physical,cells,witnesses = [],[],[]
    benchmark = {}
    counts = defaultdict(int)
    label_lookup = {}
    for pair_id,(name,pi,r) in enumerate(product(pairs,priors,returns),1):
        a,b = (Case(pi,*t,r) for t in pairs[name])
        data = {mode:gross_support(a,b,mode) for mode in MODES}
        row = dict(pair_id=pair_id, technology_pair=name, prior_p=str(pi), renewal_return=str(r),
                   basic_h=str(a.hit), basic_f=str(a.false_alarm), confirming_h=str(b.hit), confirming_f=str(b.false_alarm))
        for label,components in data.items():
            row[label+"_gross"] = _encode(tuple((p.low,p.high) for p in components))
            for component_id,comp in enumerate(components,1):
                for edge,value,w in (("low",comp.low,comp.low_witness),("high",comp.high,comp.high_witness)):
                    witnesses.append(dict(pair_id=pair_id,mode=label,component_id=component_id,edge=edge,
                                          gross_increment=str(value), basic_block=w.basic_block,
                                          confirming_block=w.confirming_block, basic_m=str(w.basic_m),
                                          confirming_m=str(w.confirming_m),basic_sender=_point(w.basic_sender),
                                          confirming_sender=_point(w.confirming_sender),
                                          basic_receiver=_point(w.basic_receiver),
                                          confirming_receiver=_point(w.confirming_receiver),
                                          basic_cash=str(w.basic_cash),confirming_cash=str(w.confirming_cash)))
        physical.append(row)
        label_lookup[name,pi,r] = tuple(row[m+"_gross"] for m in MODES)
        for k,budget in product(fees,budgets):
            c = dict(pair_id=pair_id,fee=str(k),budget=str(budget),purchase_feasible=int(k<=budget))
            counts["affordable"] += k<=budget
            for mode,components in data.items():
                choice = net_choice(components,k,budget)
                flags = choice.flags
                c.update({mode+"_status":choice.status, mode+"_net":_encode(choice.increment_union)})
                counts[mode+"_strict_buy"] += flags["strict_buy_possible"]
                counts[mode+"_positive_fee_strict_buy"] += k>0 and flags["strict_buy_possible"]
                counts[mode+"_strict_robust_buy"] += flags["strictly_robust_buy"]
                counts[mode+"_tie"] += flags["exact_tie_possible"]
                counts[mode+"_opposite_strict"] += flags["opposite_strict_choices_possible"]
            cells.append(c)
            if (pi,r,k,budget)==(F(1,2),4,F(1,4),1):
                benchmark[name] = {m:c[m+"_net"] for m in MODES}
    label_reversal = None
    direct,reverse = "upgrade_from_uninformative","reverse_confirmation"
    if direct in pairs and reverse in pairs and pairs[reverse] == tuple(tuple(1-v for v in x) for x in pairs[direct]):
        if any(label_lookup[direct,p,r] != label_lookup[reverse,p,r] for p,r in product(priors,returns)):
            raise RuntimeError("label reversal changes economic support")
        label_reversal = len(priors)*len(returns)
    result = dict(status="ok", model="matched_verification_v1", physical_pairs=len(physical), cells=len(cells),
                  endpoint_witness_rows=len(witnesses), counts=dict(counts), prevalence_slack=str(SLACK),
                  label_reversal_physical_pairs=label_reversal, benchmark=benchmark,
                  scope=[
                      "Same prevalence is identical type-conditional delivery here only: positive purpose increment and shared prior force the unique ordered sender path.",
                      "Other comparisons allow independent or within-quarter prevalence differences; none assigns probability weights or actual equilibrium selection.",
                      "Every endpoint is an attainable gross continuation contrast; subtract the fee if funded. Block IDs are one-based in the pinned CP007 solver's deterministic discretionary block order.",
                      "Intervals are exact unions, not envelopes; a missing interior value is not a tie. Unfunded purchase has no payoff contrast.",
                      "A positive support result is conditional within this game, not a causal effect, observed adoption, welfare or survival.",
                  ])
    return result, dict(physical=physical,cells=cells,witnesses=witnesses)


def run(config: Path, output: Path):
    parsed,raw = load_config(config)
    summary,data = build(parsed)
    artifacts = {name:text.encode() for key,value in data.items() for name,text in _csv_parts(key,value).items()}
    if max(map(len,artifacts.values())) > SHARD_BYTES:
        raise ValueError("matched verification artifact exceeds shard limit")
    summary["provenance"] = provenance(raw)
    summary["artifacts"] = {name:dict(bytes=len(blob),sha256=hashlib.sha256(blob).hexdigest())
                            for name,blob in artifacts.items()}
    output.mkdir(parents=True,exist_ok=True)
    for name in sorted(artifacts):
        (output/name).write_bytes(artifacts[name])
    write_json(output/"summary.json",summary)
    return summary


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--config", type=Path, required=True)
    parser.add_argument("--output", type=Path, required=True)
    args = parser.parse_args()
    try:
        run(args.config,args.output)
    except (ValueError,OSError) as exc:
        parser.error(str(exc))


if __name__ == "__main__":
    main()
