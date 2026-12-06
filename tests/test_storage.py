"""Independent finite-action checks for the delayed common storage upgrade."""

import csv
from dataclasses import replace
from itertools import product
import json
from pathlib import Path
import tempfile
import unittest
import xml.etree.ElementTree as ET

from competition_purpose.__main__ import main
from competition_purpose.investment import InvestmentWorld, solve_allocation
from competition_purpose.storage import Upgrade, fixed_income_check, replay, solve_storage, transition
from competition_purpose.storage_runner import run_storage, validate

ROOT = Path(__file__).resolve().parents[1]


def world(**changes):
    default = dict(name="mini", initial_resources=2, initial_capability=1, base_income=1,
                   income_per_capability=1, maintenance=1, research_cost=1, research_limit=1,
                   capability_caps=(2, 3, 3), storage_caps=(2, 3, 3))
    return InvestmentWorld(**(default | changes))


def independent_oracle(w, horizon, q, offer):
    """Enumerate all goals >= q, every research action and purchase date explicitly."""
    finals = set()

    def visit(t, stock, ability, date, paid_goals):
        if t == horizon:
            finals.add((stock, ability, date is not None, paid_goals))
            return
        before_payments = stock + w.base_income + w.income_per_capability * ability
        for research in range(w.research_limit + 1):
            if ability + research > w.capability_caps[t]:
                continue
            for purchase in (False, True) if offer and date is None else (False,):
                obligations = w.maintenance + w.research_cost * research
                if purchase:
                    obligations += offer.price
                for spending in range(q, before_payments - obligations + 1):
                    left = before_payments - obligations - spending
                    current_cap = w.storage_caps[t]
                    if current_cap is not None:
                        if date is not None:
                            current_cap += offer.added_capacity
                        left = min(left, current_cap)
                    visit(t + 1, left, ability + research, t if purchase else date, paid_goals + spending)

    visit(0, w.initial_resources, w.initial_capability, None, 0)
    return finals


