"""Validated configurations, complete witnesses, and exact-frontier artifacts."""

from __future__ import annotations

import csv
import html
from dataclasses import asdict
from pathlib import Path
from typing import Any

from .investment import MAX_HORIZON, MAX_STATES, MAX_TRANSITIONS, InvestmentWorld, TerminalOutcome, natural, replay, solve_allocation
from .runner import MAX_OUTPUT_ROWS, load_config, provenance, require_keys, write_json

MAX_CASES = 250
MAX_GRID_TRANSITIONS = 2_000_000
MODEL_VERSION = "investment_frontier_v1"
ASSUMPTIONS = [
    "Deterministic finite-horizon allocation with a completely known schedule and common feasible actions.",
    "Income uses current capability; purchased research changes next-round capability.",
    "Maintenance and all spending must be affordable before subtraction; borrowing is unavailable.",
    "Goal spending has no productive payoff or welfare-production function in this model.",
    "g=q is sufficient for the resource/capability frontier under the current monotone dynamics; larger-spending trajectories are not all enumerated.",
    "The reference maximizes terminal resources, then capability, then minimizes goal spending and the research-action sequence.",
    "Capability has no terminal resale value; last-round investment can affect the capability constraint or tie break.",
    "Task scores are stipulated threshold-task counts, not actual cognitive performance or general intelligence.",
    "Storage and research capacity cannot be bought, expanded, or traded; opening schedules are exogenous.",
    "The model contains no strategic opponent, selection, invasion, goal modification, or empirical observations.",
]


def _ordered_integers(value: Any, name: str, *, positive: bool = False) -> tuple[int, ...]:
    if not isinstance(value, list) or not value:
        raise ValueError(f"{name} must be a nonempty array")
    numbers = tuple(natural(item, name, positive=positive, bounded=True) for item in value)
    if tuple(sorted(set(numbers))) != numbers:
        raise ValueError(f"{name} must be strictly increasing without duplicates")
    return numbers


def validate_investment_config(config: dict[str, Any]) -> tuple[tuple[int, ...], tuple[int, ...], int, tuple[InvestmentWorld, ...]]:
    require_keys(config, {"schema_version", "horizons", "goal_floors", "task_count", "worlds"}, {"description"})
    if type(config["schema_version"]) is not int or config["schema_version"] != 1:
        raise ValueError("schema_version must be the integer 1")
    if "description" in config and not isinstance(config["description"], str):
        raise ValueError("description must be a string")
    horizons = _ordered_integers(config["horizons"], "horizons", positive=True)
    if horizons[-1] > MAX_HORIZON:
        raise ValueError(f"horizon exceeds the limit of {MAX_HORIZON}")
    floors = _ordered_integers(config["goal_floors"], "goal_floors")
    if floors[0] != 0:
        raise ValueError("goal_floors must include 0 as the reference")
    task_count = natural(config["task_count"], "task_count", positive=True, bounded=True)
    definitions = config["worlds"]
    if not isinstance(definitions, list) or not definitions:
        raise ValueError("worlds must be a nonempty array")
    if len(definitions) * len(horizons) * len(floors) > MAX_CASES:
        raise ValueError(f"configuration exceeds the {MAX_CASES}-case budget")
    worlds = []
    for definition in definitions:
        if not isinstance(definition, dict):
            raise ValueError("each world must be an object")
        require_keys(definition, {"name", "initial_resources", "initial_capability", "base_income", "income_per_capability", "maintenance", "research_cost", "research_limit", "capability_caps", "storage_caps"}, {"note"})
        world = InvestmentWorld(**definition)
        if horizons[-1] > len(world.capability_caps):
            raise ValueError(f"world {world.name} does not cover the longest horizon")
        worlds.append(world)
    if len({world.name for world in worlds}) != len(worlds):
        raise ValueError("world names must be unique")
    return horizons, floors, task_count, tuple(worlds)


