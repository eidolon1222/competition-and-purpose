"""Deterministic CP-ID02 shared-cost identification artifacts.

Run ``python -m competition_purpose.robust_identification_runner --config
configs/robust_objective_identification.json --output results/robust-identification``.
The output directory must be absent or empty.  Use a fresh directory for a
replay, so obsolete shards cannot survive a smaller later computation.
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

from .robust_identification import (
    MAX_OBSERVATIONS, CostBand, CostMeasurement, Interval, JointSet, Observation,
    World, admissible, equivalent_worlds, exact, format_interval, identify,
    interval_json, joint_json, separation_window, type_support, world_support,
)
from .runner import load_config, provenance, require_keys

MODEL = "robust_identification_v1"
MAX_CASES = 20_000
MAX_BANDS = 256
MAX_RETURN_VALUES = 64
MAX_RECORD_LENGTH = 8
MAX_CONFIG_BYTES = 200_000
SHARD_BYTES = 90_000
CASE_NAMES = {"main", "known_cost", "exact_threshold", "reversal", "singleton",
              "impossible_n", "empty_record", "only_d", "only_n", "redundant"}


@dataclass(frozen=True)
class ParsedConfig:
    bands: tuple[CostBand, ...]
    returns: tuple[Fraction, ...]
    record_lengths: tuple[int, ...]
    purpose_value: Fraction
    cases: dict[str, JointSet]
    measurement: CostMeasurement
    inconsistent_measurement: CostMeasurement
    new_return_probe: Fraction
    worlds: tuple[World, World]
    separation_bands: tuple[tuple[str, CostBand], ...]
    total_records: int


def _object(value, required, name="object"):
    if type(value) is not dict or any(type(key) is not str for key in value):
        raise ValueError(f"{name} must be an object")
    require_keys(value, set(required), set())


def _exact_tree(value):
    if isinstance(value, (float, bool)):
        raise ValueError("configuration requires exact inputs; floats and booleans are not accepted")
    if isinstance(value, dict):
        for item in value.values():
            _exact_tree(item)
    elif isinstance(value, list):
        for item in value:
            _exact_tree(item)


def _grid(values, name, maximum=MAX_RETURN_VALUES):
    if type(values) is not list or not 1 <= len(values) <= maximum:
        raise ValueError(f"{name} must contain 1 to {maximum} exact values")
    parsed = tuple(exact(v, name) for v in values)
    if len(set(parsed)) != len(parsed):
        raise ValueError(f"{name} contains duplicate exact values")
    return parsed


def _cost_band(value):
    _object(value, {"lower", "upper", "budget"}, "cost band")
    return CostBand(value["lower"], value["upper"], value["budget"])


def _observation(value):
    _object(value, {"return", "action"}, "observation")
    return Observation(value["return"], value["action"])


def _case(value):
    _object(value, {"band", "observations"}, "named case")
    observations = value["observations"]
    if type(observations) is not list or len(observations) > MAX_OBSERVATIONS:
        raise ValueError(f"named observations must be an array of at most {MAX_OBSERVATIONS} entries")
    return identify(_cost_band(value["band"]), tuple(_observation(o) for o in observations))


def _measurement(value):
    _object(value, {"reading", "absolute_error"}, "cost measurement")
    return CostMeasurement(value["reading"], value["absolute_error"])


def validate(config) -> ParsedConfig:
    """Validate complete input and finite-work bounds before any writes."""
    _object(config, {"schema_version", "model", "description", "assumptions", "grid", "fixtures"}, "configuration")
    _exact_tree(config)
    if type(config["schema_version"]) is not int or config["schema_version"] != 1:
        raise ValueError("schema_version must be the integer 1")
    if config["model"] != MODEL or type(config["description"]) is not str or not config["description"]:
        raise ValueError(f"model must be {MODEL} and description must be a nonempty string")
    if (type(config["assumptions"]) is not list or not 1 <= len(config["assumptions"]) <= 50
            or any(type(item) is not str or not item for item in config["assumptions"])):
        raise ValueError("assumptions must contain 1 to 50 nonempty strings")
    grid = config["grid"]
    _object(grid, {"cost_lower_bounds", "cost_widths", "budget", "returns", "record_lengths", "purpose_value"}, "grid")
    lower = _grid(grid["cost_lower_bounds"], "cost_lower_bounds")
    widths = _grid(grid["cost_widths"], "cost_widths")
    returns = _grid(grid["returns"], "returns")
    budget = exact(grid["budget"], "budget")
    purpose = exact(grid["purpose_value"], "purpose_value")
    lengths = grid["record_lengths"]
    if (type(lengths) is not list or not lengths or len(lengths) > MAX_RECORD_LENGTH + 1
            or any(type(n) is not int or not 0 <= n <= MAX_RECORD_LENGTH for n in lengths)
            or len(set(lengths)) != len(lengths)):
        raise ValueError(f"record_lengths must be distinct integers from 0 to {MAX_RECORD_LENGTH}")
    if min(lower) <= 0 or min(widths) < 0 or min(returns) < 0 or purpose <= 0:
        raise ValueError("lower costs and purpose value must be positive; widths and returns nonnegative")
    band_count = len(lower) * len(widths)
    total = band_count * sum((2 * len(returns)) ** n for n in lengths)
    if band_count > MAX_BANDS or total > MAX_CASES:
        raise ValueError(f"requested {band_count} bands and {total} records; limits are {MAX_BANDS} and {MAX_CASES}")
    bands = tuple(CostBand(a, a + width, budget) for a, width in product(lower, widths))
    fixture = config["fixtures"]
    _object(fixture, {"cases", "cost_measurement", "inconsistent_cost_measurement",
                      "new_return_probe", "equivalent_worlds", "separation_bands"}, "fixtures")
    _object(fixture["cases"], CASE_NAMES, "named cases")
    cases = {name: _case(value) for name, value in sorted(fixture["cases"].items())}
    measurement = _measurement(fixture["cost_measurement"])
    inconsistent = _measurement(fixture["inconsistent_cost_measurement"])
    probe = exact(fixture["new_return_probe"], "new_return_probe")
    if probe < 0:
        raise ValueError("new_return_probe must be nonnegative")
    world_inputs = fixture["equivalent_worlds"]
    if type(world_inputs) is not list or len(world_inputs) != 2:
        raise ValueError("equivalent_worlds must contain exactly two candidate worlds")
    worlds = []
    for item in world_inputs:
        _object(item, {"value", "cost"}, "candidate world")
        world = World(item["value"], item["cost"])
        if not admissible(world, cases["main"].band):
            raise ValueError("candidate worlds must be admissible in the main case's band")
        worlds.append(world)
    controls = fixture["separation_bands"]
    if type(controls) is not list or not 1 <= len(controls) <= 32:
        raise ValueError("separation_bands must contain 1 to 32 named bands")
    separation_bands = []
    for item in controls:
        _object(item, {"name", "band"}, "separation control")
        if type(item["name"]) is not str or not item["name"] or len(item["name"]) > 80:
            raise ValueError("separation control names must contain 1 to 80 characters")
        separation_bands.append((item["name"], _cost_band(item["band"])))
    if len({name for name, _ in separation_bands}) != len(separation_bands):
        raise ValueError("separation control names must be distinct")
    return ParsedConfig(bands, returns, tuple(lengths), purpose, cases, measurement,
                        inconsistent, probe, tuple(worlds), tuple(separation_bands), total)


def _classification(interval):
    return ("empty" if interval is None else "singleton" if interval.is_singleton else
            "unbounded" if interval.lower is None or interval.upper is None else "bounded_nonsingleton")


def _support(support):
    return "|".join(sorted(support))


def _endpoint(value, infinity):
    return infinity if value is None else str(value)


def _world_json(world):
    return {"value": str(world.value), "cost": str(world.cost), "threshold": str(world.threshold)}


def _record_row(record_id, band_id, joint):
    value, cost, theta = joint.value_projection(), joint.cost_projection(), joint.threshold_projection()
    varying = joint.varying_cost_projection()
    witness = joint.witness()
    relation = ("same" if value == varying else "shared_empty_varying_nonempty" if value is None and varying is not None
                else "different_nonempty")
    return {
        "record_id": record_id, "band_id": band_id,
        "cost_lower": str(joint.band.lower), "cost_upper": str(joint.band.upper), "budget": str(joint.band.budget),
        "record_length": len(joint.observations),
        "observations_json": json.dumps([{"return": str(o.return_value), "action": o.action} for o in joint.observations], separators=(",", ":")),
        "constraint_lower_theta": _endpoint(joint.lower_threshold, "-inf"),
        "constraint_upper_theta": _endpoint(joint.upper_threshold, "inf"),
        "joint_empty": int(joint.empty), "contradiction": joint.contradiction or "",
        "value_projection": format_interval(value), "value_class": _classification(value),
        "cost_projection": format_interval(cost), "cost_class": _classification(cost),
        "threshold_projection": format_interval(theta), "threshold_class": _classification(theta),
        "varying_cost_value_projection": format_interval(varying), "varying_value_class": _classification(varying),
        "shared_varying_relation": relation,
        "witness_value": "" if witness is None else str(witness.value),
        "witness_cost": "" if witness is None else str(witness.cost),
    }


def _counts(rows):
    shared = Counter(row["value_class"] for row in rows)
    varying = Counter(row["varying_value_class"] for row in rows)
    cost = Counter(row["cost_class"] for row in rows)
    theta = Counter(row["threshold_class"] for row in rows)
    relations = Counter(row["shared_varying_relation"] for row in rows)
    return {
        "records": len(rows), "shared_nonempty": len(rows) - shared["empty"], "shared_empty": shared["empty"],
        "varying_nonempty": len(rows) - varying["empty"], "varying_empty": varying["empty"],
        "same_value_projection": relations["same"], "different_value_projection": len(rows) - relations["same"],
        "shared_empty_varying_nonempty": relations["shared_empty_varying_nonempty"],
        "different_nonempty_value_projection": relations["different_nonempty"],
        "value_singleton": shared["singleton"], "value_unbounded": shared["unbounded"],
        "value_bounded": shared["singleton"] + shared["bounded_nonsingleton"],
        "cost_singleton": cost["singleton"], "threshold_singleton": theta["singleton"],
        "shared_value_classes": dict(sorted(shared.items())),
        "varying_value_classes": dict(sorted(varying.items())),
        "shared_cost_classes": dict(sorted(cost.items())),
        "shared_threshold_classes": dict(sorted(theta.items())),
        "contradiction_categories": dict(sorted(Counter(row["contradiction"] for row in rows if row["joint_empty"]).items())),
    }


def _window_row(label, source, band, purpose):
    window = separation_window(band, purpose)
    worlds = equivalent_worlds(band, purpose)
    return {
        "band_id": label, "source": source, "cost_lower": str(band.lower), "cost_upper": str(band.upper),
        "budget": str(band.budget), "cost_width": str(band.upper - band.lower), "purpose_value": str(purpose),
        "window": format_interval(window), "window_exists": int(window is not None),
        "lower": "" if window is None else str(window.lower), "upper": "" if window is None else str(window.upper),
        "lower_closed": "" if window is None else int(window.lower_closed),
        "upper_closed": "" if window is None else int(window.upper_closed),
        "zero_in_window": int(window is not None and window.contains(0)),
        "equivalent_material_cost": "" if worlds is None else str(worlds[0].cost),
        "equivalent_purpose_cost": "" if worlds is None else str(worlds[1].cost),
        "equivalent_threshold": "" if worlds is None else str(worlds[0].threshold),
    }


def _support_rows(label, source, band, purpose, configured_returns):
    boundaries = {r for r in (Fraction(0), band.lower, band.upper, band.lower - purpose, band.upper - purpose) if r >= 0}
    configured = set(configured_returns)
    window = separation_window(band, purpose)
    rows = []
    for r in sorted(configured | boundaries):
        material, purposed = type_support(band, 0, r), type_support(band, purpose, r)
        rows.append({
            "band_id": label, "source": source, "cost_lower": str(band.lower), "cost_upper": str(band.upper),
            "purpose_value": str(purpose), "return": str(r), "configured_return": int(r in configured),
            "mathematical_boundary": int(r in boundaries), "material_support": _support(material),
            "purpose_support": _support(purposed), "common_support": _support(material & purposed),
            "guaranteed_separation": int(material == frozenset(("N",)) and purposed == frozenset(("D",))),
            "in_exact_window": int(window is not None and window.contains(r)),
        })
    return rows


def _examples(parsed):
    examples = {name: joint_json(joint) for name, joint in parsed.cases.items()}
    main = parsed.cases["main"]
    reading = parsed.measurement
    measured = main.measure_cost(reading.reading, reading.error)
    examples["measurement"] = joint_json(measured)
    examples["exact_threshold_measured"] = joint_json(parsed.cases["exact_threshold"].measure_cost(reading.reading, reading.error))
    reading = parsed.inconsistent_measurement
    examples["measurement_contradiction"] = joint_json(main.measure_cost(reading.reading, reading.error))
    for action in ("D", "N"):
        examples[f"new_probe_{action}"] = joint_json(main.with_observation(Observation(parsed.new_return_probe, action)))
    worlds = parsed.worlds
    examples["equivalent_worlds"] = {
        "worlds": [_world_json(world) for world in worlds],
        "admissible_in_main_band": all(admissible(world, main.band) for world in worlds),
        "equal_thresholds": worlds[0].threshold == worlds[1].threshold,
        "compatible_with_main_record": [main.contains(world.value, world.cost) for world in worlds],
        "new_probe_return": str(parsed.new_return_probe),
        "new_probe_supports": [_support(world_support(world, parsed.new_return_probe)) for world in worlds],
        "survive_each_possible_probe_action": {
            action: all(main.with_observation(Observation(parsed.new_return_probe, action)).contains(world.value, world.cost)
                        for world in worlds) for action in ("D", "N")},
        "scope": "Equal thresholds imply equal utility differences for every real return; these are alternative admissible worlds.",
    }
    examples["separation_controls"] = [
        {**_window_row(name, "control", band, parsed.purpose_value),
         "zero_material_support": _support(type_support(band, 0, 0)),
         "zero_purpose_support": _support(type_support(band, parsed.purpose_value, 0))}
        for name, band in parsed.separation_bands]
    return examples


def build(config):
    """Return summary, exact record rows, support rows, and window rows.

    Classification counts come from the enumerated records.  No category
    count is used as a target or substituted for the computed result.
    """
    parsed = validate(config)
    choices = tuple(Observation(r, action) for r in parsed.returns for action in ("D", "N"))
    records, support_rows, windows, band_summaries = [], [], [], []
    for band_id, band in enumerate(parsed.bands, 1):
        start = len(records)
        for length in parsed.record_lengths:
            for observations in product(choices, repeat=length):
                joint = identify(band, observations)
                records.append(_record_row(len(records) + 1, band_id, joint))
        band_summaries.append({"band_id": band_id, "cost_lower": str(band.lower), "cost_upper": str(band.upper),
                               "budget": str(band.budget), "counts": _counts(records[start:])})
        windows.append(_window_row(str(band_id), "grid", band, parsed.purpose_value))
        support_rows.extend(_support_rows(str(band_id), "grid", band, parsed.purpose_value, parsed.returns))
    for name, band in parsed.separation_bands:
        windows.append(_window_row(name, "control", band, parsed.purpose_value))
        support_rows.extend(_support_rows(name, "control", band, parsed.purpose_value, parsed.returns))
    counts = _counts(records)
    summary = {
        "model": MODEL, "status": "ok", "description": config["description"], "assumptions": config["assumptions"],
        "observation_model": "Announced nonnegative return and actor D/N action only; actual delivery expenditure and realized net cash are unobserved.",
        "total_records": len(records), "cost_band_count": len(parsed.bands), "observation_choices": len(choices),
        "record_lengths": list(parsed.record_lengths), "purpose_value": str(parsed.purpose_value),
        "counts": counts, "by_cost_band": band_summaries,
        "support_rows": len(support_rows), "window_rows": len(windows),
        "separation_grid_bands_with_window": sum(row["window_exists"] for row in windows if row["source"] == "grid"),
        "examples": _examples(parsed),
        "consistency_checks": {
            "declared_work_count_matches": len(records) == parsed.total_records,
            "nonempty_shared_and_varying_projections_coincide": counts["different_nonempty_value_projection"] == 0,
            "separation_supports_match_exact_window": all(row["guaranteed_separation"] == row["in_exact_window"] for row in support_rows),
            "window_exists_iff_width_less_than_p": all(bool(row["window_exists"]) == (Fraction(row["cost_width"]) < parsed.purpose_value) for row in windows),
        },
        "scope": [
            "A single c and a single v explain all observations in a shared joint set; marginal intervals must not be multiplied into a rectangular identified set.",
            "Context-specific costs are a separately labeled alternative assumption; they can fit some return-order reversals rejected by shared costs.",
            "Empty intervals are JSON null. Infinite endpoints inside a nonempty interval are null with an open endpoint flag; these have different meanings.",
            "Finite-grid category counts are synthetic design counts, not empirical frequencies, probabilities, or proofs over all returns.",
            "Exact algebra determines the continuous joint set and intervention windows. The independent literal-utility oracle checks the declared input cases using finite breakpoint partitions.",
            "The equal-threshold invariance and universal impossibility claim are analytical statements, not extrapolations from configured return probes.",
            "No learned motivation, noisy empirical inference, competitive survival, or population dynamics is claimed.",
        ],
    }
    if not all(summary["consistency_checks"].values()):
        summary["status"] = "consistency_check_failure"
    return summary, records, support_rows, windows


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
        if width + header_size >= SHARD_BYTES:
            raise ValueError("individual robust-identification CSV row exceeds shard limit")
        if size + width >= SHARD_BYTES:
            parts[f"{label}-{len(parts) + 1:02d}.csv"] = "".join(lines)
            lines, size = [header], header_size
        lines.append(line)
        size += width
    parts[f"{label}-{len(parts) + 1:02d}.csv"] = "".join(lines)
    return parts


def _clip_polygon(polygon, coefficient_c, coefficient_v, bound):
    """Clip a rational polygon by coefficient_c*c + coefficient_v*v <= bound."""
    if not polygon:
        return []
    result = []
    previous = polygon[-1]
    previous_margin = coefficient_c * previous[0] + coefficient_v * previous[1] - bound
    for current in polygon:
        margin = coefficient_c * current[0] + coefficient_v * current[1] - bound
        if (previous_margin <= 0) != (margin <= 0):
            weight = previous_margin / (previous_margin - margin)
            result.append(tuple(previous[i] + weight * (current[i] - previous[i]) for i in (0, 1)))
        if margin <= 0:
            result.append(current)
        previous, previous_margin = current, margin
    return result


def _joint_polygon(joint, vmax):
    if joint.empty:
        return []
    band = joint.effective_band
    polygon = [(band.lower, Fraction(0)), (band.upper, Fraction(0)), (band.upper, vmax), (band.lower, vmax)]
    if joint.lower_threshold is not None:
        polygon = _clip_polygon(polygon, -1, 1, -joint.lower_threshold)
    if joint.upper_threshold is not None:
        polygon = _clip_polygon(polygon, 1, -1, joint.upper_threshold)
    return polygon


def _interval_from_json(value):
    return None if value is None else Interval(value["lower"], value["upper"], value["lower_closed"], value["upper_closed"])


def _svg(config, summary):
    """Draw joint dependence, a measured-cost restriction, and projections.

    Polygons are clipped with exact rational arithmetic; floating point is
    used only to place SVG coordinates.  If a changed valid fixture is
    unbounded, the visible window and continuation are explicitly labeled.
    """
    parsed = validate(config)
    main = parsed.cases["main"]
    measured = main.measure_cost(parsed.measurement.reading, parsed.measurement.error)
    value = main.value_projection()
    shown_rows = [
        ("Original action record", "main", "#527fae"),
        ("Add D at new return", "new_probe_D", "#527fae"),
        ("Add N at new return", "new_probe_N", "#527fae"),
        ("Independent cost reading", "measurement", "#007f75"),
        ("Exact threshold only", "exact_threshold", "#9362a2"),
        ("Threshold + cost reading", "exact_threshold_measured", "#007f75"),
        ("Known cost control", "known_cost", "#b36a2d"),
    ]
    intervals = [_interval_from_json(summary["examples"][key]["value_projection"]) for _, key, _ in shown_rows]
    finite_endpoints = [endpoint for interval in intervals if interval is not None for endpoint in (interval.lower, interval.upper) if endpoint is not None]
    vmax = max([Fraction(1), main.band.upper, *finite_endpoints])
    any_unbounded = any(interval is not None and interval.upper is None for interval in intervals)
    if any_unbounded:
        vmax += 1
    cmax = main.band.upper
    left, top, width, height = 88, 142, 480, 440

    def x(c):
        return left + float(c / cmax) * width

    def y(v):
        return top + height - float(v / vmax) * height

    def polygon(joint, color, opacity):
        points = _joint_polygon(joint, vmax)
        if not points:
            return []
        unique = list(dict.fromkeys(points))
        if len(unique) == 1:
            c, v = unique[0]
            return [f'<circle cx="{x(c):.2f}" cy="{y(v):.2f}" r="5" fill="{color}"/>']
        if len(unique) == 2:
            (c1, v1), (c2, v2) = unique
            return [f'<line x1="{x(c1):.2f}" y1="{y(v1):.2f}" x2="{x(c2):.2f}" y2="{y(v2):.2f}" stroke="{color}" stroke-width="3"/>']
        coordinates = " ".join(f"{x(c):.2f},{y(v):.2f}" for c, v in points)
        return [f'<polygon points="{coordinates}" fill="{color}" fill-opacity="{opacity}" stroke="{color}" stroke-width="2.5"/>']

    parts = ['<svg xmlns="http://www.w3.org/2000/svg" width="1240" height="900" viewBox="0 0 1240 900">',
             '<rect width="1240" height="900" fill="#ffffff"/>',
             '<defs><marker id="arrow" viewBox="0 0 10 10" refX="8" refY="5" markerWidth="7" markerHeight="7" orient="auto-start-reverse"><path d="M 0 0 L 10 5 L 0 10 z" fill="#233c50"/></marker></defs>',
             '<g font-family="sans-serif" fill="#233c50">',
             '<text x="34" y="38" font-size="25" font-weight="bold">A behavioral threshold does not fix the intrinsic value</text>',
             '<text x="34" y="68" font-size="15">One unknown shared cost; announced returns and D/N actions observed; ties included.</text>',
             '<text x="88" y="108" font-size="19" font-weight="bold">Joint feasible set of (c, v)</text>',
             '<text x="680" y="108" font-size="19" font-weight="bold">Exact projections onto v</text>']
    observations_label = "; ".join(f"{o.action} at r={o.return_value}" for o in main.observations)
    if not observations_label:
        observations_label = "no observed actions"
    if len(observations_label) <= 68:
        parts.append(f'<text x="88" y="130" font-size="12">Record: {escape(observations_label)}</text>')
    else:
        parts.append(f'<text x="88" y="130" font-size="12">Record: {len(main.observations)} retained action observations</text>')
    for index in range(5):
        c, v = cmax * index / 4, vmax * index / 4
        parts.extend([
            f'<line x1="{x(c):.2f}" y1="{top}" x2="{x(c):.2f}" y2="{top + height}" stroke="#e7edf3"/>',
            f'<text x="{x(c):.2f}" y="{top + height + 24}" text-anchor="middle" font-size="13">{c}</text>',
            f'<line x1="{left}" y1="{y(v):.2f}" x2="{left + width}" y2="{y(v):.2f}" stroke="#e7edf3"/>',
            f'<text x="{left - 13}" y="{y(v) + 5:.2f}" text-anchor="end" font-size="13">{v}</text>',
        ])
    parts.extend(polygon(main, "#527fae", "0.28"))
    parts.extend(polygon(measured, "#007f75", "0.72"))
    for band, color in ((main.effective_band, "#527fae"), (measured.effective_band, "#007f75")):
        if band is not None:
            for c in sorted({band.lower, band.upper}):
                parts.append(f'<line x1="{x(c):.2f}" y1="{top}" x2="{x(c):.2f}" y2="{top + height}" stroke="{color}" stroke-dasharray="5 5" opacity="0.65"/>')
    parts.extend([
        f'<line x1="{left}" y1="{top + height}" x2="{left + width + 15}" y2="{top + height}" stroke="#233c50" stroke-width="1.7" marker-end="url(#arrow)"/>',
        f'<line x1="{left}" y1="{top + height}" x2="{left}" y2="{top - 14}" stroke="#233c50" stroke-width="1.7" marker-end="url(#arrow)"/>',
        f'<text x="{left + width / 2}" y="{top + height + 52}" text-anchor="middle" font-size="16">Cost c</text>',
        f'<text x="{left - 60}" y="{top + height / 2}" transform="rotate(-90 {left - 60} {top + height / 2})" text-anchor="middle" font-size="16">Intrinsic value v</text>',
    ])
    if main.empty:
        parts.append(f'<text x="{left + 30}" y="{top + 80}" font-size="20">&#8709; empty joint set</text>')
    elif value.upper is None:
        parts.append(f'<text x="{left + 30}" y="{top + 22}" font-size="13">Continues upward without bound &#8593;</text>')
    else:
        parts.append(f'<text x="{left + 20}" y="{top + 24}" font-size="13">Entire bounded joint set shown</text>')
    legend_y = 660
    parts.extend([
        f'<rect x="88" y="{legend_y - 15}" width="18" height="18" fill="#527fae" fill-opacity="0.4"/>',
        f'<text x="117" y="{legend_y}" font-size="14">Original cost band and action inequalities</text>',
        f'<rect x="88" y="{legend_y + 15}" width="18" height="18" fill="#007f75" fill-opacity="0.8"/>',
        f'<text x="117" y="{legend_y + 30}" font-size="14">After an independent bounded cost reading</text>',
    ])
    original_theta = format_interval(main.threshold_projection())
    effective = measured.effective_band
    measured_band = "empty" if effective is None else format_interval(Interval(effective.lower, effective.upper))
    parts.extend([
        f'<text x="88" y="725" font-size="14">Threshold range from choices: {escape(original_theta)}</text>',
        f'<text x="88" y="750" font-size="14">Reading {parsed.measurement.reading}, error &#177;{parsed.measurement.error}: cost {escape(measured_band)}</text>',
    ])
    projection_left, projection_width = 700, 360

    def px(v):
        return projection_left + float(v / vmax) * projection_width

    for index in range(5):
        v = vmax * index / 4
        parts.append(f'<line x1="{px(v):.2f}" y1="137" x2="{px(v):.2f}" y2="690" stroke="#e7edf3"/>')
        parts.append(f'<text x="{px(v):.2f}" y="715" text-anchor="middle" font-size="13">{v}</text>')
    for index, ((label, key, color), interval) in enumerate(zip(shown_rows, intervals)):
        row_y = 179 + index * 75
        parts.append(f'<text x="680" y="{row_y - 21}" font-size="14">{escape(label)}</text>')
        if interval is None:
            parts.append(f'<text x="700" y="{row_y + 5}" font-size="16">&#8709; empty set</text>')
        else:
            end = vmax if interval.upper is None else interval.upper
            parts.append(f'<line x1="{px(interval.lower):.2f}" y1="{row_y}" x2="{px(end):.2f}" y2="{row_y}" stroke="{color}" stroke-width="7"/>')
            parts.append(f'<circle cx="{px(interval.lower):.2f}" cy="{row_y}" r="5" fill="{color}"/>')
            if interval.upper is None:
                parts.append(f'<path d="M {px(end) - 8:.2f} {row_y - 8} L {px(end) + 5:.2f} {row_y} L {px(end) - 8:.2f} {row_y + 8}" fill="none" stroke="{color}" stroke-width="3"/>')
            else:
                parts.append(f'<circle cx="{px(end):.2f}" cy="{row_y}" r="5" fill="{color}"/>')
            parts.append(f'<text x="1090" y="{row_y + 5}" font-size="13" fill="{color}">{escape(format_interval(interval))}</text>')
    parts.append('<text x="880" y="750" text-anchor="middle" font-size="16">Intrinsic value v</text>')
    if any_unbounded:
        parts.append(f'<text x="34" y="797" font-size="13">Unbounded sets have arrows. The displayed value-axis window ends at {vmax}; this is not an inferred upper bound.</text>')
    else:
        parts.append('<text x="34" y="797" font-size="14">The diagonal band retains dependence: a value and a cost can each be marginally possible yet jointly impossible.</text>')
    parts.extend([
        '<text x="34" y="828" font-size="14">The cost reading adds a different information source. Its stated precision is an assumption, not a free or observed resource.</text>',
        '<text x="34" y="859" font-size="13">Synthetic exact model; fixed utility normalization; no inference about competitive survival or empirical motives.</text>',
        '</g></svg>',
    ])
    return "\n".join(parts) + "\n"


def _metadata(body):
    raw = body.encode("utf-8")
    return {"bytes": len(raw), "sha256": hashlib.sha256(raw).hexdigest()}


def _fresh_output(output):
    if output.exists() and (not output.is_dir() or any(output.iterdir())):
        raise ValueError("output must be an absent or empty directory; use a fresh path to prevent stale shards")


def run_robust_identification(config_path: Path, output: Path):
    config_path, output = Path(config_path), Path(output)
    if config_path.stat().st_size > MAX_CONFIG_BYTES:
        raise ValueError(f"configuration exceeds {MAX_CONFIG_BYTES} bytes")
    config, raw = load_config(config_path)
    summary, records, supports, windows = build(config)
    _fresh_output(output)
    summary["provenance"] = provenance(raw)
    summary["provenance"]["model_version"] = MODEL
    root = Path(__file__).resolve().parent.parent
    source_paths = [
        "competition_purpose/robust_identification.py", "competition_purpose/robust_identification_runner.py",
        "competition_purpose/identification.py", "competition_purpose/runner.py", "competition_purpose/__init__.py",
        "docs/analysis/robust-objective-identification-protocol.md",
        "tests/robust_identification_oracle.py", "tests/test_robust_identification.py",
    ]
    summary["provenance"]["source_files_sha256"] = {
        name: hashlib.sha256((root / name).read_bytes()).hexdigest()
        for name in source_paths if (root / name).is_file()}
    summary["provenance"]["unavailable_source_files"] = [name for name in source_paths if not (root / name).is_file()]
    artifacts = {
        **_csv_parts("records", records), **_csv_parts("supports", supports),
        **_csv_parts("separation-windows", windows), "joint-cost-value.svg": _svg(config, summary),
    }
    summary["artifacts"] = {name: _metadata(body) for name, body in sorted(artifacts.items())}
    summary["artifact_manifest"] = "artifact-manifest.json"
    artifacts["summary.json"] = json.dumps(summary, indent=2, sort_keys=True, allow_nan=False) + "\n"
    manifest = {
        "model": MODEL, "hash_algorithm": "sha256",
        "files": {name: _metadata(body) for name, body in sorted(artifacts.items())},
        "self_hash": "The manifest does not hash itself, avoiding a circular digest.",
    }
    artifacts["artifact-manifest.json"] = json.dumps(manifest, indent=2, sort_keys=True, allow_nan=False) + "\n"
    if any(len(body.encode("utf-8")) >= SHARD_BYTES for body in artifacts.values()):
        raise ValueError("robust-identification artifact must be smaller than 90000 bytes")
    # Configuration, workload, computation, serialization, output guard and
    # all size checks finish before the first write.  No obsolete files are
    # silently retained, replaced, or removed from a previous run.
    _fresh_output(output)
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
        summary = run_robust_identification(arguments.config, arguments.output)
    except (ValueError, OSError) as exc:
        parser.exit(2, f"robust-identification: {exc}\n")
    print(json.dumps({"status": summary["status"], "total_records": summary["total_records"],
                      "shared_nonempty": summary["counts"]["shared_nonempty"],
                      "shared_empty": summary["counts"]["shared_empty"],
                      "separation_bands_with_window": summary["separation_grid_bands_with_window"]}, sort_keys=True))
    return 0 if summary["status"] == "ok" else 1


if __name__ == "__main__":
    raise SystemExit(main())
