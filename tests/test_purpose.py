"""Independent exhaustive checks for the three exact floor functions."""

import csv
from fractions import Fraction as F
from itertools import product
import json
from pathlib import Path
import tempfile
import unittest
import xml.etree.ElementTree as ET

from competition_purpose.__main__ import main
from competition_purpose.investment import InvestmentWorld
from competition_purpose.purpose import PurposeRule, budget, replay_purpose, solve_purpose
from competition_purpose.purpose_runner import run_purpose, validate
from competition_purpose.storage import Upgrade, solve_storage

ROOT = Path(__file__).resolve().parents[1]
CONFIG = ROOT / "configs/proportional_purpose.json"


def model(**changes):
    default = dict(name="mini", initial_resources=2, initial_capability=1, base_income=1,
                   income_per_capability=1, maintenance=1, research_cost=1, research_limit=1,
                   capability_caps=(2, 3, 3), storage_caps=(2, 3, 3))
    return InvestmentWorld(**(default | changes))


def oracle(w, horizon, rule, upgrade):
    """Enumerate all payments >= the actual path-specific floor using independent arithmetic."""
    answers = set()
    def descend(t, resources, capability, date):
        if t == horizon:
            answers.add((resources, capability, date is not None))
            return
        gross = resources + w.base_income + w.income_per_capability * capability
        a = gross - w.maintenance
        f = max(0, a - resources)
        if a < 0:
            return
        if rule.kind == "fixed":
            floor = rule.amount
        else:
            denominator_base = a if rule.kind == "available_share" else f
            target = rule.amount * denominator_base
            floor, rem = divmod(target.numerator, target.denominator)
            floor += bool(rem)
        for research in range(w.research_limit + 1):
            if capability + research > w.capability_caps[t]:
                continue
            for purchase in ((False, True) if upgrade and date is None else (False,)):
                cap = w.storage_caps[t]
                if cap is not None and date is not None:
                    cap += upgrade.added_capacity
                pre_goal = a - research * w.research_cost - (upgrade.price if purchase else 0)
                for g in range(floor, pre_goal + 1):
                    left = pre_goal - g
                    descend(t + 1, left if cap is None else min(left, cap), capability + research,
                            t if purchase else date)
    descend(0, w.initial_resources, w.initial_capability, None)
    return answers


