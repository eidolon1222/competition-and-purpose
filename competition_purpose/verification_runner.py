"""Generate exact auditable report-choice receipts without selecting continuations."""

from __future__ import annotations

from collections import Counter
from fractions import Fraction as F
import hashlib
from itertools import product
from pathlib import Path

from .renewal_runner import SHARD_BYTES, _csv_parts
from .reputation import Case
from .runner import load_config, provenance, require_keys, write_json
from .selection import rational
from .verification import Decision, compare, continuation


def validate(config):
    require_keys(config, {"schema_version", "priors_p", "renewal_returns", "fees", "verifier_budgets",
                          "technology_pairs"}, {"description"})
    if type(config["schema_version"]) is not int or config["schema_version"] != 1:
        raise ValueError("schema_version must be the integer 1")
    if "description" in config and type(config["description"]) is not str:
        raise ValueError("description must be a string")

    def grid(name):
        supplied = config[name]
        if type(supplied) is not list or not supplied:
            raise ValueError(f"{name} must be a nonempty array")
        exact = [rational(v, name) for v in supplied]
        if len(set(exact)) != len(exact):
            raise ValueError(f"{name} contains duplicate exact values")
        return exact

    pairs = config["technology_pairs"]
    if type(pairs) is not dict or not pairs:
        raise ValueError("technology_pairs must be a nonempty object")
    parsed = {}
    for name,pair in pairs.items():
        if name == "all":
            raise ValueError("technology pair name all is reserved for aggregate results")
        if not name or not name.isascii() or not name.replace("_", "").isalnum():
            raise ValueError("technology pair names must be ASCII alphanumeric or underscore")
        if type(pair) is not list or len(pair) != 2 or any(type(t) is not list or len(t) != 2 for t in pair):
            raise ValueError("technology pairs must be [[h_basic,f_basic],[h_confirm,f_confirm]]")
        arms = tuple(tuple(rational(v, name) for v in t) for t in pair)
        if not all(0 < v < 1 for t in arms for v in t):
            raise ValueError("technology signal probabilities must be strictly interior")
        parsed[name] = arms
    pi,r,k,b = map(grid, ("priors_p","renewal_returns","fees","verifier_budgets"))
    if not all(0 < p < 1 for p in pi) or min((*r,*k,*b)) < 0:
        raise ValueError("require interior priors, nonnegative returns, fees and budgets")
    if len(pi)*len(r)*len(k)*len(b)*len(pairs) > 2_000:
        raise ValueError("verification exceeds the 2000-cell budget")
    return pi,r,k,b,parsed


def _intervals(intervals):
    return "" if intervals is None else "|".join(f"[{lo},{hi}]" for lo,hi in intervals)


def _points(vertices):
    return "|".join(f"{a},{b}" for a,b in vertices)


