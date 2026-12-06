"""Complete exact floor/denominator sensitivity grid with executable witnesses."""

from __future__ import annotations

from collections import Counter
import csv
from dataclasses import asdict
from hashlib import sha256
import html
from itertools import product
from pathlib import Path
from typing import Any

from .investment import MAX_TRANSITIONS
from .investment_runner import MAX_GRID_TRANSITIONS, MAX_OUTPUT_ROWS, _ordered_integers, validate_investment_config
from .purpose import PurposeRule, budget, exact_share, replay_purpose, solve_purpose
from .runner import load_config, provenance, require_keys, write_json
from .storage import StorageStep, Upgrade
from .storage_runner import _decision

VERSION = "proportional_purpose_v1"
MAX_PURPOSE_CASES = 300  # The locked 252-row grid exceeds the legacy investment CLI budget.
LEGACY_CONFIG = Path(__file__).resolve().parents[1] / "configs" / "investment_frontier.json"
FAMILIES = ("legacy_fixed_1", "available_share", "flow_share", "fixed_initial_available", "fixed_initial_flow")
ASSUMPTIONS = [
    "A is carried resources plus current income minus maintenance. F is max(0,current income minus maintenance).",
    "The dynamic floors are ceil(share*A) and ceil(share*F); the fixed controls match each first-round floor only.",
    "All policies have the same research, upgrade and payment opportunities. A negative A fails before optional actions.",
    "A zero denominator implies a zero floor for that proportional rule and a null realized share, not a 0% observation.",
    "Resources then capability are optimized, not total purpose spending. The same unrestricted reference sets the "
    "capability floor within a case and horizon. Missing cost is not zero.",
    "Coincident witnesses share a receipt only when all retained round fields match in the same case/horizon. "
    "Label rows remain distinct and are neither independent observations nor evidence of identical policy off path.",
    "No strategic opponent, empirical calibration, welfare, survival, or general theory claim.",
]


def validate(config, investment_config=LEGACY_CONFIG):
    require_keys(config, {"schema_version", "investment_config_sha256", "horizons", "shares", "cases"}, {"description"})
    if type(config["schema_version"]) is not int or config["schema_version"] != 1:
        raise ValueError("schema_version must be the integer 1")
    if "description" in config and type(config["description"]) is not str:
        raise ValueError("description must be a string")
    horizons = _ordered_integers(config["horizons"], "horizons", positive=True)
    raw_shares = config["shares"]
    if type(raw_shares) is not list or not raw_shares or any(type(x) is not str for x in raw_shares):
        raise ValueError("shares must be a nonempty array of exact rational strings")
    shares = tuple(exact_share(x) for x in raw_shares)
    if shares != tuple(sorted(set(shares))) or shares[0] != 0:
        raise ValueError("shares must be unique, increasing and include zero")
    legacy, raw = load_config(investment_config)
    legacy_pin = sha256(raw).hexdigest()
    if config["investment_config_sha256"] != legacy_pin:
        raise ValueError("inherited investment configuration SHA256 mismatch")
    _, _, _, worlds = validate_investment_config(legacy)
    worlds_by_name = {w.name: w for w in worlds}
    cases = config["cases"]
    if type(cases) is not list or not cases or len(cases) * len(horizons) * (1 + 4 * len(shares)) > MAX_PURPOSE_CASES:
        raise ValueError(f"expected a nonempty grid within the {MAX_PURPOSE_CASES}-case budget")
    parsed = {}
    for case in cases:
        if type(case) is not dict:
            raise ValueError("each case must be an object")
        require_keys(case, {"name", "investment_world", "upgrade"}, set())
        name, world_name = case["name"], case["investment_world"]
        if (type(name) is not str or not name or not all(c.isascii() and (c.isalnum() or c in "_-") for c in name)
                or name in parsed or type(world_name) is not str or world_name not in worlds_by_name):
            raise ValueError("expected unique case names and a named inherited investment world")
        w = worlds_by_name[world_name]
        offer = case["upgrade"]
        if offer is not None:
            if type(offer) is not dict:
                raise ValueError("upgrade must be null or a price and positive capacity")
            require_keys(offer, {"price", "added_capacity"}, set())
            offer = Upgrade(**offer)
        if horizons[-1] > len(w.storage_caps) or (offer is not None and None in w.storage_caps[:horizons[-1]]):
            raise ValueError("case has no supported storage schedule at the longest horizon")
        a0, f0 = budget(w.initial_resources, w.base_income + w.income_per_capability * w.initial_capability, w.maintenance)
        if a0 < 0:
            raise ValueError("first-round matching undefined for unaffordable initial maintenance")
        parsed[name] = w, offer, a0, f0
    return parsed, horizons, shares, legacy_pin