class PurposeOptimizerTest(unittest.TestCase):
    def test_exact_bruteforce_for_frontier_capability_and_forced_offer(self):
        specifications = (
            (model(), (None, Upgrade(0, 1), Upgrade(2, 2))),
            (model(maintenance=2), (None, Upgrade(1, 2))),
            (model(storage_caps=(2, 2, 2), research_cost=2), (None, Upgrade(2, 2))),
            (model(storage_caps=(2, None, None)), (None,)),
            (model(initial_resources=0, storage_caps=(0, 0, 0), base_income=0,
                   income_per_capability=0), (None, Upgrade(0, 2))),
            (model(initial_resources=0, storage_caps=(0, 1, 1), maintenance=2), (None, Upgrade(0, 1))),
        )
        rules = [PurposeRule("fixed", q) for q in (0, 1, 2)] + [
            PurposeRule(kind, val)
            for kind, val in product(("available_share", "flow_share"), ("0", "1/4", "1/2", "1"))
        ]
        for w, offers in specifications:
            for offer, horizon, rule in product(offers, (1, 2, 3), rules):
                with self.subTest(w=w, t=horizon, rule=rule, offer=offer):
                    expected = oracle(w, horizon, rule, offer)
                    plane = {(r, k) for r, k, _ in expected}
                    pareto = {(r, k) for r, k in plane if not any(
                        rr >= r and kk >= k and (rr, kk) != (r, k) for rr, kk in plane)}
                    result = solve_purpose(w, offer, horizon, rule)
                    self.assertEqual(pareto, {(o.resources, o.capability) for o in result.pareto_frontier})
                    for kfloor, bought in product(range(5), (None, True, False)):
                        best = max(((r, k) for r, k, b in expected if k >= kfloor and (bought is None or b == bought)),
                                   default=None)
                        endpoint = result.best(kfloor, purchased=bought)
                        self.assertEqual(best, None if endpoint is None else (endpoint.resources, endpoint.capability))

    def test_legacy_fixed_floor_still_reproduces_132_storage_points(self):
        config = json.loads((ROOT / "configs/removable_storage.json").read_bytes())
        w = InvestmentWorld(**config["world"])
        offers = [None, *(Upgrade(*args) for args in product(config["upgrade_prices"], config["added_capacities"]))]
        count = 0
        for offer, horizon, q in product(offers, config["horizons"], config["goal_floors"]):
            self.assertEqual(solve_purpose(w, offer, horizon, PurposeRule("fixed", q)),
                             solve_storage(w, offer, horizon, q))
            count += 1
        self.assertEqual(count, 132)

    def test_exact_ceilings_zero_and_full_budget(self):
        for a, f in ((0, 0), (5, 1), (12, 4), (7, 0)):
            for kind in ("available_share", "flow_share"):
                self.assertEqual(PurposeRule(kind, "0").floor(a, f), 0)
                self.assertEqual(PurposeRule(kind, "1").floor(a, f), a if kind == "available_share" else f)
        self.assertEqual(PurposeRule("available_share", "1/4").floor(5, 1), 2)
        self.assertEqual(PurposeRule("available_share", "1/4").floor(4, 1), 1)
        for value in (True, .1, "1/0", "11/10", "-1/4"):
            with self.assertRaises(ValueError):
                PurposeRule("available_share", value)
        with self.assertRaises(ValueError):
            PurposeRule("fixed", "1")

    def test_affordable_zero_denominator_versus_unaffordable_maintenance(self):
        w = model(initial_resources=0, storage_caps=(0, 0, 0), initial_capability=0, base_income=1,
                  income_per_capability=0, maintenance=1, capability_caps=(0, 0, 0))
        rule = PurposeRule("available_share", "1")
        step, = replay_purpose(w, None, (0,), rule, None)
        self.assertEqual((step.available_budget, step.net_flow, step.purpose_floor), (0, 0, 0))
        self.assertIsNone(step.share_of_available)
        self.assertIsNone(step.share_of_flow)
        self.assertEqual(solve_purpose(w, None, 2, rule).best().resources, 0)
        broken = model(initial_resources=0, storage_caps=(0, 0, 0), base_income=0,
                       income_per_capability=0, maintenance=1)
        self.assertIsNone(solve_purpose(broken, None, 2, PurposeRule("flow_share", "0")).best())
        with self.assertRaisesRegex(ValueError, "maintenance"):
            replay_purpose(broken, None, (0,), PurposeRule("flow_share", "0"), None)

    def test_denominators_are_before_upgrade_research_and_clipping(self):
        w = model(initial_resources=4, capability_caps=(2, 3, 3), storage_caps=(4, 4, 4))
        rule = PurposeRule("available_share", "1/4")
        a, b = replay_purpose(w, Upgrade(1, 4), (1, 0), rule, 1)
        self.assertEqual((a.available_budget, a.net_flow, a.purpose_floor), (5, 1, 2))
        self.assertEqual((a.share_of_available, a.share_of_flow), (F(2, 5), F(2)))
        self.assertEqual((a.payments.upgrade_spending, a.payments.research_spending), (1, 1))
        self.assertEqual((a.payments.storage_cap_used, b.payments.storage_cap_used), (4, 8))
        self.assertEqual((b.available_budget, b.net_flow, b.purpose_floor), (3, 2, 1))

    def test_retaining_more_cash_can_raise_the_later_floor(self):
        w = model(initial_resources=5, storage_caps=(5, 5, 5))
        rule = PurposeRule("available_share", "1/2")
        a, b = replay_purpose(w, None, (0, 0), rule, None)
        self.assertEqual(a.payments.resources_after, 3)
        self.assertEqual(b.available_budget, 4)
        self.assertEqual(b.purpose_floor, 2)
        # Compare an admissible above-floor initial payment of 5 (opening A=6),
        # leaving stock 1: the identical second action now has a lower floor.
        _, f = budget(1, b.payments.income, b.payments.maintenance)
        self.assertEqual(rule.floor(2, f), 1)

    def test_limits_fail_without_partial_answer(self):
        for limits in ({"max_states": 1}, {"max_transitions": 1}):
            with self.assertRaisesRegex(ValueError, "budget exceeded"):
                solve_purpose(model(), Upgrade(0, 2), 3, PurposeRule("flow_share", "0"), **limits)


