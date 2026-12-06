"""Deterministic CP-ID01 compatibility queries and designed counterexamples.

Run with ``python -m competition_purpose.identification_runner --config
configs/objective_identification.json --output results/identification``.
Only exact input and standard-library arithmetic are used for identification.
Partner policies are deterministic and pure; randomized continuations and
inverse expected utility under mixed policies are outside this analysis.
"""

from __future__ import annotations

import argparse
from collections import Counter
import csv
from dataclasses import dataclass
from fractions import Fraction
import hashlib
from html import escape
from io import StringIO
from itertools import product
import json
from pathlib import Path

from .identification import (
    Compatibility, Interval, NONNEGATIVE, ValueSet, compatibility, contains,
    credible_policies, exact, format_values, independent_contexts, intersection,
    policy_for_ties, shared_contexts, union, values_json,
)
from .renewal import Schedule
from .runner import load_config, provenance, require_keys

MODEL = "identification_v1"
MAX_PAIRS = 2_000
MAX_CONFIG_BYTES = 200_000
SHARD_BYTES = 90_000
SIGNATURES = (("N", "X"), ("N", "R"), ("D", "X"), ("D", "R"))
SCHEDULE_FIELDS = {"budget", "cost", "return_n", "return_d", "surplus_n", "surplus_d"}


@dataclass(frozen=True)
class Observation:
    schedule: Schedule
    action: str
    response: str | None


def _object(value, required, optional=(), name="object"):
    if type(value) is not dict or any(type(key) is not str for key in value):
        raise ValueError(f"{name} must be an object")
    require_keys(value, set(required), set(optional))


def _exact_tree(value):
    if isinstance(value, (float, bool)):
        raise ValueError("configuration requires exact inputs; floats and booleans are not accepted")
    if isinstance(value, dict):
        for item in value.values():
            _exact_tree(item)
    elif isinstance(value, list):
        for item in value:
            _exact_tree(item)


def _grid(values, name, maximum=MAX_PAIRS):
    if type(values) is not list or not 1 <= len(values) <= maximum:
        raise ValueError(f"{name} must contain 1 to {maximum} exact values")
    parsed = tuple(exact(v, name) for v in values)
    if len(set(parsed)) != len(parsed):
        raise ValueError(f"{name} contains duplicate exact values")
    return parsed


def _observation(value):
    _object(value, {"schedule", "action", "response"}, name="observation")
    _object(value["schedule"], SCHEDULE_FIELDS, name="observation schedule")
    schedule = Schedule(**{name: exact(item, name) for name, item in value["schedule"].items()})
    if value["action"] not in ("N", "D") or value["response"] not in (None, "X", "R"):
        raise ValueError("observation requires action N/D and response X/R/null")
    return Observation(schedule, value["action"], value["response"])


def _two_observations(values):
    if type(values) is not list or len(values) != 2:
        raise ValueError("each declared sequence must contain exactly two observations")
    return tuple(_observation(value) for value in values)


def _conventions(value, names):
    _object(value, names, name="institutional hypotheses")
    parsed = {}
    for label in sorted(value):
        item = value[label]
        _object(item, {"after_n", "after_d"}, name="tie convention")
        if item["after_n"] not in ("X", "R") or item["after_d"] not in ("X", "R"):
            raise ValueError("tie conventions must specify X or R at each history")
        parsed[label] = (item["after_n"], item["after_d"])
    return parsed


