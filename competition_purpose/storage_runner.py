"""Reproduce the exact shared-upgrade grid, witness ledger and opportunity-cost figure."""

from __future__ import annotations

from collections import Counter
import csv
from dataclasses import asdict
import html
from itertools import product
from pathlib import Path
from typing import Any

from .investment import InvestmentWorld, MAX_TRANSITIONS
from .investment_runner import MAX_CASES, MAX_GRID_TRANSITIONS, MAX_OUTPUT_ROWS, _ordered_integers
from .runner import load_config, provenance, require_keys, write_json
from .storage import StorageOutcome, Upgrade, fixed_income_check, replay, solve_storage

VERSION = "removable_storage_v1"
ASSUMPTIONS = [
    "Both policies know and can choose the same once-only upgrade; no bonus, resale, or immediate extra store.",
    "Maintenance, research, upgrade and recurrent goal floor must be funded before clipping each round.",
    "Same q=0 capability floor at each horizon and offer. Ties follow research lexicographic order, then "
    "prefer no purchase; among purchases with otherwise identical objectives and witnesses, prefer the earliest.",
    "Positive terminal-resource opportunity cost is relative to the optimal q=0 path with the same offer.",
    "This finite allocation model has no strategic opponent, selection, survival, or empirical observations.",
]


def validate(config):
    require_keys(config, {"schema_version", "horizons", "goal_floors", "upgrade_prices", "added_capacities", "world"},
                 {"description"})
    if type(config["schema_version"]) is not int or config["schema_version"] != 1:
        raise ValueError("schema_version must be the integer 1")
    if "description" in config and not isinstance(config["description"], str):
        raise ValueError("description must be a string")
    horizons = _ordered_integers(config["horizons"], "horizons", positive=True)
    goals = _ordered_integers(config["goal_floors"], "goal_floors")
    prices = _ordered_integers(config["upgrade_prices"], "upgrade_prices")
    increments = _ordered_integers(config["added_capacities"], "added_capacities", positive=True)
    if goals[0] != 0:
        raise ValueError("goal_floors must include 0 as the reference")
    if len(horizons) * len(goals) * (1 + len(prices) * len(increments)) > MAX_CASES:
        raise ValueError(f"storage grid exceeds {MAX_CASES}-case budget")
    spec = config["world"]
    if not isinstance(spec, dict):
        raise ValueError("world must be an object")
    require_keys(spec, {"name", "initial_resources", "initial_capability", "base_income", "income_per_capability",
                        "maintenance", "research_cost", "research_limit", "capability_caps", "storage_caps"}, {"note"})
    world = InvestmentWorld(**spec)
    if horizons[-1] > len(world.storage_caps) or None in world.storage_caps[:horizons[-1]]:
        raise ValueError("world must supply finite scheduled storage for the longest horizon")
    return world, horizons, goals, prices, increments


def _decision(solution, purchased, declined, offer):
    if offer is None:
        return "no_offer"
    if not solution.purchase_feasible_rounds:
        return "unaffordable_on_every_reachable_prefix"
    if solution.best(purchased=True) is None:
        return "affordable_prefix_without_complete_purchased_path"
    if purchased is None:
        return "no_purchased_path_matches_reference_capability"
    if declined is None:
        return "purchase_required_to_match_reference_capability"
    buy = purchased.resources, purchased.capability
    keep = declined.resources, declined.capability
    return "purchase_strictly_preferred" if buy > keep else "decline_strictly_preferred" if buy < keep else "purchase_decline_tie"


def _analytical(world, offer, horizon, q, solution):
    m = world.initial_resources
    k = world.initial_capability
    s = world.base_income + world.income_per_capability * k - world.maintenance
    fixed = (all(cap == m for cap in world.storage_caps[:horizon])
             and (not world.research_limit or all(cap == k for cap in world.capability_caps[:horizon])))
    if not fixed or q > s:
        return "not_applicable"
    declining = solution.best(purchased=False)
    if declining is None or declining.resources != m or declining.capability != k:
        raise ArithmeticError("fixed-income decline check disagrees with optimizer")
    if offer is None:
        return "checked_no_offer"
    check = [fixed_income_check(m, s, q, offer.price, offer.added_capacity, horizon - i)
             for i in range(1, horizon + 1)]
    values = [row["terminal_with_purchase"] for row in check if row["affordable"]]
    optimum = solution.best(purchased=True)
    if (None if optimum is None else optimum.resources) != max(values, default=None):
        raise ArithmeticError("fixed-income upgrade check disagrees with optimizer")
    if optimum and check[optimum.purchase_round - 1]["terminal_with_purchase"] != optimum.resources:
        raise ArithmeticError("fixed-income check disagrees with chosen purchase witness")
    return "checked_purchase_and_decline"