def _endpoint(outcome: TerminalOutcome | None, task_count: int, witness_id: str | None = None) -> dict[str, Any] | None:
    if outcome is None:
        return None
    return {
        "terminal_resources": outcome.resources,
        "terminal_capability": outcome.capability,
        "task_score_numerator": min(outcome.capability, task_count),
        "task_score_denominator": task_count,
        "research_actions": list(outcome.research_actions),
        "witness_id": witness_id,
    }


def investment_svg(points: list[dict[str, Any]], worlds: tuple[InvestmentWorld, ...], horizon: int) -> str:
    """Draw exact values with separate off-axis infeasibility annotations."""
    selected = [point for point in points if point["horizon"] == horizon]
    goals = sorted({point["goal_floor"] for point in selected})
    finite_costs = [point["opportunity_cost_resources"] for point in selected if point["opportunity_cost_resources"] is not None]
    maximum_cost = max([1, *finite_costs])
    width, panel_height = 1040, 192
    height = 115 + panel_height * len(worlds) + 60
    left, right, chart_height = 130, 980, 100
    colors = ("#245a81", "#0b806f", "#af5a13", "#7153a5", "#9b3b54")
    def x(goal: int) -> float:
        return left + (right - left) * ((goal - goals[0]) / (goals[-1] - goals[0]) if len(goals) > 1 else .5)
    def text(px: float, py: float, value: str, size: int = 13, fill: str = "#263746", anchor: str = "start", weight: str = "normal") -> str:
        return f'<text x="{px:.2f}" y="{py:.2f}" font-size="{size}" fill="{fill}" text-anchor="{anchor}" font-weight="{weight}">{html.escape(value)}</text>'
    parts = [f'<svg xmlns="http://www.w3.org/2000/svg" width="{width}" height="{height}" viewBox="0 0 {width} {height}" role="img" aria-labelledby="title desc">', '<title id="title">Resource opportunity cost of recurrent goal spending</title>', '<desc id="desc">Separate panels show exact finite allocation costs while matching each world’s unconstrained reference capability. Infeasible requirements are marked below the plotting axes rather than plotted as zero.</desc>', f'<rect width="{width}" height="{height}" fill="#ffffff"/>', '<g font-family="Arial, Helvetica, sans-serif">', text(35, 38, "Resource cost of recurrent goal spending", 25, weight="bold"), text(35, 63, f"Exact finite model · horizon {horizon} · same reference capability within each world", 14), text(35, 86, "Resource cost = best resources at q = 0 minus best resources meeting the recurring requirement.", 13)]
    for index, world in enumerate(worlds):
        top = 120 + index * panel_height
        bottom = top + chart_height
        color = colors[index % len(colors)]
        parts.append(text(35, top - 12, world.name.replace("_", " "), 16, color, weight="bold"))
        for tick in range(5):
            value = maximum_cost * tick / 4
            py = bottom - chart_height * tick / 4
            parts.append(f'<line x1="{left}" x2="{right}" y1="{py:.2f}" y2="{py:.2f}" stroke="#dde4ea"/>')
            parts.append(text(left - 12, py + 4, f"{value:g}", 12, anchor="end"))
        local = sorted((point for point in selected if point["world"] == world.name), key=lambda point: point["goal_floor"])
        previous: tuple[float, float] | None = None
        for point in local:
            px = x(point["goal_floor"])
            parts.append(text(px, bottom + 19, str(point["goal_floor"]), 12, anchor="middle"))
            cost = point["opportunity_cost_resources"]
            if cost is None:
                previous = None
                py = bottom + 36
                parts.append(f'<path d="M {px - 4:.2f} {py - 4:.2f} L {px + 4:.2f} {py + 4:.2f} M {px - 4:.2f} {py + 4:.2f} L {px + 4:.2f} {py - 4:.2f}" stroke="#a12d31" stroke-width="2"/>')
                label = "goal infeasible" if point["goal_constraint_status"] == "infeasible" else "capability floor infeasible"
                parts.append(text(px, bottom + 55, label, 10, "#a12d31", "middle"))
            else:
                py = bottom - chart_height * cost / maximum_cost
                if previous is not None:
                    parts.append(f'<line x1="{previous[0]:.2f}" y1="{previous[1]:.2f}" x2="{px:.2f}" y2="{py:.2f}" stroke="{color}" stroke-width="2.5"/>')
                parts.append(f'<circle cx="{px:.2f}" cy="{py:.2f}" r="4" fill="{color}"/>')
                previous = (px, py)
    parts.append(text(width / 2, height - 31, "Minimum goal spending per round (resource units)", 14, anchor="middle"))
    parts.append(text(width / 2, height - 10, "Idealized allocation only: no population selection, strategic equilibrium, or empirical claim.", 12, anchor="middle"))
    parts.extend(["</g>", "</svg>"])
    return "\n".join(parts) + "\n"