def validate(config):
    """Validate complete input and finite-work bounds before any file writes."""
    _object(config, {"schema_version", "model", "description", "assumptions", "grid", "fixtures"})
    _exact_tree(config)
    if type(config["schema_version"]) is not int or config["schema_version"] != 1:
        raise ValueError("schema_version must be the integer 1")
    if config["model"] != MODEL or type(config["description"]) is not str:
        raise ValueError(f"model must be {MODEL} and description must be a string")
    if (type(config["assumptions"]) is not list or not 1 <= len(config["assumptions"]) <= 50
            or any(type(item) is not str or not item for item in config["assumptions"])):
        raise ValueError("assumptions must contain 1 to 50 nonempty strings")
    grid = config["grid"]
    _object(grid, {"delivery_cost", "material_delivery_value", "purpose_delivery_value",
                   "budgets", "renewal_returns", "partner_surpluses"}, name="grid")
    cost, material, purpose = (exact(grid[key], key) for key in
                               ("delivery_cost", "material_delivery_value", "purpose_delivery_value"))
    if cost <= 0 or material != 0 or purpose <= 0:
        raise ValueError("require positive cost, material value zero and purpose value positive")
    budgets, returns, surpluses = (_grid(grid[key], key) for key in
                                  ("budgets", "renewal_returns", "partner_surpluses"))
    if min(budgets) < 0:
        raise ValueError("budgets must be nonnegative")
    if len(budgets) * len(returns)**2 * len(surpluses)**2 > MAX_PAIRS:
        raise ValueError(f"identification grid exceeds {MAX_PAIRS} paired primitives")
    fixture = config["fixtures"]
    _object(fixture, {"conditional_return_controls", "repeat_count", "repeat_observation", "intervention",
                      "off_path", "public_information", "persistent_hypotheses", "all_tie_conventions",
                      "contexts", "inconsistent_contexts", "assumed_cost_contexts", "corrected_cost_contexts",
                      "corrected_value"}, name="fixtures")
    parsed = {"conditional_return_controls": _grid(fixture["conditional_return_controls"], "controls", 100)}
    if type(fixture["repeat_count"]) is not int or not 1 <= fixture["repeat_count"] <= 100:
        raise ValueError("repeat_count must be an integer from 1 to 100")
    parsed["repeat_count"] = fixture["repeat_count"]
    for key in ("repeat_observation", "public_information"):
        parsed[key] = _observation(fixture[key])
    for key in ("intervention", "contexts", "inconsistent_contexts", "assumed_cost_contexts", "corrected_cost_contexts"):
        parsed[key] = _two_observations(fixture[key])
    _object(fixture["off_path"], {"observation", "complete_policy"}, name="off_path")
    observation = _observation(fixture["off_path"]["observation"])
    policy = fixture["off_path"]["complete_policy"]
    if type(policy) is not list or tuple(policy) not in credible_policies(observation.schedule):
        raise ValueError("off_path complete_policy must specify a complete credible policy")
    parsed["off_path"] = (observation, tuple(policy))
    parsed["persistent_hypotheses"] = _conventions(fixture["persistent_hypotheses"], {"A", "B"})
    parsed["all_tie_conventions"] = _conventions(fixture["all_tie_conventions"], {"XX", "XR", "RX", "RR"})
    if set(parsed["all_tie_conventions"].values()) != set(product(("X", "R"), repeat=2)):
        raise ValueError("all_tie_conventions must include all four distinct conventions")
    parsed["corrected_value"] = exact(fixture["corrected_value"], "corrected_value")
    if parsed["corrected_value"] < 0:
        raise ValueError("corrected_value must be nonnegative")
    return (cost, material, purpose, budgets, returns, surpluses), parsed


def _relation(material, purpose):
    if material == purpose:
        return "equal"
    if material < purpose:
        return "material_proper_subset"
    if purpose < material:
        return "purpose_proper_subset"
    return "partial_overlap" if material & purpose else "disjoint"


def _signatures(values):
    return "|".join(f"{a}/{r}" for a, r in sorted(values))


def _observation_json(observation):
    return {"schedule": {field: str(getattr(observation.schedule, field)) for field in sorted(SCHEDULE_FIELDS)},
            "action": observation.action, "response": observation.response}


def _result(observation, *, policy=None, action_only=False):
    return compatibility(observation.schedule, observation.action,
                         None if action_only else observation.response, policy=policy)


