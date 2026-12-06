"""Independent tiny-instance enumeration and observable allocation properties."""

import csv
import json
import subprocess
import sys
import tempfile
import unittest
import xml.etree.ElementTree as ET
from pathlib import Path
from unittest.mock import patch

from competition_purpose.investment import InvestmentWorld, replay, solve_allocation, transition
from competition_purpose.investment_runner import run_investment

PROJECT = Path(__file__).resolve().parents[1]


def tiny_world(**updates):
    specification = {
        "name": "tiny", "initial_resources": 2, "initial_capability": 1,
        "base_income": 0, "income_per_capability": 1, "maintenance": 0,
        "research_cost": 1, "research_limit": 1,
        "capability_caps": [3, 3, 3], "storage_caps": [None, None, None],
    }
    specification.update(updates)
    return specification


def exhaustive_oracle(specification, horizon, goal_floor):
    """Independent enumeration, including every affordable g >= q.

    Intentionally does not use a production transition, action generator,
    solver, Pareto filter, or replay helper. Tiny instances keep it exhaustive.
    """
    endpoints = set()

    def enumerate_paths(time, wealth, capacity):
        if time == horizon:
            endpoints.add((wealth, capacity))
            return
        available = wealth + specification["base_income"] + specification["income_per_capability"] * capacity
        for research in range(specification["research_limit"] + 1):
            if capacity + research > specification["capability_caps"][time]:
                continue
            remainder = available - specification["maintenance"] - specification["research_cost"] * research
            for goal in range(goal_floor, remainder + 1):
                next_wealth = remainder - goal
                ceiling = specification["storage_caps"][time]
                if ceiling is not None and next_wealth > ceiling:
                    next_wealth = ceiling
                enumerate_paths(time + 1, next_wealth, capacity + research)

    enumerate_paths(0, specification["initial_resources"], specification["initial_capability"])
    nondominated = {
        endpoint for endpoint in endpoints
        if not any(other != endpoint and other[0] >= endpoint[0] and other[1] >= endpoint[1] for other in endpoints)
    }
    return endpoints, nondominated


def tiny_config(**updates):
    configuration = {"schema_version": 1, "horizons": [1, 2, 3], "goal_floors": [0, 1, 5], "task_count": 4, "worlds": [tiny_world()]}
    configuration.update(updates)
    return configuration


