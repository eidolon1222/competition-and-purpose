"""Export complete mixed-support geometry and exact scoped summaries."""

from __future__ import annotations

import hashlib
from fractions import Fraction as F
from pathlib import Path

from .mixing import (boolean_witnesses, joint, prevalence, prevalence_by_block, prevalence_union,
                     receiver_cash, receiver_cash_range, sender_cash_utility, support)
from .renewal_runner import SHARD_BYTES, _csv_parts
from .reputation import BINDING, DISCRETION, INSTITUTIONS, candidates
from .reputation_runner import _slist, validate
from .runner import load_config, provenance, write_json

FLAGS = ("new_prevalence_support", "positive_without_positive_pure", "higher_maximum_than_pure",
         "disconnected", "nondegenerate_interval", "supports_full_prevalence", "allows_negative_receiver_cash")
PAIRED = ("same_prevalence_support", "every_binding_strictly_higher", "every_binding_strictly_lower",
          "some_binding_higher", "some_binding_lower")


def _blockstats(case, blocks):
    intervals = prevalence_union(case, blocks)
    pure = boolean_witnesses(blocks)
    cash = receiver_cash_range(case, blocks)
    pure_m = {prevalence(case, tuple(F(a == "D") for a in actions)) for actions, _ in pure}
    return intervals, dict(
        blocks=len(blocks),
        prevalence_union=_slist(f"[{lo},{hi}]" for lo, hi in intervals),
        prevalence_min=str(intervals[0][0]),
        prevalence_max=str(intervals[-1][1]),
        pure_support=_slist(f"{a}/{q}" for a, q in sorted(pure)),
        receiver_cash_min=str(cash[0]),
        receiver_cash_max=str(cash[1]),
        new_prevalence_support=int(any(lo != hi or lo not in pure_m for lo, hi in intervals)),
        positive_without_positive_pure=int(not any(pure_m) and intervals[-1][1] > 0),
        higher_maximum_than_pure=int(intervals[-1][1] > max(pure_m)),
        disconnected=int(len(intervals) > 1),
        nondegenerate_interval=int(any(lo != hi for lo, hi in intervals)),
        supports_full_prevalence=int(intervals[-1][1] == 1),
        allows_negative_receiver_cash=int(cash[0] < 0),
    )


def _point(p):
    return ",".join(map(str, p))


def _benchmark(case, a, q):
    masses = joint(case, a)
    cash, utility = sender_cash_utility(case, a, q)
    return {
        "sender_a_m_a_p": list(map(str, a)), "receiver_q_plus_q_minus": list(map(str, q)),
        "delivered_prevalence": str(prevalence(case, a)),
        "posterior_d_positive_then_negative": [str(d / (d+n)) for d, n in masses],
        "actor_cash_m_p": list(map(str, cash)), "actor_utility_m_p": list(map(str, utility)),
        "actor_d_minus_n_utility_m_p": [
            str(case.renewal_return*(case.hit-case.false_alarm)*(q[0]-q[1])-1+v)
            for v in (0, F(3, 4))
        ],
        "receiver_cash": str(receiver_cash(case, a, q)),
    }


