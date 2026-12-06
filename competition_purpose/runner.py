"""Validated configurations and reproducible local research artifacts."""

from __future__ import annotations

import csv
import hashlib
import json
import math
import platform
import subprocess
from dataclasses import asdict
from pathlib import Path
from typing import Any

from . import __version__
from .plotting import sweep_svg, trajectory_svg
from .selection import Scenario, log_fraction, logistic, rational, trajectory, validate_share, validate_steps

MAX_OUTPUT_ROWS = 200_000
ASSUMPTIONS = [
    "Two stipulated types with constant positive growth factors.",
    "No mutation, new entry, endogenous goal change, or strategic best-response solver.",
    "The compensating benefit b is exogenous; it is not evidence that cooperation produces that benefit.",
    "A positive c assumes recurrent expenditure for another goal; actual intelligent agents are not implemented.",
    "The experiment measures shares, not intelligence, welfare, or empirical validity.",
    "Floating-point shares at 0 or 1 may reflect numerical saturation, not finite-time extinction.",
]


def load_config(path: Path) -> tuple[dict[str, Any], bytes]:
    raw = path.read_bytes()
    try:
        value = json.loads(raw)
    except (ValueError, UnicodeDecodeError) as exc:
        raise ValueError(f"invalid JSON in {path}") from exc
    if not isinstance(value, dict):
        raise ValueError("configuration must be a JSON object")
    if type(value.get("schema_version")) is not int or value["schema_version"] != 1:
        raise ValueError("schema_version must be the integer 1")
    return value, raw


def require_keys(value: dict[str, Any], required: set[str], optional: set[str]) -> None:
    missing = required - value.keys()
    extra = value.keys() - required - optional
    if missing:
        raise ValueError(f"missing configuration fields: {', '.join(sorted(missing))}")
    if extra:
        raise ValueError(f"unknown configuration fields: {', '.join(sorted(extra))}")


def common_settings(config: dict[str, Any]) -> tuple[int, Any]:
    steps = validate_steps(config["steps"])
    p0 = validate_share(config["initial_land_share"])
    return steps, p0


def check_row_budget(rows: int) -> None:
    if rows > MAX_OUTPUT_ROWS:
        raise ValueError(
            f"requested {rows} output rows; CLI budget is {MAX_OUTPUT_ROWS}. "
            "Reduce steps or the number of cases."
        )


def source_hash() -> str:
    digest = hashlib.sha256()
    for path in sorted(Path(__file__).parent.glob("*.py")):
        digest.update(path.name.encode("utf-8") + b"\0" + path.read_bytes() + b"\0")
    return digest.hexdigest()


def provenance(raw_config: bytes) -> dict[str, Any]:
    project = Path(__file__).resolve().parent.parent
    revision = None
    worktree_dirty = None
    try:
        top = subprocess.run(
            ["git", "-C", str(project), "rev-parse", "--show-toplevel"],
            check=True, capture_output=True, text=True, timeout=5,
        ).stdout.strip()
        if Path(top).resolve() == project:
            revision = subprocess.run(
                ["git", "-C", str(project), "rev-parse", "HEAD"],
                check=True, capture_output=True, text=True, timeout=5,
            ).stdout.strip()
            worktree_dirty = bool(subprocess.run(
                ["git", "-C", str(project), "status", "--porcelain"],
                check=True, capture_output=True, text=True, timeout=5,
            ).stdout.strip())
    except (OSError, subprocess.SubprocessError):
        pass
    return {
        "package_version": __version__,
        "model_version": "constant_fitness_selection_v1",
        "config_sha256": hashlib.sha256(raw_config).hexdigest(),
        "model_source_sha256": source_hash(),
        "git_revision": revision,
        "git_worktree_dirty": worktree_dirty,
        "python_version": platform.python_version(),
        "randomness": "none; deterministic model",
        "timestamp": "omitted for reproducibility",
    }


def write_json(path: Path, value: Any) -> None:
    path.write_text(json.dumps(value, indent=2, sort_keys=True, allow_nan=False) + "\n", encoding="utf-8")


def finite_or_label(value: float) -> float | str:
    if math.isinf(value):
        return "positive_infinity" if value > 0 else "negative_infinity"
    return value