class ExactInvestmentTests(unittest.TestCase):
    def test_exact_frontiers_and_capability_floors_match_independent_full_action_oracle(self):
        specifications = [
            tiny_world(),
            tiny_world(storage_caps=[2, 2, 2]),
            tiny_world(storage_caps=[2, None, None]),
            tiny_world(maintenance=2),
            tiny_world(research_limit=2, capability_caps=[2, 3, 3]),
            tiny_world(initial_resources=0, initial_capability=0, base_income=1, income_per_capability=0, maintenance=1, capability_caps=[0, 0, 0]),
            tiny_world(base_income=1, income_per_capability=0, research_cost=2),
            tiny_world(initial_resources=0, storage_caps=[0, 0, 0]),
        ]
        for specification in specifications:
            world = InvestmentWorld(**specification)
            for horizon in (1, 2, 3):
                for goal_floor in (0, 1, 2):
                    with self.subTest(specification=specification, horizon=horizon, goal_floor=goal_floor):
                        endpoints, expected_frontier = exhaustive_oracle(specification, horizon, goal_floor)
                        solved = solve_allocation(world, horizon, goal_floor)
                        actual_frontier = {(outcome.resources, outcome.capability) for outcome in solved.pareto_frontier}
                        self.assertEqual(actual_frontier, expected_frontier)
                        self.assertEqual(solved.feasible, bool(endpoints))
                        for capability_floor in range(max(specification["capability_caps"]) + 2):
                            expected = max((wealth for wealth, capacity in endpoints if capacity >= capability_floor), default=None)
                            outcome = solved.best(capability_floor)
                            self.assertEqual(None if outcome is None else outcome.resources, expected)

    def test_every_exportable_witness_balances_resources_and_obeys_limits(self):
        world = InvestmentWorld(**tiny_world(initial_resources=4, income_per_capability=2, maintenance=1, research_cost=2, storage_caps=[4, 4, None]))
        for goal_floor in (0, 1, 2, 3):
            solved = solve_allocation(world, 3, goal_floor)
            for outcome in solved.terminal_outcomes:
                steps = replay(world, outcome.research_actions, goal_floor)
                self.assertEqual((steps[-1].resources_after, steps[-1].capability_after), (outcome.resources, outcome.capability))
                for index, step in enumerate(steps):
                    self.assertEqual(step.resources_before + step.income, step.maintenance + step.research_spending + step.goal_spending + step.discarded + step.resources_after)
                    self.assertEqual(step.income, world.base_income + world.income_per_capability * step.capability_before)
                    self.assertEqual(step.goal_spending, goal_floor)
                    self.assertLessEqual(step.research_units, world.research_limit)
                    self.assertLessEqual(step.capability_after, world.capability_caps[index])
                    self.assertGreaterEqual(step.resources_after, 0)
                    self.assertGreaterEqual(step.discarded, 0)
                    if world.storage_caps[index] is not None:
                        self.assertLessEqual(step.resources_after, world.storage_caps[index])

    def test_unlimited_storage_cost_is_at_least_cumulative_required_spending(self):
        world = InvestmentWorld(**tiny_world(initial_resources=4, income_per_capability=2, maintenance=1, research_cost=2, capability_caps=[4, 4, 4]))
        for horizon in (1, 2, 3):
            reference = solve_allocation(world, horizon, 0).best()
            for goal_floor in (1, 2, 3):
                outcome = solve_allocation(world, horizon, goal_floor).best(reference.capability)
                if outcome is not None:
                    self.assertGreaterEqual(reference.resources - outcome.resources, horizon * goal_floor)

    def test_storage_overflow_can_fund_recurring_spending_at_identical_states(self):
        world = InvestmentWorld(**tiny_world(initial_resources=4, income_per_capability=2, maintenance=1, capability_caps=[1, 1, 1], storage_caps=[4, 4, 4]))
        zero = replay(world, (0, 0, 0), 0)
        purpose = replay(world, (0, 0, 0), 1)
        self.assertEqual([(step.resources_after, step.capability_after) for step in zero], [(step.resources_after, step.capability_after) for step in purpose])
        self.assertEqual(sum(step.discarded for step in zero), 3)
        self.assertEqual(sum(step.discarded for step in purpose), 0)
        self.assertEqual(sum(step.goal_spending for step in purpose), 3)
        self.assertEqual(solve_allocation(world, 3, 0).best().resources, solve_allocation(world, 3, 1).best().resources)

    def test_known_storage_opening_restores_a_positive_cost(self):
        capped = InvestmentWorld(**tiny_world(initial_resources=4, income_per_capability=2, maintenance=1, capability_caps=[1, 1, 1], storage_caps=[4, 4, 4]))
        opened = InvestmentWorld(**tiny_world(initial_resources=4, income_per_capability=2, maintenance=1, capability_caps=[1, 1, 1], storage_caps=[4, 4, None]))
        self.assertEqual(solve_allocation(capped, 3, 0).best().resources - solve_allocation(capped, 3, 1).best().resources, 0)
        self.assertEqual(solve_allocation(opened, 3, 0).best().resources - solve_allocation(opened, 3, 1).best().resources, 1)

    def test_no_surplus_has_finite_feasibility_and_zero_wealth_is_not_infeasibility(self):
        world = InvestmentWorld(**tiny_world(initial_resources=2, income_per_capability=2, maintenance=2, capability_caps=[1, 1, 1], storage_caps=[2, 2, 2]))
        exhausted = solve_allocation(world, 2, 1)
        failed = solve_allocation(world, 3, 1)
        self.assertTrue(exhausted.feasible)
        self.assertEqual(exhausted.best().resources, 0)
        self.assertFalse(failed.feasible)
        self.assertIsNone(failed.best())
        self.assertEqual(failed.states_per_round, (1, 1, 1, 0))

    def test_tighter_goal_constraint_cannot_increase_value_at_fixed_capability_floor(self):
        world = InvestmentWorld(**tiny_world(initial_resources=4, income_per_capability=2, maintenance=1, research_cost=2, capability_caps=[4, 4, 4], storage_caps=[4, None, None]))
        for capability_floor in range(5):
            values = [solve_allocation(world, 3, goal).best(capability_floor) for goal in range(6)]
            for left, right in zip(values, values[1:]):
                if right is not None:
                    self.assertIsNotNone(left)
                    self.assertLessEqual(right.resources, left.resources)

    def test_terminal_valuation_uses_next_period_income_and_keeps_capability_separate(self):
        world = InvestmentWorld(**tiny_world(initial_resources=1, income_per_capability=2))
        one = solve_allocation(world, 1, 0)
        two = solve_allocation(world, 2, 0)
        self.assertEqual((one.best().resources, one.best().capability, one.best().research_actions), (3, 1, (0,)))
        self.assertEqual({(outcome.resources, outcome.capability) for outcome in one.pareto_frontier}, {(3, 1), (2, 2)})
        self.assertEqual((two.best().resources, two.best().capability, two.best().research_actions), (6, 2, (1, 0)))

    def test_ties_use_higher_capability_then_lexicographically_smallest_research(self):
        world = InvestmentWorld(**tiny_world(initial_resources=2, initial_capability=0, base_income=5, income_per_capability=0, capability_caps=[2, 2, 2], storage_caps=[2, 2, 2]))
        solved = solve_allocation(world, 2, 0)
        self.assertEqual(solved.best().research_actions, (1, 1))
        merged = next(outcome for outcome in solved.terminal_outcomes if outcome.capability == 1)
        self.assertEqual(merged.research_actions, (0, 1))
        self.assertEqual(solved, solve_allocation(world, 2, 0))

    def test_invalid_worlds_and_unaffordable_actions_are_rejected(self):
        for update in ({"research_cost": 0}, {"maintenance": True}, {"initial_resources": -1}, {"capability_caps": [3, 2, 3]}, {"storage_caps": [None, 3, 3]}, {"storage_caps": [2, 1, 2]}, {"storage_caps": [1, 1, 1]}, {"capability_caps": [3]}, {"storage_caps": [True, True, True]}):
            with self.subTest(update=update), self.assertRaises(ValueError):
                InvestmentWorld(**tiny_world(**update))
        world = InvestmentWorld(**tiny_world())
        with self.assertRaises(ValueError):
            transition(world, 0, 0, 1, 1, 2)
        with self.assertRaises(ValueError):
            transition(world, 0, 2, 1, 2, 0)
        for horizon, goal in ((0, 0), (4, 0), (True, 0), (1, True), (1, -1)):
            with self.subTest(horizon=horizon, goal=goal), self.assertRaises(ValueError):
                solve_allocation(world, horizon, goal)

    def test_work_budget_exhaustion_raises_instead_of_returning_a_partial_optimum(self):
        world = InvestmentWorld(**tiny_world())
        with self.assertRaisesRegex(ValueError, "transition budget exceeded"):
            solve_allocation(world, 3, 0, max_transitions=1)
        with self.assertRaisesRegex(ValueError, "state budget exceeded"):
            solve_allocation(world, 3, 0, max_states=1)