def _result_json(result: Compatibility):
    return {"values": values_json(result.values), "notation": format_values(result.values),
            "status": result.status, "witnesses": [
                {"policy": list(w.policy), "delta": None if w.delta is None else str(w.delta),
                 "values": values_json(w.values), "action": w.action, "response": w.response,
                 "actor_cash": str(w.actor_cash), "partner_cash": str(w.partner_cash)}
                for w in result.witnesses]}


def _sequence(observations):
    cumulative = NONNEGATIVE
    rows = []
    for observation in observations:
        result = _result(observation)
        cumulative = intersection(cumulative, result.values)
        rows.append({"observation": _observation_json(observation), "context": _result_json(result),
                     "cumulative_values": values_json(cumulative), "cumulative_notation": format_values(cumulative)})
    return {"observations": rows, "final": values_json(cumulative), "final_notation": format_values(cumulative)}


def _joint(observations, conventions):
    contexts, details = [], []
    for observation in observations:
        values, policies = {}, {}
        for label, responses in conventions.items():
            policy = policy_for_ties(observation.schedule, *responses)
            result = _result(observation, policy=policy)
            values[label] = result.values
            policies[label] = {"policy": list(policy), **_result_json(result)}
        contexts.append(values)
        details.append({"observation": _observation_json(observation), "hypotheses": policies,
                        "union": values_json(union(*values.values()))})
    independent, shared = independent_contexts(contexts), shared_contexts(contexts)
    return {
        "conventions": {label: {"after_n": responses[0], "after_d": responses[1]}
                        for label, responses in conventions.items()},
        "contexts": details,
        "per_hypothesis_joint": {label: values_json(intersection(*(c[label] for c in contexts)))
                                 for label in conventions},
        "independent": values_json(independent), "independent_notation": format_values(independent),
        "shared": values_json(shared), "shared_notation": format_values(shared),
        "shared_subset_of_independent": intersection(shared, independent) == shared,
    }


def _from_json(values) -> ValueSet:
    return tuple(Interval(item["lower"], item["upper"]) for item in values)


def _examples(fixture, material, purpose):
    controls = []
    for renewal_return in fixture["conditional_return_controls"]:
        schedule = Schedule(1, 1, 0, renewal_return, -1, 1)
        n, d = compatibility(schedule, "N", "X"), compatibility(schedule, "D", "R")
        supports = {}
        for label, value in (("M", material), ("P", purpose)):
            supports[label] = _signatures({signature for signature, result in ((('N', 'X'), n), (('D', 'R'), d))
                                          if contains(result.values, value)})
        controls.append({"return_d": str(renewal_return), "budget": "1", "cost": "1",
                         "n_values": values_json(n.values), "d_values": values_json(d.values),
                         "material_support": supports["M"], "purpose_support": supports["P"],
                         "material_tie": len(supports["M"].split("|")) == 2,
                         "purpose_tie": len(supports["P"].split("|")) == 2})
    repetition = _sequence((fixture["repeat_observation"],) * fixture["repeat_count"])
    intervention = _sequence(fixture["intervention"])
    observation, policy = fixture["off_path"]
    off_path = {"observation": _observation_json(observation),
                "observed_response_only": _result_json(_result(observation)),
                "complete_policy": list(policy), "conditioned_on_complete_policy": _result_json(_result(observation, policy=policy))}
    observation = fixture["public_information"]
    public = {"observation": _observation_json(observation), "action_only": _result_json(_result(observation, action_only=True)),
              "action_and_response": _result_json(_result(observation)),
              "by_response": {response: _result_json(compatibility(observation.schedule, observation.action, response))
                              for response in ("X", "R")}}
    public["action_only_equals_response_union"] = (
        _from_json(public["action_only"]["values"]) == union(*(_from_json(r["values"]) for r in public["by_response"].values())))
    restricted = _joint(fixture["contexts"], fixture["persistent_hypotheses"])
    restricted["scope"] = "Only the explicitly declared A/B joint hypotheses are admissible."
    sensitivity = _joint(fixture["contexts"], fixture["all_tie_conventions"])
    sensitivity["scope"] = "Sensitivity allowing every persistent deterministic tie convention; strict incentives still override ties."
    inconsistency = _joint(fixture["inconsistent_contexts"], fixture["persistent_hypotheses"])
    assumed = _sequence(fixture["assumed_cost_contexts"])
    corrected = _sequence(fixture["corrected_cost_contexts"])
    actual_value = fixture["corrected_value"]
    cost_control = {"assumed_costs": assumed, "corrected_costs": corrected, "stable_value": str(actual_value),
                    "stable_value_compatible_with_corrected_costs": contains(_from_json(corrected["final"]), actual_value),
                    "stable_value_compatible_with_assumed_costs": contains(_from_json(assumed["final"]), actual_value),
                    "interpretation": "An empty set rejects this joint model of stable values and inputs; it does not identify which assumption failed."}
    return {"conditional_renewal": controls, "repetition": repetition, "intervention": intervention,
            "off_path": off_path, "public_information": public, "restricted_hypotheses": restricted,
            "all_four_conventions": sensitivity, "joint_inconsistency": inconsistency, "misstated_cost": cost_control}