def _svg(points, horizons, goals, prices, increments):
    """Integer-position heatmap; print exact costs rather than continuous interpolation."""
    nx = len(prices) * len(increments)
    cols = nx + 1
    dx = 54
    width = max(700, 160 + cols * dx)
    y0, dy = 147, 32
    height = y0 + dy * len(horizons) * len(goals) + 60
    texts = []
    def label(x, y, value, *, size=13, anchor="middle", color="#163052"):
        texts.append(f'<text x="{x}" y="{y}" text-anchor="{anchor}" font-size="{size}" fill="{color}">{html.escape(str(value))}</text>')
    chunks = [f'<svg xmlns="http://www.w3.org/2000/svg" width="{width}" height="{height}" viewBox="0 0 {width} {height}" role="img" aria-labelledby="title description">',
              '<title id="title">When shared storage expansion changes recurring goal cost</title>',
              '<desc id="description">Rows show horizon T and required per-round goal spending q. Columns show price and added storage. Each cell gives exact terminal-resource cost; X indicates infeasibility.</desc>',
              f'<rect width="{width}" height="{height}" fill="white"/>',
              '<g font-family="Arial, Helvetica, sans-serif">']
    label(22, 38, "When shared storage expansion changes goal cost", size=22, anchor="start")
    label(22, 62, "Exact terminal resource cost at the reference capability · X = infeasible", anchor="start")
    label(22, 82, "Green: zero cost  |  Amber: positive cost  |  Grey: infeasible", anchor="start")
    label(22, 111, "T / q", anchor="start")
    label(116, 113, "None", size=12)
    for i, (price, extra) in enumerate(product(prices, increments), 1):
        cx = 116 + i * dx
        label(cx, 111, f"P={price}", size=11)
        label(cx, 127, f"Δ={extra}", size=11)
    lookup = {(row["horizon"], row["goal_floor"], row["upgrade_price"], row["added_capacity"]): row for row in points}
    for i, (h, q) in enumerate(product(horizons, goals)):
        cy = y0 + i * dy
        label(22, cy + 14, f"{h} / {q}", anchor="start")
        for j, (price, extra) in enumerate([(None, None), *product(prices, increments)]):
            cx = 116 + j * dx
            cost = lookup[h, q, price, extra]["opportunity_cost_resources"]
            fill = "#e3e7ed" if cost is None else "#d2eedb" if cost == 0 else "#ffe1a7"
            chunks.append(f'<rect x="{cx - 23}" y="{cy - 2}" rx="4" width="46" height="25" fill="{fill}"/>')
            label(cx, cy + 15, "X" if cost is None else cost)
    label(22, height - 19, "Constructed allocation grid only; not a test of survival or selection.", anchor="start")
    return "\n".join(chunks + texts + ["</g>", "</svg>"]) + "\n"


def _save_csv(path, rows):
    with path.open("w", encoding="utf-8", newline="") as out:
        writer = csv.DictWriter(out, fieldnames=list(rows[0]), lineterminator="\n")
        writer.writeheader()
        writer.writerows(rows)