def build(config):
    priors, returns, fees, budgets, technologies = validate(config)
    conditions, payoff_blocks, cells, lookup = [], [], [], {}
    examples = []

    def observation(case):
        if case in lookup:
            return lookup[case]
        cid = lookup[case] = len(lookup)+1
        values = continuation(case)
        conditions.append(dict(continuation_id=cid, prior_p=str(case.prior_p),
                               hit=str(case.hit), false_alarm=str(case.false_alarm),
                               renewal_return=str(case.renewal_return), blocks=len(values.blocks),
                               receiver_gross_union=_intervals(values.payoff_union),
                               all_n_decline_witness=int(values.pooling_no_delivery_decline)))
        for id_,(block,(low,high)) in enumerate(zip(values.blocks, values.block_payoffs, strict=True),1):
            payoff_blocks.append(dict(continuation_id=cid, block_id=id_, sender_vertices=_points(block.sender),
                                      receiver_vertices=_points(block.receiver), receiver_cash_low=str(low),
                                      receiver_cash_high=str(high)))
        return cid

    for ci,(label,p,r,k,b) in enumerate(product(technologies,priors,returns,fees,budgets), 1):
        a,z = (Case(p,*arm,r) for arm in technologies[label])
        iid,jid = observation(a),observation(z)
        choice = compare(a,z,k,b)
        matched = compare(a,z,k,b,matched_same_technology=True) if a == z else None
        row = dict(cell_id=ci, technology_pair=label, basic_id=iid, confirming_id=jid,
                   prior_p=str(p), renewal_return=str(r), fee=str(k), verifier_budget=str(b),
                   purchase_feasible=int(choice.feasible), independent_status=choice.status,
                   independent_increment_union=_intervals(choice.increment_union),
                   **{key:int(value) for key,value in choice.flags.items()},
                   coherent_tie_with_opposite_strict_choices=int(choice.flags["exact_tie_possible"]
                                                                  and choice.flags["opposite_strict_choices_possible"]),
                   matched_equal_technology_status="" if matched is None else matched.status,
                   matched_equal_technology_increment_union="" if matched is None else _intervals(matched.increment_union))
        cells.append(row)
        if p == F(1,2) and r == 4 and k == F(1,4) and b == 1:
            examples.append({"technology_pair":label, "cell_id":ci,
                             "basic_receiver_gross_union":_intervals(continuation(a).payoff_union),
                             "confirming_receiver_gross_union":_intervals(continuation(z).payoff_union),
                             "independent_increment_union":row["independent_increment_union"],
                             "independent_status":choice.status,
                             "exact_tie_possible":choice.flags["exact_tie_possible"],
                             "matched_status":matched.status if matched else None,
                             "matched_increment_union":_intervals(matched.increment_union) if matched else None})

    def totals(rows):
        flags = Decision(False, None).flags
        return dict(cells=len(rows), funded=sum(row["purchase_feasible"] for row in rows),
                    independent_status_counts=dict(Counter(row["independent_status"] for row in rows)),
                    independent_flags={k:sum(row[k] for row in rows) for k in flags},
                    reversal_with_exact_tie=sum(row["coherent_tie_with_opposite_strict_choices"] for row in rows),
                    matched_equal_technology_status_counts=dict(Counter(
                        row["matched_equal_technology_status"] for row in rows if row["matched_equal_technology_status"])))

    if not all(row["all_n_decline_witness"] for row in conditions):
        raise RuntimeError("expected prior-model no-delivery/decline pooling equilibrium is missing")
    labeled, reversed_ = "upgrade_from_uninformative", "reverse_confirmation"
    reflection = None
    if labeled in technologies and reversed_ in technologies:
        a,z = technologies[labeled]
        ar,zr = technologies[reversed_]
        if ar == tuple(1-v for v in a) and zr == tuple(1-v for v in z):
            # Stronger than equality of extrema: canonical receiver hull swap retains every sender/receiver point.
            for p,r,(h,f) in product(priors,returns,(a,z)):
                direct = continuation(Case(p,h,f,r))
                reverse = continuation(Case(p,1-h,1-f,r))
                if ({(block.sender,tuple(sorted((y,x) for x,y in block.receiver))) for block in direct.blocks}
                        != {(block.sender,block.receiver) for block in reverse.blocks}
                        or direct.payoff_union != reverse.payoff_union):
                    raise RuntimeError("signal reversal failed geometry or payoff parity")
            rows = {k:[row for row in cells if row["technology_pair"] == k] for k in (labeled,reversed_)}
            reflection = len(rows[labeled])
            for ra,rz in zip(rows[labeled], rows[reversed_], strict=True):
                if ra["independent_increment_union"] != rz["independent_increment_union"]:
                    raise RuntimeError("signal reversal failed purchase increment parity")
    result = {
        "status":"ok", "model":"costly_verification_v1", "cells":len(cells),
        "continuations":len(conditions), "continuation_geometry_blocks":len(payoff_blocks),
        "all_continuations_allow_zero_all_n_decline":True, "label_reversal_matched_cells":reflection,
        "totals":{"all":totals(cells), **{name:totals([r for r in cells if r["technology_pair"] == name])
                                        for name in technologies}},
        "benchmark_prior_half_return_four_fee_quarter_budget_one":examples,
        "scope":[
            "The public report choice takes place before the private type is drawn; renewal stays discretionary in both continuations.",
            "A continuation table value is a gross expected receiver payoff conditional on that technology, not an adopted outcome or simulated receipt. Vertex hull coordinates are (a_M,a_P) and (q+,q−).",
            "A purchase fee is paid upfront only if buying, regardless of later renewal; a purchase that cannot be financed is not a feasible strategy and has no increment or payoff-comparison flags.",
            "Increment means confirming net of fee minus basic. Independent choices of continuation equilibria are a benchmark. Opposite strict signs need not imply an available exact tie.",
            "Matched means pairing the very same continuation with itself at equal technology only; it is an imposed selection coherence control, not a prediction of which equilibrium is selected.",
            "This is support under stipulated incentives and evidence quality, not revealed adoption, equilibrium selection, empirical evidence or welfare.",
        ],
    }
    return result, {"cells":cells,"continuations":conditions,"blocks":payoff_blocks}


def _svg(summary):
    counts = summary["totals"]["all"]
    flags = counts["independent_flags"]
    n = counts["cells"]
    entries = (("Report purchase is affordable", counts["funded"], "#1a7785"),
               ("Strict purchase is possible", flags["strict_buy_possible"], "#34548a"),
               ("Both strict choices are possible", flags["opposite_strict_choices_possible"], "#655591"),
               ("Every comparison strictly favors purchase", flags["strictly_robust_buy"], "#a14c26"))
    lines = [
        '<svg xmlns="http://www.w3.org/2000/svg" width="870" height="300" viewBox="0 0 870 300">',
        '<rect width="870" height="300" fill="#ffffff"/>',
        '<g font-family="sans-serif" fill="#16293a">',
        '<text x="24" y="34" font-size="21" font-weight="bold">Better evidence need not make verification worth buying</text>',
        f'<text x="24" y="59" font-size="13">Independent continuation comparison across {n} settings; grid counts, not prices or adoption rates</text>',
    ]
    for j,(label,n_yes,color) in enumerate(entries):
        y = 90 + 45*j
        lines += [f'<text x="24" y="{y+16}" font-size="14">{label}</text>',
                  f'<rect x="390" y="{y}" width="390" height="21" rx="3" fill="#e8eef2"/>',
                  f'<rect x="390" y="{y}" width="{390*n_yes/n:.2f}" height="21" rx="3" fill="{color}"/>',
                  f'<text x="805" y="{y+16}" font-size="15" font-weight="bold">{n_yes}</text>']
    return "\n".join([*lines,"</g></svg>"]) + "\n"


def run_verification(config_path: Path, output: Path):
    config, raw = load_config(config_path)
    summary, tables = build(config)
    summary["provenance"] = provenance(raw)
    artifacts = {name:body.encode() for key,data in tables.items() for name,body in _csv_parts(key,data).items()}
    artifacts["support.svg"] = _svg(summary).encode()
    if any(len(body) > SHARD_BYTES for body in artifacts.values()):
        raise ValueError("verification artifact exceeds shard limit")
    summary["artifacts"] = {name:{"bytes":len(body), "sha256":hashlib.sha256(body).hexdigest()}
                            for name,body in artifacts.items()}
    output.mkdir(parents=True,exist_ok=True)
    for name in sorted(artifacts):
        (output/name).write_bytes(artifacts[name])
    write_json(output/"summary.json",summary)
    return summary
