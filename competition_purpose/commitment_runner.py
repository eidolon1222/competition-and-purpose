"""Publish deterministic, factored evidence for the complete commitment grid."""

from __future__ import annotations

from collections import Counter
import csv
import html
from io import StringIO
from itertools import product
from pathlib import Path

from .commitment import Contract, Game, Objective, PROJECT, solve
from .investment_runner import _ordered_integers
from .runner import load_config, provenance, require_keys, write_json

VERSION = "shared_commitment_v1"
MAX_CASES = 2_000
SHARD_BYTES = 90_000
FLAGS = (
    "fundable_contract", "credible_active_cc", "credible_active_cc_without_active_cc_spe",
    "supports_nonactivation", "supports_active", "supports_active_cc", "supports_strict_offer_and_project_cc",
    "supports_inactive_cc", "supports_both_offers_unfunded", "has_pure_spe",
)


def _records(value, name):
    if type(value) is not list or not value:
        raise ValueError(f"{name} must be a nonempty array")
    return value


def validate(config):
    require_keys(config, {"schema_version", "deposits", "activation_fees", "signals", "reservation_fees",
                          "equal_budgets", "objectives", "profiles"}, {"description"})
    if type(config["schema_version"]) is not int or config["schema_version"] != 1:
        raise ValueError("schema_version must be the integer 1")
    if "description" in config and type(config["description"]) is not str:
        raise ValueError("description must be a string")
    deposits, cfees, rfees, budgets = [
        _ordered_integers(config[key], key) for key in ("deposits", "activation_fees", "reservation_fees", "equal_budgets")
    ]
    signals = []
    for item in _records(config["signals"], "signals"):
        if type(item) is not dict:
            raise ValueError("signal row must be an object")
        require_keys(item, {"detection", "false_positive"}, set())
        signal = Contract(0, 0, **item)
        signals.append((signal.detection, signal.false_positive))
    if len(set(signals)) != len(signals):
        raise ValueError("duplicate signal specifications")
    actors = {}
    if type(config["objectives"]) is not dict:
        raise ValueError("objectives must be an object")
    for name, row in config["objectives"].items():
        if not name or not name.isascii() or not name.isalnum() or type(row) is not dict:
            raise ValueError("objective IDs must be nonempty ASCII alphanumeric symbols")
        require_keys(row, {"cooperation_value", "delivery_value"}, set())
        actors[name] = Objective(**row)
    profiles = []
    for row in _records(config["profiles"], "profiles"):
        if type(row) is not list or len(row) != 2 or any(type(a) is not str or a not in actors for a in row):
            raise ValueError("profile must name exactly two configured objectives")
        profiles.append(tuple(row))
    if len(set(profiles)) != len(profiles):
        raise ValueError("duplicate objective profile")
    if (1 + len(deposits) * len(cfees) * len(signals) * len(rfees)) * len(budgets) * len(profiles) > MAX_CASES:
        raise ValueError(f"commitment grid exceeds {MAX_CASES}-case budget")
    offers = [None, *(Contract(l, c, p, f, r)
                      for l, c, (p, f), r in product(deposits, cfees, signals, rfees))]
    return offers, budgets, actors, profiles, signals


def _bits(values):
    return "".join(str(int(v)) for v in values)


def _pair(values):
    return "|".join("null" if v is None else str(v) for v in values)


def _signal(c):
    return "no_contract" if c is None else f"p={c.detection};f={c.false_positive}"


def _csv_parts(label, rows):
    """Deterministic small, independently parseable CSV shards."""
    if not rows:
        # A custom configuration can have no full pure supports.
        empty = {
            "scenarios": "case_id", "histories": "case_id,offers",
            "continuations": "case_id,offers,project", "witnesses": "case_id,witness_id",
            "outcomes": "case_id,offers,project,delivery",
        }
        return {f"{label}-01.csv": empty[label] + "\n"}
    columns = list(rows[0])
    buf = StringIO()
    writer = csv.DictWriter(buf, fieldnames=columns, lineterminator="\n")
    writer.writeheader()
    header = buf.getvalue()
    parts, rows_in_file = {}, [header]
    used = len(header.encode())
    for row in rows:
        buf.seek(0)
        buf.truncate()
        writer.writerow(row)
        text = buf.getvalue()
        size = len(text.encode())
        if used + size > SHARD_BYTES and len(rows_in_file) > 1:
            parts[f"{label}-{len(parts) + 1:02d}.csv"] = "".join(rows_in_file)
            rows_in_file, used = [header], len(header.encode())
        rows_in_file.append(text)
        used += size
    parts[f"{label}-{len(parts) + 1:02d}.csv"] = "".join(rows_in_file)
    return parts