def _rules(shares, available, flow):
    yield FAMILIES[0], None, PurposeRule("fixed", 1)
    for rho in shares:
        ar = PurposeRule("available_share", rho)
        fr = PurposeRule("flow_share", rho)
        yield FAMILIES[1], rho, ar
        yield FAMILIES[2], rho, fr
        yield FAMILIES[3], rho, PurposeRule("fixed", ar.floor(available, flow))
        yield FAMILIES[4], rho, PurposeRule("fixed", fr.floor(available, flow))


def _rule_key(rule, world, horizon, f0):
    # Mark function equality when known, not merely a coincident chosen history.
    if rule.kind == "fixed" or rule.amount == 0:
        return f"fixed:{rule.amount}"
    if rule.kind == "flow_share" and (
        world.income_per_capability == 0 or world.research_limit == 0
        or all(k == world.initial_capability for k in world.capability_caps[:horizon])
    ):
        return f"fixed:{rule.floor(0, f0)}"
    return f"{rule.kind}:{rule.amount}"


def _csv(path, rows, header=None):
    columns = list(rows[0]) if rows else header
    with path.open("w", encoding="utf-8", newline="") as out:
        writer = csv.DictWriter(out, fieldnames=columns, lineterminator="\n", restval="null")
        writer.writeheader()
        writer.writerows(rows)


def _plot(points, cases, horizons, shares):
    """Show both dynamic denominators with explicit no-match, infeasible and zero cells."""
    x0, dx, dy, y0 = 221, 55, 33, 155
    width = max(740, x0 + (1 + 2 * len(shares)) * dx + 36)
    height = y0 + dy * len(cases) * len(horizons) + 52
    chunks = [f'<svg xmlns="http://www.w3.org/2000/svg" width="{width}" height="{height}" viewBox="0 0 {width} {height}" role="img" aria-labelledby="title description">',
              '<title id="title">The purpose denominator changes the resource cost</title>',
              '<desc id="description">Exact costs by world, horizon and purpose share. Each row compares the fixed one-unit baseline and two dynamic denominators. C means capability mismatch, X infeasible. First-round matched fixed controls are reported in the full CSV.</desc>',
              f'<rect width="{width}" height="{height}" fill="white"/>',
              '<g font-family="Arial, Helvetica, sans-serif">']
    def label(x, y, value, *, size=14, anchor="middle", color="#163052"):
        chunks.append(f'<text x="{x}" y="{y}" text-anchor="{anchor}" font-size="{size}" fill="{color}">{html.escape(str(value))}</text>')
    label(22, 38, "The purpose denominator changes the resource cost", size=22, anchor="start")
    label(22, 65, "Exact terminal cash cost at the same reference capability", anchor="start")
    label(22, 87, "0 = no cash cost · C = goal feasible but capability mismatch · X = goal infeasible", anchor="start")
    label(x0, 115, "Fixed 1", size=12)
    label(x0 + dx * (1 + (len(shares) - 1) / 2), 115, "Available budget (A)", size=13)
    label(x0 + dx * (1 + len(shares) + (len(shares) - 1) / 2), 115, "Net flow (F)", size=13)
    for j, r in enumerate([*shares, *shares], 1):
        label(x0 + j * dx, 138, r, size=12)
    lookup = {(row["case"], row["horizon"], row["family"], row["share"]): row for row in points}
    for i, (name, h) in enumerate(product(cases, horizons)):
        y = y0 + dy * i
        label(22, y + 15, f"{name.replace('_', ' ')}  T={h}", size=12, anchor="start")
        columns = [(FAMILIES[0], None), *product(FAMILIES[1:3], (str(r) for r in shares))]
        for j, (family, ratio) in enumerate(columns):
            cx = x0 + j * dx
            row = lookup[name, h, family, ratio]
            value = row["opportunity_cost_resources"]
            if value is None:
                value = "C" if row["status"] == "capability_mismatch" else "X"
            fill = "#f3d9e8" if value == "C" else "#e5e9ef" if value == "X" else "#d2eedb" if value == 0 else "#ffe1a7"
            chunks.append(f'<rect x="{cx - 23}" y="{y - 2}" rx="4" width="46" height="25" fill="{fill}"/>')
            label(cx, y + 15, value)
    label(22, height - 19, "See frontier.csv for the full grid, including both first-round-matched fixed controls.", anchor="start")
    return "\n".join(chunks + ["</g>", "</svg>"]) + "\n"


