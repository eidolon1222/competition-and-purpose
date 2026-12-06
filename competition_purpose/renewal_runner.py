"""Deterministic receipts for the paired voluntary renewal grid."""

from __future__ import annotations

from collections import Counter
import csv
import hashlib
from fractions import Fraction
from io import StringIO
from itertools import product

from .renewal import Schedule, public_support, solve, support_relation
from .runner import load_config, provenance, require_keys, write_json
from .selection import rational

SHARD_BYTES = 90_000
MODEL = "voluntary_renewal_v1"


def validate(config):
    require_keys(config, {"schema_version", "delivery_cost", "material_delivery_value", "purpose_delivery_value",
                          "budgets", "renewal_returns", "partner_surpluses"}, {"description"})
    if type(config["schema_version"]) is not int or config["schema_version"] != 1:
        raise ValueError("schema_version must be the integer 1")
    if "description" in config and type(config["description"]) is not str:
        raise ValueError("description must be a string")
    cost, material, purpose = (rational(config[key], key) for key in
                                ("delivery_cost", "material_delivery_value", "purpose_delivery_value"))
    if cost <= 0 or material != 0 or purpose <= 0:
        raise ValueError("require positive delivery cost, material value zero, purpose value positive")

    def grid(name):
        values = config[name]
        if type(values) is not list or not values:
            raise ValueError(f"{name} must be a nonempty array")
        exact = [rational(v, name) for v in values]
        if len(set(exact)) != len(exact):
            raise ValueError(f"{name} contains duplicate exact values")
        return exact

    budgets, returns, surpluses = map(grid, ("budgets", "renewal_returns", "partner_surpluses"))
    if min(budgets) < 0:
        raise ValueError("budgets must be nonnegative")
    if len(budgets) * len(returns)**2 * len(surpluses)**2 > 2_000:
        raise ValueError("renewal exceeds 2000 paired cells")
    return cost, material, purpose, budgets, returns, surpluses


def _csv_parts(label, rows):
    buffer = StringIO()
    writer = csv.DictWriter(buffer, list(rows[0]), lineterminator="\n")
    writer.writeheader()
    header = buffer.getvalue()
    size = len(header.encode())
    lines, parts = [header], {}
    for row in rows:
        buffer.seek(0)
        buffer.truncate()
        writer.writerow(row)
        line = buffer.getvalue()
        width = len(line.encode())
        if width + len(header.encode()) > SHARD_BYTES:
            raise ValueError("individual renewal CSV row exceeds shard limit")
        if size + width > SHARD_BYTES:
            parts[f"{label}-{len(parts) + 1:02d}.csv"] = "".join(lines)
            lines, size = [header], len(header.encode())
        lines.append(line)
        size += width
    parts[f"{label}-{len(parts) + 1:02d}.csv"] = "".join(lines)
    return parts


def _signatures(outcomes):
    return "|".join(sorted(f"{a}/{b}" for a, b, _, _ in outcomes))


