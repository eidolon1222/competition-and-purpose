"""Generate indexed exact evidence for the noisy-reputation grid."""

from __future__ import annotations

from collections import Counter
import hashlib
from itertools import product

from .reputation import BINDING, DISCRETION, INSTITUTIONS, SIGNALS, TYPE_MAPS, Case, beliefs, candidates
from .renewal_runner import _csv_parts, SHARD_BYTES
from .runner import load_config, provenance, require_keys, write_json
from .selection import rational


def validate(config):
    require_keys(config, {"schema_version", "priors_p", "signal_rates", "renewal_returns"}, {"description"})
    if type(config["schema_version"]) is not int or config["schema_version"] != 1:
        raise ValueError("schema_version must be the integer 1")
    if "description" in config and type(config["description"]) is not str:
        raise ValueError("description must be a string")

    def exact_grid(name, convert):
        supplied = config[name]
        if type(supplied) is not list or not supplied:
            raise ValueError(f"{name} must be a nonempty array")
        exact = [convert(v) for v in supplied]
        if len(set(exact)) != len(exact):
            raise ValueError(f"{name} contains duplicate exact values")
        return exact

    def rates(value):
        if type(value) is not list or len(value) != 2:
            raise ValueError("signal_rates rows must be [hit, false_alarm]")
        return tuple(rational(n, "signal rate") for n in value)

    priors = exact_grid("priors_p", lambda v: rational(v, "prior_p"))
    signals = exact_grid("signal_rates", rates)
    returns = exact_grid("renewal_returns", lambda v: rational(v, "renewal_return"))
    if len(priors) * len(signals) * len(returns) > 2_000:
        raise ValueError("reputation exceeds 2000 matched cells")
    return [Case(pi, h, f, r) for pi, (h, f), r in product(priors, signals, returns)]


def _slist(values):
    return "|".join(map(str, values))


def _paired(d, b):
    # Both sets are nonempty: NN/XX is always discretionary, and each
    # type can independently take a weak best response to the binding rule.
    left, right = ({w.delivery_mass for w in rows} for rows in (d, b))
    return dict(delivery_support_equal=int(left == right),
                binding_all_strictly_higher=int(min(right) > max(left)),
                binding_all_strictly_lower=int(max(right) < min(left)),
                binding_max_higher=int(max(right) > max(left)),
                binding_min_higher=int(min(right) > min(left)),
                binding_some_higher=int(max(right) > min(left)),
                binding_some_lower=int(min(right) < max(left)))


def _institution(case_row, label, rows):
    delivered = sorted({w.delivery_mass for w in rows})
    payoffs = [w.receiver_cash for w in rows]
    case_row.update({
        f"{label}_witnesses": len(rows),
        f"{label}_support": _slist(f"{w.type_map}/{w.receiver}" for w in rows),
        f"{label}_delivery_mass_support": _slist(delivered),
        f"{label}_delivery_mass_min": str(delivered[0]),
        f"{label}_delivery_mass_max": str(delivered[-1]),
        f"{label}_receiver_cash_min": str(min(payoffs)),
        f"{label}_receiver_cash_max": str(max(payoffs)),
        f"{label}_any_receiver_loss": int(min(payoffs) < 0),
        f"{label}_all_receiver_loss": int(max(payoffs) < 0),
        f"{label}_any_receiver_gain": int(max(payoffs) > 0),
    })


def _candidate(case_id, w):
    return dict(case_id=case_id, institution=w.institution, type_map=w.type_map, receiver=w.receiver,
                supported=int(w.supported), m_best=int(w.actor_best[0]), p_best=int(w.actor_best[1]),
                m_tie=int(w.actor_margin[0] == 0), p_tie=int(w.actor_margin[1] == 0),
                m_utility_d_minus_n=str(w.actor_margin[0]), p_utility_d_minus_n=str(w.actor_margin[1]),
                m_actor_cash=str(w.actor_cash[0]), p_actor_cash=str(w.actor_cash[1]),
                m_actor_utility=str(w.actor_utility[0]), p_actor_utility=str(w.actor_utility[1]),
                positive_if_renew=str(w.receiver_if_renew[0]), negative_if_renew=str(w.receiver_if_renew[1]),
                receiver_cash=str(w.receiver_cash), delivery_mass=str(w.delivery_mass), renewal_mass=str(w.renewal_mass))