def _plot(rows, profiles, signals):
    """Plot all offered cases' cooperation shortfall grouped by objective and signal."""
    widths = 206 * len(signals) + 170
    height = 165 + 61 * len(profiles)
    chunks = [f'<svg xmlns="http://www.w3.org/2000/svg" width="{widths}" height="{height}" viewBox="0 0 {widths} {height}" role="img" aria-labelledby="title description">',
              '<title id="title">Credible cooperation does not ensure contract entry</title>',
              '<desc id="description">Rows compare objective profiles, columns signal cases. Each pair reports configurations with feasible funded mutual cooperation at the project stage and those attaining it in some pure subgame-perfect outcome. All grid settings contribute.</desc>',
              f'<rect width="{widths}" height="{height}" fill="white"/>',
              '<g font-family="Arial, Helvetica, sans-serif">']
    def text(x, y, value, size=13, anchor="middle"):
        chunks.append(f'<text x="{x}" y="{y}" text-anchor="{anchor}" font-size="{size}" fill="#17344d">{html.escape(str(value))}</text>')
    text(18, 30, "Credible cooperation does not ensure contract entry", 22, "start")
    text(18, 55, "First count: funded active CC is credible  ·  Second: active CC occurs in some pure SPE", 13, "start")
    text(18, 76, "Each cell reports counts from all offered cases for that column and profile.", 12, "start")
    for i, (p, f) in enumerate(signals):
        text(165 + (i + .5) * 206, 106, f"Hit {p}; false alarm {f}")
    for j, profile in enumerate(profiles):
        yy = 121 + 61 * j
        text(18, yy + 34, " / ".join(profile), 15, "start")
        for i, (p, f) in enumerate(signals):
            current = [r for r in rows if r["objective_profile"] == "/".join(profile)
                       and r["signal"] == f"p={p};f={f}"]
            first = sum(r["credible_active_cc"] for r in current)
            second = sum(r["supports_active_cc"] for r in current)
            xx = 165 + i * 206
            fill = "#e6f4f4" if second else "#eff1f4"
            chunks.append(f'<rect x="{xx}" y="{yy}" rx="7" width="196" height="51" fill="{fill}"/>')
            text(xx + 98, yy + 27, f"{first} → {second}", 17)
            text(xx + 98, yy + 43, f"{len(current)} offered settings", 11)
    text(18, height - 19, "Constructed finite game; support is not an equilibrium prediction or probability.", 12, "start")
    return "\n".join(chunks + ["</g>", "</svg>"]) + "\n"