def _example_rows(examples):
    rows = []

    def add(family, case, values):
        rows.append({"family": family, "case": case, "compatible_values": format_values(_from_json(values)),
                     "exact_intervals_json": json.dumps(values, separators=(",", ":"))})

    for control in examples["conditional_renewal"]:
        for action in ("N", "D"):
            add("conditional_renewal", f"r={control['return_d']}; action={action}", control[f"{action.lower()}_values"])
    for family in ("repetition", "intervention"):
        for index, row in enumerate(examples[family]["observations"], 1):
            add(family, f"after observation {index}", row["cumulative_values"])
    for case in ("observed_response_only", "conditioned_on_complete_policy"):
        add("off_path", case, examples["off_path"][case]["values"])
    for case in ("action_only", "action_and_response"):
        add("public_information", case, examples["public_information"][case]["values"])
    for family in ("restricted_hypotheses", "all_four_conventions", "joint_inconsistency"):
        for case in ("independent", "shared"):
            add(family, case, examples[family][case])
        for label, values in examples[family]["per_hypothesis_joint"].items():
            add(family, f"persistent hypothesis {label}", values)
    for case in ("assumed_costs", "corrected_costs"):
        add("misstated_cost", case, examples["misstated_cost"][case]["final"])
    return rows


def _analytical_targets(summary):
    checks = []

    def check(name, computed, expected):
        checks.append({"name": name, "computed": computed, "expected": expected, "matched": computed == expected})

    check("paired primitives", summary["paired_primitives"], 450)
    check("typed games", summary["typed_games"], 900)
    check("declared type values", summary["type_values"], {"M": "0", "P": "3/4"})
    check("all four public signatures", summary["compatibility_queries"], 1800)
    for category, expected in (("affordable", 225), ("unaffordable", 225)):
        check(f"{category} pairs", summary["counts"][category]["pairs"], expected)
    for key, expected in (("identical_supports", 159), ("overlapping_nonidentical_supports", 56), ("disjoint_supports", 10)):
        check(f"affordable {key}", summary["counts"]["affordable"][key], expected)
    examples = summary["examples"]
    check("conditional-control returns", [row["return_d"] for row in examples["conditional_renewal"]],
          ["0", "1/4", "1/2", "1", "3/2"])
    check("conditional-control material supports", [row["material_support"] for row in examples["conditional_renewal"]],
          ["N/X", "N/X", "N/X", "D/R|N/X", "D/R"])
    check("conditional-control purpose supports", [row["purpose_support"] for row in examples["conditional_renewal"]],
          ["N/X", "D/R|N/X", "D/R", "D/R", "D/R"])
    check("corrected-cost witness value", examples["misstated_cost"]["stable_value"], "2/5")
    targets = (
        ("repetition", examples["repetition"]["final_notation"], "[0,inf)"),
        ("intervention first", examples["intervention"]["observations"][0]["cumulative_notation"], "[7/10,inf)"),
        ("intervention final", examples["intervention"]["final_notation"], "[7/10,4/5]"),
        ("unknown off-path response", examples["off_path"]["observed_response_only"]["notation"], "[1/4,inf)"),
        ("known complete R/R policy", examples["off_path"]["conditioned_on_complete_policy"]["notation"], "[1,inf)"),
        ("action-only observation", examples["public_information"]["action_only"]["notation"], "[1/4,inf)"),
        ("public D/X observation", examples["public_information"]["action_and_response"]["notation"], "[1,inf)"),
        ("A/B independent", examples["restricted_hypotheses"]["independent_notation"], "[1/4,5/4]"),
        ("A/B persistent", examples["restricted_hypotheses"]["shared_notation"], "[1/4,1/2] U [1,5/4]"),
        ("all four persistent", examples["all_four_conventions"]["shared_notation"], "[1/4,5/4]"),
        ("joint inconsistency independent", examples["joint_inconsistency"]["independent_notation"], "[1/4,3/4]"),
        ("joint inconsistency persistent", examples["joint_inconsistency"]["shared_notation"], "empty"),
        ("assumed costs", examples["misstated_cost"]["assumed_costs"]["final_notation"], "empty"),
        ("corrected costs", examples["misstated_cost"]["corrected_costs"]["final_notation"], "[1/4,1/2]"),
        ("stable value 2/5 with corrected costs", examples["misstated_cost"]["stable_value_compatible_with_corrected_costs"], True),
    )
    for name, actual, expected in targets:
        check(name, actual, expected)
    # These are fixed design targets.  A different valid config can disagree;
    # report that fact instead of modifying computed sets to fit expectations.
    return {"all_matched": all(item["matched"] for item in checks), "checks": checks}