def build(config):
    cases, belief_rows, candidate_rows = [], [], []
    map_counts = {i: Counter({a: 0 for a in TYPE_MAPS}) for i in INSTITUTIONS}
    pair_keys = ()
    benchmark = []
    for case_id, case in enumerate(validate(config), 1):
        info = "positive" if case.hit > case.false_alarm else "reverse" if case.hit < case.false_alarm else "equal"
        row = dict(case_id=case_id, prior_p=str(case.prior_p), hit=str(case.hit), false_alarm=str(case.false_alarm),
                   renewal_return=str(case.renewal_return), evidence=info)
        support = {}
        for actions in TYPE_MAPS:
            for signal, b in zip(SIGNALS, beliefs(case, actions)):
                belief_rows.append(dict(case_id=case_id, type_map=actions, signal=signal, joint_d=str(b.joint_d),
                                        joint_n=str(b.joint_n), signal_mass=str(b.signal_mass),
                                        posterior_d=str(b.posterior_d), if_renew=str(b.if_renew),
                                        discretionary_choices="".join(b.credible)))
        for i in INSTITUTIONS:
            all_rows = candidates(case, i)
            valid = support[i] = [w for w in all_rows if w.supported]
            map_counts[i].update({w.type_map for w in valid})
            candidate_rows.extend(_candidate(case_id, w) for w in all_rows)
            _institution(row, i, valid)
        paired = _paired(support[DISCRETION], support[BINDING])
        row.update(paired)
        pair_keys = tuple(paired)
        cases.append(row)
        if (row["prior_p"], row["hit"], row["false_alarm"]) == ("1/2", "3/4", "1/4"):
            benchmark.append({
                "renewal_return": row["renewal_return"],
                **{i: [{"type_map": w.type_map, "receiver": w.receiver, "receiver_cash": str(w.receiver_cash)}
                       for w in support[i]] for i in INSTITUTIONS},
            })

    def compare(rows):
        return {"physical_cells": len(rows), **{key: sum(r[key] for r in rows) for key in pair_keys}}
    summary = {
        "status": "ok",
        "model": "noisy_reputation_v1",
        "physical_cells": len(cases), "institution_cells": 2 * len(cases),
        "belief_signal_rows": len(belief_rows), "candidate_policy_rows": len(candidate_rows),
        "primitive_payoffs": {
            "liquid_budget_both_types": "1", "delivery_cost": "1", "delivery_values_m_p": ["0", "3/4"],
            "receiver_if_renew_given_d_n": ["1", "-1"], "receiver_if_decline": "0",
        },
        "institutions": {i: {"supported_witnesses": sum(r[f"{i}_witnesses"] for r in cases),
                              "cells_with_support_by_type_map": dict(map_counts[i]),
                              **{k: sum(r[f"{i}_{k}"] for r in cases)
                                 for k in ("any_receiver_loss", "all_receiver_loss", "any_receiver_gain")}}
                         for i in INSTITUTIONS},
        "paired_delivery_comparisons": {"all": compare(cases), **{key: compare([r for r in cases if r["evidence"] == key])
                                                                  for key in ("positive", "equal", "reverse")}},
        "benchmark_prior_half_hit_three_quarters_false_alarm_one_quarter": benchmark,
        "scope": [
            "Type maps are ordered material,purpose. Receiver policies are ordered +,−; R renews and X declines.",
            "Both signals have positive probability on every pure map; public history is signal followed by its policy response, not the latent actor action or objective. Belief rows give their underlying joint masses.",
            "Only credible discretionary rules are listed; the separately imposed RX rule is listed even if its positive-signal renewal is unprofitable. Candidate rows include unsupported actor deviations.",
            "Actor cash and utility are expected per type under the map; utility adds private delivery value, not cash. Receiver cash is unconditional under the candidate rule; if-renew values are conditional on signal.",
            "All pure witnesses and exact ties are retained, no equilibrium weights, mixed-strategy analysis, or assumption that the receiver voluntarily commits.",
            "Delivery comparisons concern ranges and support under assumed primitives, not causal estimates, adoption, welfare or empirical/evolutionary findings.",
        ],
    }
    return summary, {"cases": cases, "beliefs": belief_rows, "candidates": candidate_rows}


def _svg(summary):
    counts = summary["paired_delivery_comparisons"]["all"]
    total = max(1, counts["physical_cells"])
    inst = summary["institutions"]
    values = (
        ("Discretion can support both types delivering", inst[DISCRETION]["cells_with_support_by_type_map"]["DD"], "#34548a"),
        ("Binding rule can support both types delivering", inst[BINDING]["cells_with_support_by_type_map"]["DD"], "#1a7785"),
        ("Every binding outcome delivers strictly more", counts["binding_all_strictly_higher"], "#655591"),
        ("Some binding outcome pays the receiver less than zero", inst[BINDING]["any_receiver_loss"], "#a14c26"),
    )
    lines = [
        '<svg xmlns="http://www.w3.org/2000/svg" width="900" height="300" viewBox="0 0 900 300">',
        '<rect width="900" height="300" fill="#ffffff"/>',
        '<g font-family="sans-serif" fill="#16293a">',
        '<text x="24" y="34" font-size="21" font-weight="bold">Noisy evidence: discretion versus a binding renewal rule</text>',
        f'<text x="24" y="59" font-size="13">Pure support across {counts["physical_cells"]} matched settings; grid counts, not probabilities</text>',
    ]
    for j, (name, count, color) in enumerate(values):
        y = 90 + 45*j
        lines += [f'<text x="24" y="{y+16}" font-size="14">{name}</text>',
                  f'<rect x="435" y="{y}" width="390" height="21" rx="3" fill="#e8eef2"/>',
                  f'<rect x="435" y="{y}" width="{390*count/total:.2f}" height="21" rx="3" fill="{color}"/>',
                  f'<text x="840" y="{y+16}" font-size="15" font-weight="bold">{count}</text>']
    return "\n".join([*lines, "</g></svg>"]) + "\n"


def run_reputation(config_path, output):
    config, raw = load_config(config_path)
    summary, tables = build(config)
    summary["provenance"] = provenance(raw)
    artifacts = {name: body.encode() for key, data in tables.items() for name, body in _csv_parts(key, data).items()}
    artifacts["support.svg"] = _svg(summary).encode()
    if any(len(body) > SHARD_BYTES for body in artifacts.values()):
        raise ValueError("reputation artifact exceeds shard limit")
    summary["artifacts"] = {name: {"bytes": len(body), "sha256": hashlib.sha256(body).hexdigest()}
                            for name, body in artifacts.items()}
    output.mkdir(parents=True, exist_ok=True)
    for name in sorted(artifacts):
        (output / name).write_bytes(artifacts[name])
    write_json(output / "summary.json", summary)
    return summary