def build(config):
    cost, material, purpose, budgets, returns, surpluses = validate(config)
    pairs, witnesses = [], []
    for case, (budget, s_n, s_d, r_n, r_d) in enumerate(
            product(budgets, surpluses, surpluses, returns, returns), 1):
        schedule = Schedule(budget, cost, r_n, r_d, s_n, s_d)
        m_w, p_w = solve(schedule, material), solve(schedule, purpose)
        m, p = public_support(m_w), public_support(p_w)
        affordable = "D" in schedule.histories
        common, m_only, p_only = m & p, m - p, p - m
        m_delivery = {row for row in m if row[0] == "D"}
        p_delivery = {row for row in p if row[0] == "D"}
        row = dict(pair_id=case, budget=str(budget), delivery_affordable=int(affordable),
                   partner_surplus_n=str(s_n), partner_surplus_d=str(s_d), actor_return_n=str(r_n),
                   actor_return_d=str(r_d), material_support=_signatures(m), purpose_support=_signatures(p),
                   common_support=_signatures(common), material_only_support=_signatures(m_only),
                   purpose_only_support=_signatures(p_only), relation=support_relation(m, p),
                   material_can_deliver=int(bool(m_delivery)), purpose_can_deliver=int(bool(p_delivery)),
                   material_must_deliver=int(m_delivery == m), purpose_must_deliver=int(p_delivery == p),
                   both_can_deliver=int(bool(m_delivery and p_delivery)),
                   both_must_deliver=int(m_delivery == m and p_delivery == p),
                   both_can_deliver_and_renew=int(any(a == "D" and b == "R" for a, b, *_ in common)),
                   delivery_diagnostic_of_purpose=int(bool(p_delivery) and not m_delivery))
        pairs.append(row)
        for label, rows in (("M", m_w), ("P", p_w)):
            for witness in rows:
                receipt = witness.outcome
                witnesses.append(dict(pair_id=case, objective=label, after_n=witness.policy[0],
                                      after_d=witness.policy[1] if affordable else "",
                                      d_minus_n="" if witness.margin_d_over_n is None else str(witness.margin_d_over_n),
                                      action=receipt.action, response=receipt.response,
                                      actor_cash=str(receipt.actor_cash), partner_cash=str(receipt.partner_cash),
                                      actor_utility=str(receipt.actor_utility)))
    flags = ("material_can_deliver", "purpose_can_deliver", "material_must_deliver", "purpose_must_deliver",
             "both_can_deliver", "both_must_deliver", "both_can_deliver_and_renew",
             "delivery_diagnostic_of_purpose")

    def counts(rows):
        return {"pairs": len(rows), "support_relations": dict(Counter(r["relation"] for r in rows)),
                "any_diagnostic_public_outcome": sum(bool(r["material_only_support"] or r["purpose_only_support"])
                                                      for r in rows),
                **{f: sum(r[f] for r in rows) for f in flags}}
    # Record the locked benchmark if the requested grid contains its controls.
    benchmark = []
    for row in pairs:
        if (row["delivery_affordable"] and Fraction(row["budget"]) == cost
                and row["partner_surplus_n"] == "-1" and row["partner_surplus_d"] == "1"
                and row["actor_return_n"] == "0"):
            benchmark.append({
                "actor_return_d": row["actor_return_d"],
                "material_margin_d_over_n": str(Fraction(row["actor_return_d"]) - cost + material),
                "purpose_margin_d_over_n": str(Fraction(row["actor_return_d"]) - cost + purpose),
                "material_support": row["material_support"], "purpose_support": row["purpose_support"],
            })
    summary = {
        "status": "ok", "model": MODEL, "paired_objective_comparisons": len(pairs),
        "labeled_cells": 2 * len(pairs), "credible_pure_witnesses": len(witnesses),
        "distinct_typed_public_outcomes": len({
            (w["pair_id"], w["objective"], w["action"], w["response"], w["actor_cash"], w["partner_cash"])
            for w in witnesses
        }),
        "fixed_renew_only_after_delivery": {
            "selection": "Budget equals cost; s_N=-1, s_D=1, r_N=0. Only configured rows are shown.",
            "material_break_even_actor_return_d": str(cost - material),
            "purpose_break_even_actor_return_d": str(cost - purpose),
            "rows": benchmark,
        },
        "counts": {"all": counts(pairs), "affordable": counts([r for r in pairs if r["delivery_affordable"]]),
                   "unaffordable": counts([r for r in pairs if not r["delivery_affordable"]])},
        "scope": [
            "All pure credible policies and utility-best initial actions, including exact ties; no equilibrium weights or mixed analysis.",
            "Public support compares action, partner response and both material cash increments. At fixed parameters, the public action/response uniquely determines both cash increments.",
            "Must means delivery in all retained pure witnesses. Diagnostic means possible for one objective and impossible for the other, conditional on known common model inputs.",
            "After-D blank means infeasible history; margin blank is undefined, not an indifference.",
            "Perfect observation and history-dependent partner returns are model inputs, not evidence about real reputations, market selection, or type frequencies."
        ],
    }
    return summary, pairs, witnesses


def _svg(summary):
    counts = summary["counts"]["affordable"]
    total = max(1, counts["pairs"])
    lines = [
        '<svg xmlns="http://www.w3.org/2000/svg" width="780" height="300" viewBox="0 0 780 300">',
        '<rect width="780" height="300" fill="#ffffff"/>',
        '<g font-family="sans-serif" fill="#16293a">',
        '<text x="24" y="34" font-size="21" font-weight="bold">Observable delivery can be shared or diagnostic</text>',
        f'<text x="24" y="59" font-size="13">Pure support across {counts["pairs"]} affordable paired settings; grid counts, not probabilities</text>',
    ]
    for i, (name, key, color) in enumerate((
        ("Both objectives can deliver", "both_can_deliver", "#1a7785"),
        ("Both objectives must deliver", "both_must_deliver", "#34548a"),
        ("Delivery diagnostic of purpose", "delivery_diagnostic_of_purpose", "#a14c26"),
        ("Any public outcome diagnostic", "any_diagnostic_public_outcome", "#655591"),
    )):
        y = 90 + 45*i
        count = counts[key]
        width = 365*count/total
        lines += [f'<text x="24" y="{y+16}" font-size="14">{name}</text>',
                  f'<rect x="320" y="{y}" width="365" height="21" rx="3" fill="#e8eef2"/>',
                  f'<rect x="320" y="{y}" width="{width:.2f}" height="21" rx="3" fill="{color}"/>',
                  f'<text x="700" y="{y+16}" font-size="15" font-weight="bold">{count}</text>']
    lines += ['</g></svg>']
    return "\n".join(lines) + "\n"


def run_renewal(config_path, output):
    config, raw = load_config(config_path)
    summary, pairs, witnesses = build(config)
    summary["provenance"] = provenance(raw)
    artifacts = {**_csv_parts("pairs", pairs), **_csv_parts("witnesses", witnesses), "support.svg": _svg(summary)}
    summary["artifacts"] = {
        name: {"bytes": len(body.encode()), "sha256": hashlib.sha256(body.encode()).hexdigest()}
        for name, body in artifacts.items()
    }
    if max((len(data.encode()) for data in artifacts.values()), default=0) > SHARD_BYTES:
        raise ValueError("renewal artifact exceeds shard limit")
    output.mkdir(parents=True, exist_ok=True)
    for name in sorted(artifacts):
        (output / name).write_bytes(artifacts[name].encode())
    write_json(output / "summary.json", summary)
    return summary