def _collect(game, case_id):
    solution = solve(game)
    projects = {}; histories, stage, receipts, output = [], [], [], []
    for offer, credible in zip(solution.histories, solution.credible, strict=True):
        prefix = {"case_id": case_id, "offers": _bits(offer)}
        status = game.activation_status(offer)
        histories.append({**prefix, "activation": status, "credible_projects": "|".join(e.actions for e in credible)})
        for eq in credible:
            projects[offer, eq.actions] = eq
            path = game.project(offer, eq.actions)
            stage.append({
                **prefix, "project": eq.actions, "project_material": _pair(path.material),
                "project_utility": _pair(path.utility), "reservation_paid": _pair(path.reservation_paid),
                "activation_paid": _pair(path.activation_paid), "expected_forfeit": _pair(path.expected_forfeit),
                "project_flip_gap": _pair(eq.utility_advantage_vs_unilateral_flip),
                "project_deviation_status": _pair(eq.deviation_status),
            })
    support = Counter()
    strict_active_cc = False
    for ix, witness in enumerate(solution.witnesses, 1):
        chosen = witness.continuation_actions[solution.histories.index(witness.offers)]
        support[witness.offers, chosen] += 1
        project = projects[witness.offers, chosen]
        strict_active_cc |= (
            game.activation_status(witness.offers) == "active" and chosen == "CC"
            and all(s == "strict" for s in witness.deviation_status)
            and all(s == "strict" for s in project.deviation_status)
        )
        receipts.append({
            "case_id": case_id, "witness_id": ix, "offers": _bits(witness.offers), "project": chosen,
            "selected_credible_project_continuations": "|".join(
                f"{_bits(h)}:{a}" for h, a in zip(solution.histories, witness.continuation_actions, strict=True)),
            "offer_flip_gap": _pair(witness.offer_advantage_vs_unilateral_flip),
            "offer_deviation_status": _pair(witness.deviation_status),
        })
    for offer, actions, delivered in solution.unique_outcomes():
        path = game.project(offer, actions)
        material, utility = game.delivery_payoffs(path, delivered)
        output.append({"case_id": case_id, "offers": _bits(offer), "project": actions, "delivery": _bits(delivered),
                       "activation": path.activation_status,
                       "material": _pair(material), "utility": _pair(utility), "material_sum": str(sum(material)),
                       "deliveries": sum(delivered), "supporting_project_witnesses": support[offer, actions]})
    statuses = {game.activation_status(h) for h, _ in support}
    active_cc = any(a == "CC" and game.activation_status(h) == "active" for h, a in support)
    credible_cc = any(a == "CC" and game.activation_status(h) == "active" for h, a in projects)
    flags = {
        "fundable_contract": all(game.can_fund_activation),
        "credible_active_cc": credible_cc,
        "credible_active_cc_without_active_cc_spe": credible_cc and not active_cc,
        "supports_nonactivation": any(s != "active" for s in statuses),
        "supports_active": "active" in statuses,
        "supports_active_cc": active_cc,
        "supports_strict_offer_and_project_cc": strict_active_cc,
        "supports_inactive_cc": any(a == "CC" and game.activation_status(h) != "active" for h, a in support),
        "supports_both_offers_unfunded": "both_offered_not_funded" in statuses,
        "has_pure_spe": bool(support),
    }
    return solution, histories, stage, receipts, output, flags