def run_investment(config_path: Path, output: Path) -> dict[str, Any]:
    config, raw = load_config(config_path)
    horizons, goal_floors, task_count, worlds = validate_investment_config(config)
    points: list[dict[str, Any]] = []
    frontier_rows: list[dict[str, Any]] = []
    witness_rows: list[dict[str, Any]] = []
    benchmarks: list[dict[str, Any]] = []
    total_transitions = 0
    for world in worlds:
        for horizon in horizons:
            reference = None
            for goal_floor in goal_floors:
                remaining_budget = MAX_GRID_TRANSITIONS - total_transitions
                if remaining_budget <= 0:
                    raise ValueError(f"exact allocation grid transition budget exceeded ({MAX_GRID_TRANSITIONS})")
                solution = solve_allocation(world, horizon, goal_floor, max_transitions=min(MAX_TRANSITIONS, remaining_budget))
                total_transitions += solution.transitions_considered
                resource_best = solution.best()
                if goal_floor == 0:
                    reference = resource_best
                    benchmarks.append({"world": world.name, "horizon": horizon, "status": "feasible" if reference is not None else "infeasible", "reference": _endpoint(reference, task_count)})
                matching_best = solution.best(reference.capability) if reference is not None else None
                opportunity_cost = reference.resources - matching_best.resources if reference is not None and matching_best is not None else None
                if opportunity_cost is not None and opportunity_cost < 0:
                    raise ValueError("internal consistency failure: a constrained frontier exceeded its reference optimum")
                endpoints = []
                endpoint_ids = {}
                for endpoint_index, outcome in enumerate(solution.pareto_frontier):
                    witness_id = f"{world.name}__T{horizon}__q{goal_floor}__p{endpoint_index}"
                    endpoint_ids[outcome] = witness_id
                    endpoint = _endpoint(outcome, task_count, witness_id)
                    endpoint["goal_spending_each_round"] = goal_floor
                    endpoint["total_goal_spending"] = horizon * goal_floor
                    endpoints.append(endpoint)
                    roles = ["pareto"]
                    if outcome == resource_best:
                        roles.append("resource_best")
                    if outcome == matching_best:
                        roles.append("capability_matching_best")
                    for step in replay(world, outcome.research_actions, goal_floor):
                        witness_rows.append({"witness_id": witness_id, "roles": ";".join(roles), "world": world.name, "horizon": horizon, "goal_floor": goal_floor, **asdict(step), "task_score_numerator_after": min(step.capability_after, task_count), "task_score_denominator": task_count})
                        if len(witness_rows) > MAX_OUTPUT_ROWS:
                            raise ValueError(f"witness output exceeds the {MAX_OUTPUT_ROWS}-row budget")
                matching_status = "reference_infeasible" if reference is None else "feasible" if matching_best is not None else "infeasible"
                point = {
                    "world": world.name,
                    "horizon": horizon,
                    "goal_floor": goal_floor,
                    "minimum_total_goal_spending": horizon * goal_floor,
                    "goal_constraint_status": "feasible" if solution.feasible else "infeasible",
                    "reference_terminal_resources": None if reference is None else reference.resources,
                    "reference_capability_floor": None if reference is None else reference.capability,
                    "capability_matching_status": matching_status,
                    "resource_best": _endpoint(resource_best, task_count, endpoint_ids.get(resource_best)),
                    "capability_matching_best": _endpoint(matching_best, task_count, endpoint_ids.get(matching_best)),
                    "opportunity_cost_resources": opportunity_cost,
                    "zero_opportunity_cost": None if opportunity_cost is None else opportunity_cost == 0,
                    "nondominated_terminal_outcomes": endpoints,
                    "reduced_terminal_state_count": len(solution.terminal_outcomes),
                    "states_per_round": list(solution.states_per_round),
                    "transitions_considered": solution.transitions_considered,
                }
                points.append(point)
                if goal_floor == 0:
                    benchmarks[-1]["reference"] = point["resource_best"]
                frontier_rows.append({"world": world.name, "horizon": horizon, "goal_floor": goal_floor, "goal_constraint_status": point["goal_constraint_status"], "reference_terminal_resources": point["reference_terminal_resources"], "reference_capability_floor": point["reference_capability_floor"], "resource_best_resources": None if resource_best is None else resource_best.resources, "resource_best_capability": None if resource_best is None else resource_best.capability, "capability_matching_status": matching_status, "capability_matching_resources": None if matching_best is None else matching_best.resources, "capability_matching_capability": None if matching_best is None else matching_best.capability, "opportunity_cost_resources": opportunity_cost, "zero_opportunity_cost": point["zero_opportunity_cost"], "pareto_outcome_count": len(endpoints), "reduced_terminal_state_count": len(solution.terminal_outcomes)})
    record = provenance(raw)
    record.update({"model_version": MODEL_VERSION, "arithmetic": "exact Python integers; floats used only for SVG coordinates", "solver": "finite dynamic programming merging identical states; g=q reduction under monotone dynamics", "configured_work_limits": {"per_layer_states": MAX_STATES, "per_solve_transitions": MAX_TRANSITIONS, "whole_grid_transitions": MAX_GRID_TRANSITIONS}})
    summary = {
        "experiment": "exact recurrent-spending allocation frontier",
        "status": "exact finite model results; no empirical or equilibrium claim",
        "model_version": MODEL_VERSION,
        "horizons": list(horizons),
        "goal_floors": list(goal_floors),
        "task_battery": {"task_count": task_count, "rule": "capability k passes stipulated task difficulties 1 through min(k, task_count); no cognitive agent is implemented"},
        "worlds": [asdict(world) for world in worlds],
        "case_count": len(points),
        "status_counts": {"goal_feasible": sum(point["goal_constraint_status"] == "feasible" for point in points), "goal_infeasible": sum(point["goal_constraint_status"] == "infeasible" for point in points), "capability_matching_feasible": sum(point["capability_matching_status"] == "feasible" for point in points)},
        "transitions_considered": total_transitions,
        "witness_row_count": len(witness_rows),
        "assumptions": ASSUMPTIONS,
        "provenance": record,
        "benchmarks": benchmarks,
        "points": points,
    }
    # All configuration validation, exact solving, and workload checks precede writes.
    svg = investment_svg(points, worlds, horizons[-1])
    output.mkdir(parents=True, exist_ok=True)
    write_json(output / "summary.json", summary)
    for filename, rows, empty_columns in (("frontier.csv", frontier_rows, []), ("witnesses.csv", witness_rows, ["witness_id", "roles", "world", "horizon", "goal_floor", "round", "resources_before", "capability_before", "income", "maintenance", "research_units", "research_spending", "goal_spending", "discarded", "resources_after", "capability_after", "task_score_numerator_after", "task_score_denominator"])):
        with (output / filename).open("w", encoding="utf-8", newline="") as handle:
            writer = csv.DictWriter(handle, fieldnames=list(rows[0]) if rows else empty_columns, lineterminator="\n")
            writer.writeheader()
            writer.writerows(rows)
    (output / "frontier.svg").write_text(svg, encoding="utf-8")
    return summary