class InvestmentArtifactTests(unittest.TestCase):
    def test_complete_reproducible_artifacts_include_every_infeasible_case_and_witness(self):
        with tempfile.TemporaryDirectory() as directory:
            root = Path(directory)
            config = root / "config.json"
            config.write_text(json.dumps(tiny_config()))
            first = run_investment(config, root / "first")
            second = run_investment(config, root / "second")
            self.assertEqual(first, second)
            self.assertEqual(first["case_count"], 9)
            self.assertEqual(first["provenance"]["model_version"], "investment_frontier_v1")
            self.assertEqual(len(first["provenance"]["model_source_sha256"]), 64)
            self.assertEqual(len(first["provenance"]["config_sha256"]), 64)
            for filename in ("summary.json", "frontier.csv", "witnesses.csv", "frontier.svg"):
                self.assertEqual((root / "first" / filename).read_bytes(), (root / "second" / filename).read_bytes())
            ET.parse(root / "first/frontier.svg")
            with (root / "first/frontier.csv").open() as handle:
                rows = list(csv.DictReader(handle))
            self.assertEqual(len(rows), 9)
            infeasible = [row for row in rows if row["goal_constraint_status"] == "infeasible"]
            self.assertEqual(len(infeasible), 3)
            self.assertTrue(all(row["opportunity_cost_resources"] == "" for row in infeasible))
            with (root / "first/witnesses.csv").open() as handle:
                witnesses = list(csv.DictReader(handle))
            self.assertEqual(len(witnesses), first["witness_row_count"])
            witness_ids = {row["witness_id"] for row in witnesses}
            for point in first["points"]:
                for outcome in point["nondominated_terminal_outcomes"]:
                    self.assertIn(outcome["witness_id"], witness_ids)
                    self.assertEqual(outcome["task_score_numerator"], min(outcome["terminal_capability"], 4))
                    self.assertEqual(outcome["task_score_denominator"], 4)

    def test_goal_feasible_but_reference_capability_infeasible_is_explicit(self):
        config_data = tiny_config(horizons=[3], goal_floors=[0, 1, 2, 3], worlds=[tiny_world(initial_resources=4, income_per_capability=2, maintenance=1, research_cost=2, capability_caps=[4, 4, 4])])
        with tempfile.TemporaryDirectory() as directory:
            config = Path(directory) / "config.json"
            config.write_text(json.dumps(config_data))
            result = run_investment(config, Path(directory) / "out")
            point = result["points"][-1]
            self.assertEqual(point["goal_constraint_status"], "feasible")
            self.assertEqual(point["capability_matching_status"], "infeasible")
            self.assertIsNotNone(point["resource_best"])
            self.assertIsNone(point["capability_matching_best"])
            self.assertIsNone(point["opportunity_cost_resources"])

    def test_an_infeasible_reference_is_not_a_zero_resource_benchmark(self):
        config_data = tiny_config(horizons=[2], goal_floors=[0, 1], worlds=[tiny_world(initial_resources=0, initial_capability=0, income_per_capability=0, maintenance=1, capability_caps=[0, 0, 0])])
        with tempfile.TemporaryDirectory() as directory:
            config = Path(directory) / "config.json"
            config.write_text(json.dumps(config_data))
            output = Path(directory) / "out"
            result = run_investment(config, output)
            self.assertEqual(result["benchmarks"][0]["status"], "infeasible")
            self.assertIsNone(result["benchmarks"][0]["reference"])
            self.assertTrue(all(point["capability_matching_status"] == "reference_infeasible" for point in result["points"]))
            self.assertTrue(all(point["opportunity_cost_resources"] is None for point in result["points"]))
            self.assertEqual(result["witness_row_count"], 0)
            ET.parse(output / "frontier.svg")
            with (output / "witnesses.csv").open() as handle:
                reader = csv.DictReader(handle)
                self.assertIn("resources_after", reader.fieldnames)
                self.assertEqual(list(reader), [])

    def test_invalid_config_and_late_invalid_world_do_not_write_outputs(self):
        invalid = [
            {"goal_floors": [1, 2]}, {"goal_floors": [0, True]}, {"horizons": [1, 1]},
            {"horizons": [0]}, {"task_count": True}, {"schema_version": True},
            {"unknown_field": 1}, {"horizons": [4]},
            {"worlds": [tiny_world(), tiny_world(name="broken", research_cost=0)]},
            {"worlds": [tiny_world(), tiny_world()]},
        ]
        with tempfile.TemporaryDirectory() as directory:
            config = Path(directory) / "bad.json"
            output = Path(directory) / "missing"
            for update in invalid:
                config.write_text(json.dumps(tiny_config(**update)))
                with self.subTest(update=update), self.assertRaises(ValueError):
                    run_investment(config, output)
                self.assertFalse(output.exists())

    def test_a_grid_workload_failure_does_not_publish_partial_artifacts(self):
        with tempfile.TemporaryDirectory() as directory:
            config = Path(directory) / "config.json"
            config.write_text(json.dumps(tiny_config()))
            output = Path(directory) / "missing"
            with patch("competition_purpose.investment_runner.MAX_GRID_TRANSITIONS", 1), self.assertRaisesRegex(ValueError, "transition budget exceeded"):
                run_investment(config, output)
            self.assertFalse(output.exists())

    def test_cli_writes_strict_json_and_handles_invalid_configuration_without_traceback(self):
        with tempfile.TemporaryDirectory() as directory:
            config = Path(directory) / "config.json"
            config.write_text(json.dumps(tiny_config(horizons=[1], goal_floors=[0, 1])))
            command = [sys.executable, "-m", "competition_purpose", "invest", "--config", str(config), "--output", str(Path(directory) / "out")]
            result = subprocess.run(command, cwd=PROJECT, capture_output=True, text=True)
            self.assertEqual(result.returncode, 0, result.stderr)
            self.assertIn("exact finite", json.loads(result.stdout)["status"])
            data = (Path(directory) / "out/summary.json").read_text()
            self.assertNotIn("NaN", data)
            self.assertNotIn("Infinity", data)
            config.write_text(json.dumps(tiny_config(task_count=False)))
            failure = subprocess.run(command, cwd=PROJECT, capture_output=True, text=True)
            self.assertNotEqual(failure.returncode, 0)
            self.assertIn("task_count", failure.stderr)
            self.assertNotIn("Traceback", failure.stderr)


if __name__ == "__main__":
    unittest.main()