def run_commitment(config_path: Path, output: Path):
    config, raw = load_config(config_path)
    offers, budgets, actors, profiles, signals = validate(config)
    scenarios, histories, stage, witnesses, outcomes = [], [], [], [], []
    imitation_pool = {}
    for case_number, (contract, budget, profile) in enumerate(product(offers, budgets, profiles), 1):
        case_id = f"g{case_number:04d}"
        game = Game((budget, budget), tuple(actors[name] for name in profile), contract)
        sol, h, p, w, out, flags = _collect(game, case_id)
        histories.extend(h); stage.extend(p); witnesses.extend(w); outcomes.extend(out)
        row = dict(
            case_id=case_id, budget_each=budget, objective_profile="/".join(profile),
            menu_available=contract is not None, signal=_signal(contract),
            deposit=contract.deposit if contract else None,
            activation_fee=contract.activation_fee if contract else None,
            reservation_fee=contract.reservation_fee if contract else None,
            detection=str(contract.detection) if contract else None,
            false_positive=str(contract.false_positive) if contract else None,
            effective_penalty=str(contract.effective_penalty) if contract else None,
            can_offer=_bits(tuple(True in seq for seq in game.offer_options)), can_fund=_bits(game.can_fund_activation),
            optimal_delivery_first=_bits(sol.on_path_delivery_options[0]),
            optimal_delivery_second=_bits(sol.on_path_delivery_options[1]),
            feasible_offer_histories=len(h), credible_project_records=len(p),
            credible_project_selections=sol.credible_selection_count, spe_project_witnesses=len(w),
            unique_outcomes=len(out), **flags,
        )
        scenarios.append(row)
        if profile in (("M", "M"), ("M", "P")):
            imitation_pool.setdefault((contract, budget), {})[profile] = game, sol
    paired = Counter()
    for by_profile in imitation_pool.values():
        if len(by_profile) != 2:
            continue
        x, y = by_profile[("M", "M")], by_profile[("M", "P")]
        if x[0].objectives != (Objective(), Objective()) or y[0].objectives != (
                Objective(), Objective(0, "5/4")):
            continue  # IDs alone do not establish the benchmark comparison.
        paired["comparable_cases"] += 1
        if x[1].histories == y[1].histories and x[1].credible == y[1].credible and x[1].witnesses == y[1].witnesses:
            paired["exact_project_and_offer_support_matches"] += 1
        y_map = {(h, a): y[0].delivery_payoffs(y[0].project(h, a), dl)[0] for h, a, dl in y[1].unique_outcomes()}
        x_map = {(h, a): x[0].delivery_payoffs(x[0].project(h, a), dl)[0] for h, a, dl in x[1].unique_outcomes()}
        if set(x_map) == set(y_map) and all(y_map[key] == (x_map[key][0], x_map[key][1] - 1) for key in x_map):
            paired["same_project_paths_delivery_reduces_second_material_by_one"] += 1

    def tally(rows):
        return {key: sum(row[key] for row in rows) for key in FLAGS}

    tables = {"scenarios": scenarios, "histories": histories, "continuations": stage,
              "witnesses": witnesses, "outcomes": outcomes}
    shards = {name: _csv_parts(name, table) for name, table in tables.items()}
    figures = _plot(scenarios, profiles, signals)
    result = {
        "status": "exact pure subgame-perfect support; no equilibrium-selection or empirical claim",
        "model_version": VERSION, "case_count": len(scenarios), "no_contract_cases": sum(c["signal"] == "no_contract" for c in scenarios),
        "project_payoff_table": PROJECT, "case_flags": tally(scenarios),
        "by_signal": {label: tally([r for r in scenarios if r["signal"] == label])
                      for label in sorted({r["signal"] for r in scenarios})},
        "by_budget": {str(b): tally([r for r in scenarios if r["budget_each"] == b]) for b in budgets},
        "by_profile": {"/".join(p): tally([r for r in scenarios if r["objective_profile"] == "/".join(p)])
                       for p in profiles},
        "offerable_but_not_fundable_contract_cases": sum(r["menu_available"] and r["can_offer"] == "11" and
                                                         not r["fundable_contract"] for r in scenarios),
        "credible_project_continuation_selections": sum(r["credible_project_selections"] for r in scenarios),
        "project_witnesses": len(witnesses), "unique_realized_outcomes_across_cases": len(outcomes),
        "credible_project_records": len(stage), "feasible_offer_histories": len(histories),
        "objective_profiles": {k: {"cooperation_value": str(v.cooperation_value), "delivery_value": str(v.delivery_value)}
                               for k, v in actors.items()},
        "material_imitation_crosscheck": dict(paired),
        "file_index": {k: {"rows": len(tables[k]), "files": sorted(v)} for k, v in shards.items()},
        "encoding": "Offer and delivery bits are ordered player 1 then 2, using 1 for yes. Pair fields use |. "
                    "Null unilateral offer gap means a player cannot take the alternative, not a payoff tie.",
        "scope": [
            "All offers and project actions are common, subject to declared pre-project funding; utility may differ.",
            "Expected material is change in wealth, not level of endowment. Forfeit, activation and reservation "
            "charges exit the system rather than paying a rival. Delivery uses a separate common unit reserve.",
            "Each witness selects one credible pure project Nash at each feasible offer history. Chosen offer "
            "deviations use that same contingency map. Delivery's best-response sets do not depend on history.",
            "The supported outcome counts distinguish reachable offer actions, project, and delivery only; "
            "witness counts do not multiply all off-path delivery choices, and are not probabilities.",
            "A strict offer/project CC flag does not assert strict delivery if either delivery actor is tied, "
            "or unique equilibrium. No alternative offer is uncontested, not a strict inequality.",
            "Complete-information, risk-neutral, stipulated, finite game; no mixed-equilibrium, welfare, "
            "empirical, or population-selection inference.",
        ],
        "provenance": {**provenance(raw), "model_version": VERSION},
    }
    output.mkdir(parents=True, exist_ok=True)
    for tableset in shards.values():
        for name, text in tableset.items():
            (output / name).write_text(text, encoding="utf-8", newline="\n")
    (output / "support.svg").write_text(figures, encoding="utf-8")
    write_json(output / "summary.json", result)
    return result