def run_storage(config_path: Path, output: Path) -> dict[str, Any]:
    config, raw = load_config(config_path)
    world, horizons, goals, prices, increments = validate(config)
    offers = [None, *(Upgrade(p, d) for p, d in product(prices, increments))]
    points, endpoints, witnesses = [], [], []
    transitions = 0
    for offer, horizon in product(offers, horizons):
        reference = None
        for goal in goals:
            remaining = MAX_GRID_TRANSITIONS - transitions
            if remaining <= 0:
                raise ValueError(f"exact storage grid transition budget exceeded ({MAX_GRID_TRANSITIONS})")
            result = solve_storage(world, offer, horizon, goal, max_transitions=min(remaining, MAX_TRANSITIONS))
            transitions += result.transitions_considered
            if goal == 0:
                reference = result.best()
            floor = None if reference is None else reference.capability
            match = result.best(floor) if reference is not None else None
            decline = result.best(floor, purchased=False) if reference is not None else None
            buy = result.best(floor, purchased=True) if reference is not None else None
            cost = reference.resources - match.resources if match is not None else None
            if cost is not None and cost < 0:
                raise ArithmeticError("resource optimum cannot improve with a tighter goal")
            label = "no_offer" if offer is None else f"p{offer.price}d{offer.added_capacity}"
            case = f"{label}_t{horizon}_q{goal}"
            keys = {"case_id": case, "horizon": horizon, "goal_floor": goal,
                    "upgrade_price": offer.price if offer else None, "added_capacity": offer.added_capacity if offer else None}
            roles: dict[StorageOutcome, list[str]] = {outcome: ["pareto"] for outcome in result.pareto_frontier}
            for outcome, role in ((result.best(), "resource_best"), (match, "capability_matching_best"),
                                  (decline, "best_decline_at_capability_floor"), (buy, "best_purchase_at_capability_floor")):
                if outcome is not None:
                    roles.setdefault(outcome, []).append(role)
            purchased_after_activation_discarded = None
            for i, (outcome, labels) in enumerate(roles.items()):
                wid = f"{case}_w{i}"
                steps = replay(world, offer, outcome.research_actions, goal, outcome.purchase_round)
                if (steps[-1].resources_after, steps[-1].capability_after) != (outcome.resources, outcome.capability):
                    raise ArithmeticError("optimal witness does not replay")
                if outcome == buy:
                    purchased_after_activation_discarded = sum(s.discarded for s in steps if s.upgrade_active_at_opening)
                endpoints.append({**keys, "witness_id": wid, "roles": ";".join(labels),
                                  "terminal_resources": outcome.resources, "terminal_capability": outcome.capability,
                                  "purchase_round": outcome.purchase_round})
                for step in steps:
                    witnesses.append({"witness_id": wid, **asdict(step)})
            if len(witnesses) > MAX_OUTPUT_ROWS:
                raise ValueError(f"storage witnesses exceed the {MAX_OUTPUT_ROWS}-row budget")
            points.append({
                **keys, "goal_status": "feasible" if result.terminal_outcomes else "infeasible",
                "reference_resources": None if reference is None else reference.resources,
                "reference_purchase_round": None if reference is None else reference.purchase_round,
                "reference_capability_floor": floor,
                "matched_resources": None if match is None else match.resources,
                "matched_capability": None if match is None else match.capability,
                "matched_purchase_round": None if match is None else match.purchase_round,
                "best_decline_resources": None if decline is None else decline.resources,
                "best_purchase_resources": None if buy is None else buy.resources,
                "best_purchase_round": None if buy is None else buy.purchase_round,
                "best_purchase_discarded_after_activation": purchased_after_activation_discarded,
                "legal_purchase_prefix_rounds": ";".join(map(str, result.purchase_feasible_rounds)),
                "upgrade_decision_at_capability_floor": _decision(result, buy, decline, offer),
                "capability_match_status": "reference_infeasible" if reference is None else "feasible" if match else "infeasible",
                "opportunity_cost_resources": cost,
                "cost_class": "undefined_infeasible" if cost is None else "zero" if not cost else "positive",
                "analytical_fixed_income_check": _analytical(world, offer, horizon, goal, result),
                "reduced_terminal_states": len(result.terminal_outcomes),
                "transitions_considered": result.transitions_considered,
            })
    if not witnesses:
        # Keep schema stable even for a wholly infeasible configuration.
        from .storage import StorageStep
        witness_header = ["witness_id", *StorageStep.__dataclass_fields__]
    else:
        witness_header = list(witnesses[0])
    summary = {
        "status": "exact finite allocation; no empirical or equilibrium claim",
        "model_version": VERSION, "case_count": len(points),
        "world": asdict(world), "horizons": list(horizons), "goal_floors": list(goals),
        "upgrade_prices": list(prices), "added_capacities": list(increments),
        "no_offer_controls": sum(p["upgrade_price"] is None for p in points),
        "goal_status_counts": dict(Counter(p["goal_status"] for p in points)),
        "capability_match_status_counts": dict(Counter(p["capability_match_status"] for p in points)),
        "opportunity_cost_class_counts": dict(Counter(p["cost_class"] for p in points)),
        "analytical_check_counts": dict(Counter(p["analytical_fixed_income_check"] for p in points)),
        "upgrade_decision_counts": dict(Counter(p["upgrade_decision_at_capability_floor"] for p in points)),
        "by_horizon_and_goal": [
            {"horizon": h, "goal_floor": q, "offer_cost_classes": dict(Counter(
                p["cost_class"] for p in points if p["horizon"] == h and p["goal_floor"] == q
                and p["upgrade_price"] is not None)), "no_offer_cost": next(
                    p["opportunity_cost_resources"] for p in points if p["horizon"] == h and p["goal_floor"] == q
                    and p["upgrade_price"] is None)}
            for h, q in product(horizons, goals)
        ],
        "transitions_considered": transitions, "witness_row_count": len(witnesses),
        "endpoint_count": len(endpoints), "assumptions": ASSUMPTIONS,
        "provenance": {**provenance(raw), "model_version": VERSION},
    }
    svg = _svg(points, horizons, goals, prices, increments)
    output.mkdir(parents=True, exist_ok=True)
    write_json(output / "summary.json", summary)
    _save_csv(output / "frontier.csv", points)
    if endpoints:
        _save_csv(output / "endpoints.csv", endpoints)
    else:
        (output / "endpoints.csv").write_text(
            "case_id,horizon,goal_floor,upgrade_price,added_capacity,witness_id,roles,"
            "terminal_resources,terminal_capability,purchase_round\n", encoding="utf-8")
    if witnesses:
        _save_csv(output / "witnesses.csv", witnesses)
    else:
        (output / "witnesses.csv").write_text(",".join(witness_header) + "\n", encoding="utf-8")
    (output / "frontier.svg").write_text(svg, encoding="utf-8")
    return summary