def run_baselines(config_path: Path, output: Path) -> dict[str, Any]:
    config, raw = load_config(config_path)
    require_keys(
        config,
        {"schema_version", "steps", "initial_land_share", "scenarios"},
        {"description"},
    )
    steps, p0 = common_settings(config)
    definitions = config["scenarios"]
    if not isinstance(definitions, list) or not definitions:
        raise ValueError("scenarios must be a nonempty array")
    check_row_budget((steps + 1) * len(definitions))
    scenarios = []
    for definition in definitions:
        if not isinstance(definition, dict):
            raise ValueError("each scenario must be an object")
        require_keys(
            definition,
            {"name", "baseline_growth", "goal_cost", "goal_benefit"},
            {"note"},
        )
        scenarios.append(Scenario(**{k: v for k, v in definition.items() if k != "note"}))
    if len({s.name for s in scenarios}) != len(scenarios):
        raise ValueError("scenario names must be unique")

    # Validation completes before any output directory or file is created.
    output.mkdir(parents=True, exist_ok=True)
    series = []
    summaries = []
    with (output / "trajectories.csv").open("w", encoding="utf-8", newline="") as handle:
        writer = csv.DictWriter(handle, fieldnames=["scenario", "step", "land_share", "purpose_share", "land_log_odds"], lineterminator="\n")
        writer.writeheader()
        for scenario in scenarios:
            states = list(trajectory(p0, scenario.land_fitness, scenario.purpose_fitness, steps))
            for state in states:
                writer.writerow({"scenario": scenario.name, **asdict(state)})
            series.append((scenario.name, [(s.step, s.land_share) for s in states]))
            last = states[-1]
            summaries.append({
                "name": scenario.name,
                "baseline_growth_exact": str(scenario.baseline_growth),
                "goal_cost_exact": str(scenario.goal_cost),
                "goal_benefit_exact": str(scenario.goal_benefit),
                "land_fitness_exact": str(scenario.land_fitness),
                "purpose_fitness_exact": str(scenario.purpose_fitness),
                "purpose_minus_land_fitness_exact": str(scenario.purpose_fitness - scenario.land_fitness),
                "positive_recurrent_goal_expenditure_assumed": scenario.goal_cost > 0,
                "compensating_benefit_status": "exogenous assumption, not derived or estimated",
                "growth_factor_comparison": scenario.regime,
                "both_types_initially_present": 0 < p0 < 1,
                "final_land_share": last.land_share,
                "final_purpose_share": last.purpose_share,
                "final_land_log_odds": finite_or_label(last.land_log_odds),
                "floating_share_saturation": bool(0 < p0 < 1 and (last.land_share in {0.0, 1.0} or last.purpose_share in {0.0, 1.0})),
                "finite_round_extinction_from_interior": False,
            })
    summary = {
        "experiment": "constant-fitness selection baselines",
        "status": "illustrative model outputs; no empirical conclusion",
        "steps": steps,
        "initial_land_share_exact": str(p0),
        "assumptions": ASSUMPTIONS,
        "provenance": provenance(raw),
        "scenarios": summaries,
    }
    write_json(output / "summary.json", summary)
    (output / "selection.svg").write_text(trajectory_svg(series), encoding="utf-8")
    return summary


def run_sweep(config_path: Path, output: Path) -> dict[str, Any]:
    config, raw = load_config(config_path)
    require_keys(
        config,
        {"schema_version", "steps", "initial_land_share", "baseline_growth", "goal_costs", "goal_benefits"},
        {"description"},
    )
    steps, p0 = common_settings(config)
    for key in ("goal_costs", "goal_benefits"):
        if not isinstance(config[key], list) or not config[key]:
            raise ValueError(f"{key} must be a nonempty array")
    costs = [rational(v, "goal_cost") for v in config["goal_costs"]]
    benefits = [rational(v, "goal_benefit") for v in config["goal_benefits"]]
    if len(set(costs)) != len(costs) or len(set(benefits)) != len(benefits):
        raise ValueError("sweep axes must not contain duplicate values")
    check_row_budget(len(costs) * len(benefits))
    cases = [
        Scenario(f"cost_{ci}_benefit_{bi}", config["baseline_growth"], cost, benefit)
        for ci, cost in enumerate(costs) for bi, benefit in enumerate(benefits)
    ]
    rows = []
    for case in cases:
        # Evaluate the integrated recurrence without a horizon-sized allocation.
        if p0 == 0 or p0 == 1:
            z = -math.inf if p0 == 0 else math.inf
        else:
            z = log_fraction(p0 / (1 - p0)) + steps * log_fraction(case.land_fitness / case.purpose_fitness)
        rows.append({
            "goal_cost": str(case.goal_cost),
            "goal_benefit": str(case.goal_benefit),
            "land_fitness": str(case.land_fitness),
            "purpose_fitness": str(case.purpose_fitness),
            "growth_factor_comparison": case.regime,
            "final_land_share": logistic(z),
            "final_purpose_share": logistic(-z),
            "final_land_log_odds": finite_or_label(z),
            "positive_recurrent_goal_expenditure_assumed": case.goal_cost > 0,
        })
    output.mkdir(parents=True, exist_ok=True)
    with (output / "sweep.csv").open("w", encoding="utf-8", newline="") as handle:
        writer = csv.DictWriter(handle, fieldnames=list(rows[0]), lineterminator="\n")
        writer.writeheader()
        writer.writerows(rows)
    regimes = [[rows[ci * len(benefits) + bi]["growth_factor_comparison"] for bi in range(len(benefits))] for ci in range(len(costs))]
    (output / "regimes.svg").write_text(sweep_svg([str(c) for c in costs], [str(b) for b in benefits], regimes), encoding="utf-8")
    summary = {
        "experiment": "constant-fitness assumption sweep",
        "status": "parameter sensitivity only; benefits remain exogenous",
        "steps": steps,
        "initial_land_share_exact": str(p0),
        "case_count": len(rows),
        "regime_counts": {regime: sum(r["growth_factor_comparison"] == regime for r in rows) for regime in ("land_type_gains_share", "neutral", "purpose_type_gains_share")},
        "assumptions": ASSUMPTIONS,
        "provenance": provenance(raw),
    }
    write_json(output / "summary.json", summary)
    return summary