class PurposeArtifactsTest(unittest.TestCase):
    def test_config_pins_and_bad_grid(self):
        payload = json.loads(CONFIG.read_bytes())
        for new_fields in ({"schema_version": True}, {"shares": ["0", "0/2"]},
                           {"shares": [0.0]}, {"investment_config_sha256": "0"*64}):
            with self.assertRaises(ValueError):
                validate(payload | new_fields)

    def test_all_rows_gross_ledger_shares_and_repeatable_outputs(self):
        with tempfile.TemporaryDirectory() as directory:
            first, second = Path(directory) / "first", Path(directory) / "second"
            self.assertEqual(main(["purpose", "--config", str(CONFIG), "--output", str(first)]), 0)
            report = run_purpose(CONFIG, second)
            self.assertEqual(report["case_count"], 252)
            self.assertEqual(report["status_counts"], {"goal_infeasible": 21, "capability_mismatch": 7,
                                                       "positive_cost": 110, "zero_cost": 114})
            self.assertEqual(report["paired_available_vs_flow"]["all_share_labels"], dict(
                available_cost_greater=35, available_cost_equal=22, available_cost_less=0,
                available_missing_flow_matches=1, flow_missing_available_matches=0, both_missing=2,
            ))
            for artifact in first.iterdir():
                self.assertEqual(artifact.read_bytes(), (second / artifact.name).read_bytes())
            with (first / "frontier.csv").open() as f:
                rows = list(csv.DictReader(f))
            with (first / "witnesses.csv").open() as f:
                history = list(csv.DictReader(f))
            with (first / "endpoints.csv").open() as f:
                endpoints = list(csv.DictReader(f))
            by_id = {}
            for step in history:
                get = lambda k: int(step[k])
                a = get("resources_before") + get("income") - get("maintenance")
                flow = max(0, get("income") - get("maintenance"))
                g = get("goal_spending")
                self.assertEqual((get("available_budget"), get("net_flow"), get("purpose_floor")), (a, flow, g))
                self.assertEqual(step["share_of_available"], str(F(g, a)) if a else "null")
                self.assertEqual(step["share_of_flow"], str(F(g, flow)) if flow else "null")
                self.assertEqual(a, sum(get(k) for k in ("goal_spending", "research_spending", "upgrade_spending",
                                                         "discarded", "resources_after")))
                by_id.setdefault(step["witness_id"], []).append(step)
            for endpoint in endpoints:
                ledger = by_id[endpoint["witness_id"]]
                self.assertEqual(ledger[-1]["resources_after"], endpoint["terminal_resources"])
                self.assertEqual(ledger[-1]["capability_after"], endpoint["terminal_capability"])
                self.assertEqual(sum(int(s["goal_spending"]) for s in ledger),
                                 int(endpoint["total_purpose_spending"]))
            self.assertEqual(len([r for r in rows if r["family"] == "legacy_fixed_1"]), 12)
            q1 = [r for r in rows if (r["case"], r["horizon"], r["share"]) == ("fixed_bottleneck", "8", "1/4")]
            self.assertEqual({r["family"]: r["matched_total_purpose_spending"] for r in q1}, {
                "available_share": "9", "flow_share": "8", "fixed_initial_available": "", "fixed_initial_flow": "8",
            })
            current_flow = next(r for r in q1 if r["family"] == "flow_share")
            fixed_flow = next(r for r in q1 if r["family"] == "fixed_initial_flow")
            self.assertEqual(current_flow["effective_floor_rule"], fixed_flow["effective_floor_rule"])
            self.assertEqual(current_flow["matched_witness_id"], fixed_flow["matched_witness_id"])
            ET.parse(first / "frontier.svg")


if __name__ == "__main__":
    unittest.main()