def build(config):
    """Return summary, pair rows, four-signature query rows, policy rows."""
    (cost, material, purpose, budgets, returns, surpluses), fixture = validate(config)
    pairs, queries, witnesses = [], [], []
    for case, (budget, s_n, s_d, r_n, r_d) in enumerate(product(budgets, surpluses, surpluses, returns, returns), 1):
        schedule = Schedule(budget, cost, r_n, r_d, s_n, s_d)
        affordable = budget >= cost
        results = {signature: compatibility(schedule, *signature) for signature in SIGNATURES}
        m = frozenset(signature for signature, result in results.items() if contains(result.values, material))
        p = frozenset(signature for signature, result in results.items() if contains(result.values, purpose))
        m_d, p_d = {sig for sig in m if sig[0] == "D"}, {sig for sig in p if sig[0] == "D"}
        pairs.append({"pair_id": case, "budget": str(budget), "cost": str(cost), "delivery_affordable": int(affordable),
                      "partner_surplus_n": str(s_n), "partner_surplus_d": str(s_d),
                      "actor_return_n": str(r_n), "actor_return_d": str(r_d),
                      "material_support": _signatures(m), "purpose_support": _signatures(p),
                      "common_support": _signatures(m & p), "material_only_support": _signatures(m - p),
                      "purpose_only_support": _signatures(p - m), "relation": _relation(m, p),
                      "material_can_deliver": int(bool(m_d)), "purpose_can_deliver": int(bool(p_d)),
                      "material_must_deliver": int(m_d == m), "purpose_must_deliver": int(p_d == p)})
        for (action, response), result in results.items():
            query_id = f"{case}:{action}{response}"
            queries.append({"query_id": query_id, "pair_id": case, "action": action, "response": response,
                            "delivery_affordable": int(affordable), "status": result.status,
                            "compatible_values": format_values(result.values), "interval_count": len(result.values),
                            "material_compatible": int(contains(result.values, material)),
                            "purpose_compatible": int(contains(result.values, purpose)),
                            "observation_matching_policies": len(result.witnesses),
                            "policies_with_nonempty_values": sum(bool(w.values) for w in result.witnesses)})
            for index, witness in enumerate(result.witnesses, 1):
                witnesses.append({"query_id": query_id, "pair_id": case, "witness_id": index,
                                  "action": action, "response": response, "after_n": witness.policy[0],
                                  "after_d": witness.policy[1] if affordable else "",
                                  "delta_material_d_over_n": "" if witness.delta is None else str(witness.delta),
                                  "actor_cash": str(witness.actor_cash), "partner_cash": str(witness.partner_cash),
                                  "compatible_values": format_values(witness.values),
                                  "status": "compatible" if witness.values else "no_nonnegative_value",
                                  "material_compatible": int(contains(witness.values, material)),
                                  "purpose_compatible": int(contains(witness.values, purpose))})

    def counts(rows):
        relations = Counter(row["relation"] for row in rows)
        return {"pairs": len(rows), "support_relations": dict(sorted(relations.items())),
                "identical_supports": relations["equal"], "disjoint_supports": relations["disjoint"],
                "overlapping_nonidentical_supports": len(rows) - relations["equal"] - relations["disjoint"]}

    summary = {"model": MODEL, "status": "ok", "description": config["description"], "assumptions": config["assumptions"],
               "paired_primitives": len(pairs), "typed_games": 2 * len(pairs), "compatibility_queries": len(queries),
               "type_values": {"M": str(material), "P": str(purpose)},
               "observation_matching_policy_rows": len(witnesses),
               "query_status_counts": dict(sorted(Counter(q["status"] for q in queries).items())),
               "counts": {"all": counts(pairs), "affordable": counts([r for r in pairs if r["delivery_affordable"]]),
                          "unaffordable": counts([r for r in pairs if not r["delivery_affordable"]])},
               "examples": _examples(fixture, material, purpose),
               "categories": {
                   "compatible": "At least one nonnegative value and credible pure observation-matching policy exist.",
                   "infeasible_action": "The observed D is outside the affordable menu; no preference value repairs it.",
                   "incredible_response": "No credible pure policy has this observed partner response (under any supplied policy restriction).",
                   "no_nonnegative_value": "A credible pure observation-matching policy exists but no v>=0 makes the actor action optimal.",
                   "invalid_input": "Malformed, inexact or excessive-work input raises ValueError before artifacts are written."},
               "scope": [
                   "Queries include all four action/response signatures per primitive and are not observed empirical data.",
                   "Only deterministic/pure partner policies are enumerated; randomized policies and inverse expected utility from their realized responses are outside scope.",
                   "Actor and partner cash are fixed by a signature within a primitive, so signature support comparisons match full public receipt support.",
                   "Witness policies retain off-path decisions only at feasible histories; a blank D response or delta is undefined, not a tie.",
                   "Closed endpoints preserve weak optimality and exact ties. Null upper endpoints denote infinity, never a large cutoff.",
                   "No equilibrium weights, population selection, noisy observation, learned motives or claim of empirical identification is introduced.",
                   f"The finite type values {material} and {purpose} check a paired benchmark; exact inequalities, not those two probes, determine whole compatibility sets."]}
    summary["analytical_targets"] = _analytical_targets(summary)
    if not summary["analytical_targets"]["all_matched"]:
        summary["status"] = "analytical_target_mismatch"
    return summary, pairs, queries, witnesses