class StorageOptimizerTest(unittest.TestCase):
    def test_exact_pareto_and_capability_floors_against_independent_oracle(self):
        specs = [
            world(), world(storage_caps=(2, 2, 2)), world(maintenance=2),
            world(research_cost=2), world(research_limit=2, capability_caps=(3, 4, 4)),
            world(initial_resources=0, storage_caps=(0, 0, 0)),
            world(base_income=0, income_per_capability=0), world(storage_caps=(2, 2, 5)),
        ]
        for w, t, q, offer in product(specs, (1, 2, 3), (0, 1, 2), (None, Upgrade(0, 1), Upgrade(2, 3))):
            with self.subTest(w=w, t=t, q=q, offer=offer):
                oracle = independent_oracle(w, t, q, offer)
                physical = {(r, k) for r, k, _, _ in oracle}
                nondominated = {(r, k) for r, k in physical if not any(
                    rr >= r and kk >= k and (rr, kk) != (r, k) for rr, kk in physical)}
                solved = solve_storage(w, offer, t, q)
                self.assertEqual({(a.resources, a.capability) for a in solved.pareto_frontier}, nondominated)
                for kfloor, bought in product(range(max(w.capability_caps) + 2), (None, True, False)):
                    expected = max(((r, k) for r, k, b, _ in oracle if k >= kfloor and (bought is None or b == bought)),
                                   default=None)
                    outcome = solved.best(kfloor, purchased=bought)
                    self.assertEqual(None if outcome is None else (outcome.resources, outcome.capability), expected)

    def test_all_100_legacy_cases_reproduce_without_offer(self):
        config = json.loads((ROOT / "configs/investment_frontier.json").read_bytes())
        count = 0
        for spec, horizon, q in product(config["worlds"], config["horizons"], config["goal_floors"]):
            w = InvestmentWorld(**spec)
            old = solve_allocation(w, horizon, q)
            new = solve_storage(w, None, horizon, q)
            self.assertEqual({(o.resources, o.capability, o.research_actions) for o in old.terminal_outcomes},
                             {(o.resources, o.capability, o.research_actions) for o in new.terminal_outcomes})
            self.assertTrue(all(o.purchase_round is None for o in new.terminal_outcomes))
            count += 1
        self.assertEqual(count, 100)

    def test_purchase_round_clipping_and_future_only_activation(self):
        w = world(initial_resources=4, capability_caps=(1, 1, 1), storage_caps=(4, 4, 4))
        steps = replay(w, Upgrade(0, 8), (0, 0, 0), 0, 1)
        self.assertEqual([s.storage_cap_used for s in steps], [4, 12, 12])
        self.assertEqual([s.resources_after for s in steps], [4, 5, 6])
        self.assertEqual([s.discarded for s in steps], [1, 0, 0])
        last = replay(w, Upgrade(0, 8), (0, 0, 0), 0, 3)
        self.assertEqual([s.storage_cap_used for s in last], [4, 4, 4])
        self.assertEqual(last[-1].resources_after, 4)

    def test_pending_and_unpurchased_states_do_not_merge(self):
        w = world(initial_resources=2, capability_caps=(1, 1, 1), storage_caps=(2, 2, 2))
        one = solve_storage(w, Upgrade(0, 2), 1, 0)
        self.assertEqual(one.states_per_round, (1, 2))
        self.assertEqual({(a.resources, a.capability, a.purchase_round) for a in one.terminal_outcomes},
                         {(2, 1, None), (2, 1, 1)})
        self.assertIsNone(one.best().purchase_round)
        two = solve_storage(w, Upgrade(0, 2), 2, 0)
        self.assertEqual((two.best().resources, two.best().purchase_round), (3, 1))

    def test_affordability_and_tie_vs_optimality(self):
        w = world(initial_resources=4, capability_caps=(1, 1, 1), storage_caps=(4, 4, 4))
        for price, expected in ((1, (5, 4)), (2, (4, 4)), (4, (2, 4)), (6, (None, 4))):
            solution = solve_storage(w, Upgrade(price, 4), 2, 0)
            buy, decline = solution.best(purchased=True), solution.best(purchased=False)
            self.assertEqual((None if buy is None else buy.resources, decline.resources), expected)
            self.assertEqual(solution.purchase_feasible_rounds, () if price == 6 else (1, 2))
        with self.assertRaisesRegex(ValueError, "exceed available"):
            replay(w, Upgrade(6, 4), (0,), 0, 1)
        with self.assertRaisesRegex(ValueError, "already purchased"):
            transition(w, Upgrade(1, 4), 1, 4, 1, True, 0, 0, True)

    def test_zero_endpoint_and_affordable_prefix_that_cannot_finish(self):
        w = world(initial_resources=1, base_income=0, income_per_capability=1, maintenance=1,
                  capability_caps=(1, 1, 1), storage_caps=(1, 1, 1))
        self.assertEqual(solve_storage(w, Upgrade(0, 2), 1, 1).best().resources, 0)
        failed = solve_storage(w, Upgrade(0, 2), 2, 1)
        self.assertEqual(failed.purchase_feasible_rounds, (1,))
        self.assertIsNone(failed.best())

    def test_work_budget_exhaustion_fails_instead_of_approximating(self):
        for limit in ({"max_states": 1}, {"max_transitions": 1}):
            with self.assertRaisesRegex(ValueError, "budget exceeded"):
                solve_storage(world(), Upgrade(0, 4), 3, 0, **limit)
        w = replace(world(), storage_caps=(2, None, None))
        with self.assertRaisesRegex(ValueError, "requires finite"):
            solve_storage(w, Upgrade(0, 1), 2, 0)

    def test_fixed_income_formula_against_independent_scalar_walk(self):
        for store, surplus, price, extra, remaining in product(range(5), range(4), range(8), (1, 3), range(5)):
            for q in range(surplus + 1):
                usable = store + surplus - q
                expected = None
                if usable >= price:
                    expected = min(store, usable - price)
                    for _ in range(remaining):
                        expected = min(store + extra, expected + surplus - q)
                observed = fixed_income_check(store, surplus, q, price, extra, remaining)
                self.assertEqual(observed["terminal_with_purchase"], expected)
                if expected is not None:
                    drawdown = max(0, price - (surplus - q))
                    self.assertEqual(observed["terminal_advantage_sign"],
                                     ((remaining * (surplus - q) > drawdown) -
                                      (remaining * (surplus - q) < drawdown)))
        with self.assertRaisesRegex(ValueError, "goal floor"):
            fixed_income_check(4, 1, 2, 0, 4, 2)