def build(config):
    cases, geometry, benchmark = [], [], None
    for case_id, case in enumerate(validate(config), 1):
        info = "positive" if case.hit > case.false_alarm else "reverse" if case.hit < case.false_alarm else "equal"
        row = dict(case_id=case_id, prior_p=str(case.prior_p), hit=str(case.hit), false_alarm=str(case.false_alarm),
                   renewal_return=str(case.renewal_return), evidence=info)
        chosen = {}
        example = {}
        known = (case.prior_p, case.hit, case.false_alarm, case.renewal_return) == (F(1, 2), F(3, 4), F(1, 4), 4)
        for i in INSTITUTIONS:
            blocks = support(case, i)
            pure = {(w.type_map, w.receiver) for w in candidates(case, i) if w.supported}
            if boolean_witnesses(blocks) != pure:
                raise RuntimeError("mixed support disagrees with original pure solver")
            intervals, stats = _blockstats(case, blocks)
            chosen[i] = intervals
            row.update({f"{i}_{key}": val for key, val in stats.items()})
            if known:
                example[i] = {"prevalence_union": [[str(lo), str(hi)] for lo, hi in intervals],
                              "points": [_benchmark(case, b.sender[0], b.receiver[0]) for b in blocks]}
            for block_id, block in enumerate(blocks, 1):
                lo, hi = prevalence_by_block(case, block)
                lower_pay, upper_pay = receiver_cash_range(case, [block])
                geometry.append(dict(case_id=case_id, institution=i, block_id=block_id,
                                     sender_vertices=_slist(map(_point, block.sender)),
                                     receiver_vertices=_slist(map(_point, block.receiver)),
                                     geometry="convex_hull_product", prevalence_min=str(lo), prevalence_max=str(hi),
                                     receiver_cash_min=str(lower_pay), receiver_cash_max=str(upper_pay)))
        if known:
            benchmark = {"case_id": case_id, **example}
        disc, bind = (chosen[k] for k in INSTITUTIONS)
        row.update(same_prevalence_support=int(disc == bind),
                   every_binding_strictly_higher=int(bind[0][0] > disc[-1][-1]),
                   every_binding_strictly_lower=int(bind[-1][-1] < disc[0][0]),
                   some_binding_higher=int(bind[-1][-1] > disc[0][0]),
                   some_binding_lower=int(bind[0][0] < disc[-1][-1]))
        cases.append(row)

    def totals(rows):
        return {
            "physical_cells": len(rows),
            "institutions": {i: {k: sum(row[f"{i}_{k}"] for row in rows) for k in ("blocks", *FLAGS)}
                             for i in INSTITUTIONS},
            "paired": {key: sum(row[key] for row in rows) for key in PAIRED},
        }

    return {
        "status": "ok",
        "model": "noisy_reputation_mixed_support_v1",
        "physical_cells": len(cases),
        "institution_cells": 2 * len(cases),
        "distinct_geometry_blocks": len(geometry),
        "pure_boolean_parity_with_cp006": True,
        "totals": {"all": totals(cases), **{key: totals([row for row in cases if row["evidence"] == key])
                                            for key in ("positive", "equal", "reverse")}},
        "benchmark_prior_half_hit_three_quarters_false_alarm_quarter_return_four": benchmark,
        "scope": [
            "Each geometry row is a product of the closed convex hulls of listed vertices, not only vertex pairs.",
            "The complete solution is a union of these products; identical blocks are deduplicated but different blocks may intersect or overlap.",
            "Coordinates are sender P(D|M), P(D|P), receiver P(R|+), P(R|−); type-conditional action mixing and signal-conditional renewal with no public correlation device.",
            "Each prevalence component is a closed attainable interval, including singletons; gaps are not feasible. Extrema need not select a unique strategy.",
            "Actor utility and material cash differ by private delivery value; receiver cash is expected material payoff, not welfare or a claim that binding renewal will be adopted.",
            "All probabilities here describe consistent one-shot strategy support under stated assumptions; no selection, observed prevalence, learning or evolutionary claim.",
        ],
    }, {"cases": cases, "blocks": geometry}


def _svg(summary):
    counts = summary["totals"]["all"]["institutions"]
    values = (
        ("Discretion: new delivered prevalence", counts[DISCRETION]["new_prevalence_support"], "#34548a"),
        ("Discretion: positive only with mixing", counts[DISCRETION]["positive_without_positive_pure"], "#655591"),
        ("Discretion: disconnected support", counts[DISCRETION]["disconnected"], "#1a7785"),
        ("Binding: new delivered prevalence", counts[BINDING]["new_prevalence_support"], "#a14c26"),
    )
    total = max(1, summary["physical_cells"])
    lines = [
        '<svg xmlns="http://www.w3.org/2000/svg" width="870" height="300" viewBox="0 0 870 300">',
        '<rect width="870" height="300" fill="#ffffff"/>',
        '<g font-family="sans-serif" fill="#16293a">',
        '<text x="24" y="34" font-size="21" font-weight="bold">Mixed strategies widen delivered-prevalence support</text>',
        f'<text x="24" y="59" font-size="13">Exact support across {summary["physical_cells"]} matched settings; counts, not observed probabilities</text>',
    ]
    for j, (name, count, color) in enumerate(values):
        y = 90 + 45*j
        lines += [f'<text x="24" y="{y+16}" font-size="14">{name}</text>',
                  f'<rect x="390" y="{y}" width="390" height="21" rx="3" fill="#e8eef2"/>',
                  f'<rect x="390" y="{y}" width="{390*count/total:.2f}" height="21" rx="3" fill="{color}"/>',
                  f'<text x="805" y="{y+16}" font-size="15" font-weight="bold">{count}</text>']
    return "\n".join([*lines, "</g></svg>"]) + "\n"


def run_mixing(config_path: Path, output: Path):
    config, raw = load_config(config_path)
    summary, tables = build(config)
    summary["provenance"] = provenance(raw)
    artifacts = {name: body.encode() for key, data in tables.items() for name, body in _csv_parts(key, data).items()}
    artifacts["support.svg"] = _svg(summary).encode()
    if any(len(body) > SHARD_BYTES for body in artifacts.values()):
        raise ValueError("mixing artifact exceeds shard limit")
    summary["artifacts"] = {name: {"bytes": len(body), "sha256": hashlib.sha256(body).hexdigest()}
                            for name, body in artifacts.items()}
    output.mkdir(parents=True, exist_ok=True)
    for name in sorted(artifacts):
        (output / name).write_bytes(artifacts[name])
    write_json(output / "summary.json", summary)
    return summary