def _csv_parts(label, rows):
    if not rows:
        return {}
    buffer = StringIO()
    writer = csv.DictWriter(buffer, list(rows[0]), lineterminator="\n")
    writer.writeheader()
    header = buffer.getvalue()
    header_size = len(header.encode("utf-8"))
    lines, size, parts = [header], header_size, {}
    for row in rows:
        buffer.seek(0)
        buffer.truncate()
        writer.writerow(row)
        line = buffer.getvalue()
        width = len(line.encode("utf-8"))
        if width + header_size > SHARD_BYTES:
            raise ValueError("individual identification CSV row exceeds shard limit")
        if size + width > SHARD_BYTES:
            parts[f"{label}-{len(parts) + 1:02d}.csv"] = "".join(lines)
            lines, size = [header], header_size
        lines.append(line)
        size += width
    parts[f"{label}-{len(parts) + 1:02d}.csv"] = "".join(lines)
    return parts


def _svg(summary):
    ex = summary["examples"]
    repeated = ex["repetition"]["observations"][0]["observation"]
    off_path = ex["off_path"]["observation"]
    signature = off_path["action"] + ("" if off_path["response"] is None else f"/{off_path['response']}")
    policy_label = "/".join(ex["off_path"]["complete_policy"])
    rows = [
        (f"Repeated {repeated['action']} at return {repeated['schedule']['return_d']}", ex["repetition"]["final"], "#335b80"),
        ("Intervention: first observation", ex["intervention"]["observations"][0]["cumulative_values"], "#168475"),
        ("Intervention: both observations", ex["intervention"]["final"], "#168475"),
        (f"{signature}; off-path response unknown", ex["off_path"]["observed_response_only"]["values"], "#73559c"),
        (f"{signature}; complete {policy_label} policy known", ex["off_path"]["conditioned_on_complete_policy"]["values"], "#73559c"),
        ("A/B: context-specific rule", ex["restricted_hypotheses"]["independent"], "#b16a31"),
        ("A/B: one persistent rule", ex["restricted_hypotheses"]["shared"], "#b16a31"),
        ("All four: one persistent rule", ex["all_four_conventions"]["shared"], "#b16a31"),
        ("Control: context-specific A/B", ex["joint_inconsistency"]["independent"], "#a84f5c"),
        ("Control: one persistent A/B", ex["joint_inconsistency"]["shared"], "#a84f5c"),
        ("Cost sequence: assumed costs", ex["misstated_cost"]["assumed_costs"]["final"], "#426e7e"),
        ("Cost sequence: corrected costs", ex["misstated_cost"]["corrected_costs"]["final"], "#426e7e"),
    ]
    left, right, ymax = 330, 850, 710
    limit = max([Fraction(3, 2), *(i.upper if i.upper is not None else i.lower
                                 for _, values, _ in rows for i in _from_json(values))])
    # Floating coordinates are solely a rendering operation; every interval
    # and label above is determined by exact arithmetic.
    def x(value):
        return left + float(value / limit) * (right - left)

    parts = ['<svg xmlns="http://www.w3.org/2000/svg" width="1140" height="760" viewBox="0 0 1140 760">',
             '<rect width="1140" height="760" fill="#ffffff"/>',
             '<g font-family="sans-serif" fill="#182c3d">',
             '<text x="24" y="34" font-size="23" font-weight="bold">Which delivery preferences fit the choices?</text>',
             '<text x="24" y="61" font-size="14">Exact bounds under pure partner policies; real v &#8805; 0; closed dots include ties; arrows continue without bound.</text>']
    for k in range(7):
        value = limit * k / 6
        coordinate = x(value)
        parts.extend([f'<line x1="{coordinate:.2f}" y1="96" x2="{coordinate:.2f}" y2="{ymax - 35}" stroke="#e4e9ef"/>',
                      f'<text x="{coordinate:.2f}" y="88" font-size="12" text-anchor="middle">{value}</text>'])
    for index, (label, values, color) in enumerate(rows):
        y = 122 + index * 47
        intervals = _from_json(values)
        parts.append(f'<text x="24" y="{y + 5}" font-size="14">{escape(label)}</text>')
        if not intervals:
            parts.append(f'<text x="{left + 10}" y="{y + 5}" font-size="17" fill="{color}">&#8709; empty set</text>')
        for interval in intervals:
            start = x(interval.lower)
            end = x(interval.upper) if interval.upper is not None else right + 20
            parts.extend([f'<line x1="{start:.2f}" y1="{y}" x2="{end:.2f}" y2="{y}" stroke="{color}" stroke-width="6"/>',
                          f'<circle cx="{start:.2f}" cy="{y}" r="5" fill="{color}"/>'])
            if interval.upper is None:
                parts.append(f'<path d="M {end - 8:.2f} {y - 7} L {end + 4:.2f} {y} L {end - 8:.2f} {y + 7}" fill="none" stroke="{color}" stroke-width="3"/>')
            else:
                parts.append(f'<circle cx="{end:.2f}" cy="{y}" r="5" fill="{color}"/>')
        notation = format_values(intervals).replace("inf", "&#8734;").replace(" U ", " &#8746; ")
        parts.append(f'<text x="900" y="{y + 5}" font-size="14" fill="{color}">{notation}</text>')
    parts.extend(['<text x="24" y="713" font-size="13">A/B admits only two declared conventions. The all-four row is the corresponding sensitivity control.</text>',
                  '<text x="24" y="737" font-size="13">Empty sets reject the joint assumptions; they do not diagnose changing preferences. These are synthetic model cases.</text>',
                  '</g></svg>'])
    return "\n".join(parts) + "\n"