class StorageArtifactsTest(unittest.TestCase):
    def test_cli_grid_replay_witness_ledgers_and_negative_results(self):
        config = ROOT / "configs/removable_storage.json"
        with tempfile.TemporaryDirectory() as directory:
            first, second = Path(directory) / "first", Path(directory) / "second"
            self.assertEqual(main(["storage", "--config", str(config), "--output", str(first)]), 0)
            self.assertEqual(run_storage(config, second)["case_count"], 132)
            for path in first.iterdir():
                self.assertEqual(path.read_bytes(), (second / path.name).read_bytes())
            with (first / "frontier.csv").open() as handle:
                rows = list(csv.DictReader(handle))
            with (first / "endpoints.csv").open() as handle:
                endpoints = list(csv.DictReader(handle))
            with (first / "witnesses.csv").open() as handle:
                witnesses = list(csv.DictReader(handle))
            self.assertEqual(len(rows), 132)
            self.assertEqual(sum(r["upgrade_price"] == "" for r in rows), 12)
            self.assertEqual(sum(r["cost_class"] == "undefined_infeasible" for r in rows), 22)
            offered_q1 = [r for r in rows if r["goal_floor"] == "1" and r["upgrade_price"] != ""]
            self.assertEqual(sum(r["cost_class"] == "positive" for r in offered_q1), 26)
            self.assertEqual(sum(r["cost_class"] == "zero" for r in offered_q1), 14)
            by_id = {}
            for step in witnesses:
                cash_left = sum(int(step[k]) for k in ("resources_before", "income"))
                cash_paid = sum(int(step[k]) for k in ("maintenance", "research_spending", "upgrade_spending",
                                                       "goal_spending", "discarded", "resources_after"))
                self.assertEqual(cash_left, cash_paid)
                self.assertLessEqual(int(step["resources_after"]), int(step["storage_cap_used"]))
                by_id.setdefault(step["witness_id"], []).append(step)
            for endpoint in endpoints:
                history = by_id[endpoint["witness_id"]]
                self.assertEqual(len(history), int(endpoint["horizon"]))
                bought = [s for s in history if s["upgrade_purchased"] == "True"]
                self.assertEqual([s["round"] for s in bought],
                                 [endpoint["purchase_round"]] if endpoint["purchase_round"] else [])
                self.assertEqual(history[-1]["resources_after"], endpoint["terminal_resources"])
                self.assertEqual(history[-1]["capability_after"], endpoint["terminal_capability"])
                for step in history:
                    self.assertEqual(step["upgrade_active_at_opening"] == "True",
                                     bool(bought and int(step["round"]) > int(bought[0]["round"])))
            ET.parse(first / "frontier.svg")

    def test_strict_config_schema_and_description(self):
        data = json.loads((ROOT / "configs/removable_storage.json").read_bytes())
        for wrong in (True, 1.0, "1", 2):
            with self.assertRaisesRegex(ValueError, "schema_version"):
                validate(data | {"schema_version": wrong})
        with self.assertRaisesRegex(ValueError, "description"):
            validate(data | {"description": 42})

    def test_bad_grid_writes_no_outputs(self):
        data = json.loads((ROOT / "configs/removable_storage.json").read_bytes())
        data["added_capacities"] = [0]
        with tempfile.TemporaryDirectory() as directory:
            path = Path(directory)
            config, output = path / "bad.json", path / "out"
            config.write_text(json.dumps(data))
            with self.assertRaisesRegex(ValueError, "positive"):
                run_storage(config, output)
            self.assertFalse(output.exists())


if __name__ == "__main__":
    unittest.main()