def _ratio(value):
    return str(value) if value is not None else "null"


def run_purpose(config_path: Path, output: Path) -> dict[str, Any]:
    config, raw = load_config(config_path)
    cases, horizons, shares, inherited_pin = validate(config)
    points, endpoints, witnesses = [], [], []
    transitions = 0
    histories = {}
    for (name, (world, offer, a0, f0)), horizon in product(cases.items(), horizons):
        memo = {}

        def solve(rule, equivalence):
            nonlocal transitions
            if equivalence not in memo:
                remaining = MAX_GRID_TRANSITIONS - transitions
                if remaining <= 0:
                    raise ValueError(f"exact purpose grid transition budget exceeded ({MAX_GRID_TRANSITIONS})")
                memo[equivalence] = solve_purpose(world, offer, horizon, rule,
                                                  max_transitions=min(remaining, MAX_TRANSITIONS))
                transitions += memo[equivalence].transitions_considered
            return memo[equivalence]

        ref = solve(PurposeRule("fixed", 0), "fixed:0").best()
        for family, rho, rule in _rules(shares, a0, f0):
            eq = _rule_key(rule, world, horizon, f0)
            sol = solve(rule, eq)
            floor = ref.capability if ref is not None else None
            match = sol.best(floor) if ref is not None else None
            decline = sol.best(floor, purchased=False) if ref is not None else None
            purchase = sol.best(floor, purchased=True) if ref is not None else None
            cost = ref.resources - match.resources if match is not None else None
            if cost is not None and cost < 0:
                raise ArithmeticError("a constrained path cannot beat the same unrestricted reference")
            labels = {outcome: ["pareto"] for outcome in sol.pareto_frontier}
            for outcome, label in ((sol.best(), "resource_best"), (match, "capability_matching_best"),
                                   (decline, "best_decline_at_capability_floor"),
                                   (purchase, "best_purchase_at_capability_floor")):
                if outcome is not None:
                    labels.setdefault(outcome, []).append(label)
            share = None if rho is None else str(rho)
            row_id = f"{name}_t{horizon}_{family}" + ("" if share is None else "_" + share.replace("/", "-"))
            ids, selected_spending = {}, {}
            for outcome, label in labels.items():
                history = replay_purpose(world, offer, outcome.research_actions, rule, outcome.purchase_round)
                end = history[-1].payments
                if (end.resources_after, end.capability_after) != (outcome.resources, outcome.capability):
                    raise ArithmeticError("memoized rule and exact witness disagree")
                key = name, horizon, history
                if key not in histories:
                    wid = f"w{len(histories):04d}"
                    histories[key] = wid
                    witnesses.extend({
                        "witness_id": wid, **asdict(step.payments),
                        "available_budget": step.available_budget, "net_flow": step.net_flow,
                        "purpose_floor": step.purpose_floor, "share_of_available": _ratio(step.share_of_available),
                        "share_of_flow": _ratio(step.share_of_flow),
                    } for step in history)
                wid = histories[key]
                ids[outcome] = wid
                spent = sum(step.payments.goal_spending for step in history)
                selected_spending[outcome] = spent
                endpoints.append({"row_id": row_id, "witness_id": wid, "roles": ";".join(label),
                                  "terminal_resources": outcome.resources, "terminal_capability": outcome.capability,
                                  "purchase_round": outcome.purchase_round, "total_purpose_spending": spent})
            if len(witnesses) > MAX_OUTPUT_ROWS or len(endpoints) > MAX_OUTPUT_ROWS:
                raise ValueError(f"purpose output exceeds the {MAX_OUTPUT_ROWS}-row budget")
            status = ("goal_infeasible" if not sol.terminal_outcomes else "reference_infeasible" if ref is None else
                      "capability_mismatch" if match is None else "zero_cost" if cost == 0 else "positive_cost")
            points.append({
                "row_id": row_id, "case": name, "horizon": horizon, "family": family, "share": share,
                "effective_floor_rule": eq, "initial_available_budget": a0, "initial_net_flow": f0,
                "first_round_required_floor": rule.floor(a0, f0), "status": status,
                "reference_resources": None if ref is None else ref.resources, "reference_capability_floor": floor,
                "resource_best_resources": None if sol.best() is None else sol.best().resources,
                "resource_best_capability": None if sol.best() is None else sol.best().capability,
                "resource_best_witness_id": ids.get(sol.best()), "resource_best_total_purpose_spending": selected_spending.get(sol.best()),
                "matched_resources": None if match is None else match.resources,
                "matched_capability": None if match is None else match.capability,
                "matched_witness_id": ids.get(match), "matched_total_purpose_spending": selected_spending.get(match),
                "matched_purchase_round": None if match is None else match.purchase_round,
                "opportunity_cost_resources": cost,
                "legal_purchase_prefix_rounds": ";".join(map(str, sol.purchase_feasible_rounds)),
                "upgrade_decision_at_capability_floor": _decision(sol, purchase, decline, offer),
            })
    dynamic = {(p["case"], p["horizon"], p["share"], p["family"]): p["opportunity_cost_resources"]
               for p in points if p["family"] in FAMILIES[1:3]}
    def paired_counts(nonzero_only):
        counts = dict.fromkeys(("available_cost_greater", "available_cost_equal", "available_cost_less",
                                "available_missing_flow_matches", "flow_missing_available_matches", "both_missing"), 0)
        for name, h, fraction in product(cases, horizons, shares):
            if nonzero_only and not fraction:
                continue
            a, f = (dynamic[name, h, str(fraction), family] for family in FAMILIES[1:3])
            label = ("both_missing" if a is None and f is None else
                     "available_missing_flow_matches" if a is None else
                     "flow_missing_available_matches" if f is None else
                     "available_cost_greater" if a > f else "available_cost_less" if a < f else
                     "available_cost_equal")
            counts[label] += 1
        return counts

    summary = {
        "status": "exact finite allocation; no empirical or equilibrium claim",
        "model_version": VERSION, "case_count": len(points), "physical_case_count": len(cases),
        "status_counts": dict(Counter(row["status"] for row in points)),
        "paired_available_vs_flow": {"all_share_labels": paired_counts(False),
                                     "positive_share_labels_only": paired_counts(True)},
        "by_family": {family: dict(Counter(row["status"] for row in points if row["family"] == family))
                      for family in FAMILIES},
        "by_case_and_family": {name: {
            family: dict(Counter(row["status"] for row in points if row["case"] == name and row["family"] == family))
            for family in FAMILIES} for name in cases},
        "cases": {name: {"inherited_world": asdict(w), "upgrade": None if u is None else asdict(u),
                         "initial_available_budget": a, "initial_net_flow": f}
                  for name, (w, u, a, f) in cases.items()},
        "horizons": list(horizons), "shares": [str(x) for x in shares], "assumptions": ASSUMPTIONS,
        "distinct_effective_rule_rows_by_case_horizon": len({(p["case"], p["horizon"], p["effective_floor_rule"]) for p in points}),
        "unique_witnesses": len(histories), "witness_row_count": len(witnesses), "endpoint_count": len(endpoints),
        "transitions_considered_after_effective_rule_reuse": transitions,
        "inherited_config_sha256": inherited_pin,
        "provenance": {**provenance(raw), "model_version": VERSION},
    }
    plot = _plot(points, cases, horizons, shares)
    output.mkdir(parents=True, exist_ok=True)
    write_json(output / "summary.json", summary)
    _csv(output / "frontier.csv", points)
    _csv(output / "endpoints.csv", endpoints,
         ["row_id", "witness_id", "roles", "terminal_resources", "terminal_capability",
          "purchase_round", "total_purpose_spending"])
    _csv(output / "witnesses.csv", witnesses,
         ["witness_id", *StorageStep.__dataclass_fields__, "available_budget", "net_flow",
          "purpose_floor", "share_of_available", "share_of_flow"])
    (output / "frontier.svg").write_text(plot, encoding="utf-8")
    return summary