def run_identification(config_path: Path, output: Path):
    config_path, output = Path(config_path), Path(output)
    if config_path.stat().st_size > MAX_CONFIG_BYTES:
        raise ValueError(f"configuration exceeds {MAX_CONFIG_BYTES} bytes")
    config, raw = load_config(config_path)
    summary, pairs, queries, witnesses = build(config)
    summary["provenance"] = provenance(raw)
    summary["provenance"]["model_version"] = MODEL
    root = Path(__file__).resolve().parent.parent
    source_paths = ["competition_purpose/identification.py", "competition_purpose/identification_runner.py",
                    "competition_purpose/renewal.py", "competition_purpose/runner.py", "competition_purpose/selection.py",
                    "competition_purpose/__init__.py", "docs/analysis/objective-identification-protocol.md"]
    summary["provenance"]["source_files_sha256"] = {
        name: hashlib.sha256((root / name).read_bytes()).hexdigest() for name in source_paths}
    artifacts = {**_csv_parts("pairs", pairs), **_csv_parts("queries", queries), **_csv_parts("witnesses", witnesses),
                 **_csv_parts("examples", _example_rows(summary["examples"])), "compatible-values.svg": _svg(summary)}
    summary["artifacts"] = {name: {"bytes": len(body.encode("utf-8")), "sha256": hashlib.sha256(body.encode("utf-8")).hexdigest()}
                            for name, body in sorted(artifacts.items())}
    artifacts["summary.json"] = json.dumps(summary, indent=2, sort_keys=True, allow_nan=False) + "\n"
    if any(len(body.encode("utf-8")) > SHARD_BYTES for body in artifacts.values()):
        raise ValueError("identification artifact exceeds the 90000-byte limit")
    # All configuration, computation, serialization and size validation precede
    # output creation.  Invalid/excessive inputs cannot leave partial results.
    output.mkdir(parents=True, exist_ok=True)
    for name in sorted(artifacts):
        (output / name).write_bytes(artifacts[name].encode("utf-8"))
    return summary


def main(argv=None):
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--config", required=True, type=Path)
    parser.add_argument("--output", required=True, type=Path)
    arguments = parser.parse_args(argv)
    try:
        summary = run_identification(arguments.config, arguments.output)
    except (ValueError, OSError) as exc:
        parser.exit(2, f"identification: {exc}\n")
    print(json.dumps({"status": summary["status"], "paired_primitives": summary["paired_primitives"],
                      "compatibility_queries": summary["compatibility_queries"],
                      "analytical_targets_matched": summary["analytical_targets"]["all_matched"]}, sort_keys=True))
    return 0 if summary["analytical_targets"]["all_matched"] else 1


if __name__ == "__main__":
    raise SystemExit(main())
