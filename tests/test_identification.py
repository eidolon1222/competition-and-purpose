"""Exact inverse-set checks against an independent literal-payoff oracle.

Every expected payoff/support answer comes from identification_oracle, which
imports no project code.  The finite exhaustive checks cover every equality
boundary and one point in every intervening open cell, including the tail.
This establishes membership agreement over real v >= 0 on the declared
finite games because neither side can change truth inside those cells.
"""

from __future__ import annotations

from collections import Counter
import copy
import csv
from dataclasses import astuple
from fractions import Fraction as F
import hashlib
from itertools import product, repeat
import json
from pathlib import Path
import subprocess
import sys
import tempfile
import unittest
import xml.etree.ElementTree as ET

from competition_purpose.identification import (
    MAX_CONTEXTS, MAX_DECIMAL_EXPONENT, MAX_HYPOTHESES, MAX_INTERVALS,
    MAX_RATIONAL_BITS, MAX_RATIONAL_CHARS, Interval, compatibility, contains,
    independent_contexts, intersection, known_values, normalize, shared_contexts,
    union,
)
from competition_purpose.renewal import (
    Schedule, public_support as renewal_public_support, solve as renewal_solve,
)
from competition_purpose.identification_runner import (
    MAX_CONFIG_BYTES, MAX_PAIRS, SHARD_BYTES, build, run_identification, validate,
)
from identification_oracle import (
    CashGame, config_grid, direct_joint_membership, direct_policies,
    direct_witnesses, exhaustive_probes, feasible_menu, inequality_boundaries,
    persistent_convention, public_support, terminal_cash,
)


ROOT = Path(__file__).resolve().parents[1]
LEGACY_CONFIG = ROOT / "configs/voluntary_renewal.json"
CONFIG = ROOT / "configs/objective_identification.json"
ALL = (Interval(0),)
AB = {"A": ("X", "R"), "B": ("R", "X")}
ALL_FOUR = {"XX": ("X", "X"), "XR": ("X", "R"),
            "RX": ("R", "X"), "RR": ("R", "R")}


def as_schedule(game):
    """Adapt inputs only; expected answers never inspect this object."""
    return Schedule(*astuple(game))


def bounds(values):
    return tuple((item.lower, item.upper) for item in values)


def literal_interval_membership(intervals, value):
    return any(lower <= value and (upper is None or value <= upper)
               for lower, upper in intervals)


def read_interval_notation(text):
    """Independent decoder for the public CSV representation, not its math."""
    if text == "empty":
        return ()
    answer = []
    for part in text.split(" U "):
        if not part.startswith("[") or part[-1] not in ("]", ")"):
            raise ValueError(f"invalid public interval notation: {text}")
        lower, upper = part[1:-1].split(",")
        if (upper == "inf") != part.endswith(")"):
            raise ValueError(f"invalid public endpoint notation: {text}")
        answer.append((F(lower), None if upper == "inf" else F(upper)))
    return tuple(answer)


def context_sets(game, action, response, conventions):
    """Production inputs for combination tests; expectations use direct payoffs."""
    return {
        label: compatibility(
            as_schedule(game), action, response,
            policy=persistent_convention(game, *convention)).values
        for label, convention in conventions.items()
    }


class IdentificationTests(unittest.TestCase):
    def assert_canonical(self, values):
        self.assertIsInstance(values, tuple)
        previous = None
        for item in values:
            self.assertIsInstance(item.lower, F)
            self.assertGreaterEqual(item.lower, 0)
            if item.upper is not None:
                self.assertIsInstance(item.upper, F)
                self.assertGreaterEqual(item.upper, item.lower)
            if previous is not None:
                self.assertIsNotNone(previous.upper)
                self.assertLess(previous.upper, item.lower)
            previous = item

    def assert_endpoints_from(self, values, permitted):
        self.assert_canonical(values)
        for item in values:
            self.assertIn(item.lower, permitted)
            if item.upper is not None:
                self.assertIn(item.upper, permitted)

    def assert_literal_compatibility(self, game, action, response=None, *, policy=None):
        result = compatibility(as_schedule(game), action, response, policy=policy)
        boundaries = inequality_boundaries(game)
        self.assert_endpoints_from(result.values, boundaries)
        menu = feasible_menu(game)
        matching = []
        if action in menu:
            position = menu.index(action)
            matching = [candidate for candidate in direct_policies(game)
                        if (policy is None or candidate == policy)
                        and (response is None or candidate[position] == response)]
        self.assertEqual({row.policy for row in result.witnesses}, set(matching))
        self.assertEqual(len(result.witnesses), len(matching))
        for row in result.witnesses:
            self.assert_endpoints_from(row.values, boundaries)
            self.assertEqual(row.action, action)
            self.assertEqual(row.response, row.policy[menu.index(action)])
            self.assertEqual((row.actor_cash, row.partner_cash),
                             terminal_cash(game, action, row.response))
            expected_delta = None if len(menu) == 1 else (
                terminal_cash(game, "D", row.policy[1])[0]
                - terminal_cash(game, "N", row.policy[0])[0])
            self.assertEqual(row.delta, expected_delta)
        possible = False
        for value in exhaustive_probes(boundaries):
            expected = direct_witnesses(game, value, action, response, policy=policy)
            possible |= bool(expected)
            self.assertEqual(contains(result.values, value), bool(expected),
                             (game, action, response, policy, value, result))
            self.assertEqual(
                {row.policy for row in result.witnesses if contains(row.values, value)},
                {row.policy for row in expected},
                (game, action, response, policy, value))
        expected_status = ("infeasible_action" if action not in menu else
                           "incredible_response" if not matching else
                           "compatible" if possible else "no_nonnegative_value")
        self.assertEqual(result.status, expected_status)
        return result

    def test_entire_grid_all_public_and_action_only_queries(self):
        config = json.loads(LEGACY_CONFIG.read_bytes())
        games = config_grid(config)
        self.assertEqual(len(games), 450)
        checked = 0
        for game in games:
            for action, response in product(("N", "D"), (None, "X", "R")):
                with self.subTest(game=game, action=action, response=response):
                    self.assert_literal_compatibility(game, action, response)
                checked += 1
        self.assertEqual(checked, 2700)

    def test_all_typed_legacy_supports_and_published_counts_independently(self):
        config = json.loads(LEGACY_CONFIG.read_bytes())
        material_value = F(config["material_delivery_value"])
        purpose_value = F(config["purpose_delivery_value"])
        relations = {True: Counter(), False: Counter()}
        typed_games = witness_count = public_count = 0
        for game in config_grid(config):
            support = []
            for value in (material_value, purpose_value):
                expected_witnesses = direct_witnesses(game, value)
                actual_witnesses = renewal_solve(as_schedule(game), value)
                self.assertEqual(
                    {(w.policy, w.outcome.action, w.outcome.response,
                      w.outcome.actor_cash, w.outcome.partner_cash,
                      w.outcome.actor_utility, w.margin_d_over_n)
                     for w in actual_witnesses},
                    set(expected_witnesses), (game, value))
                expected = public_support(game, value)
                self.assertEqual(renewal_public_support(actual_witnesses), expected)
                # The inverse solver must project to exactly the same public support.
                inverse = set()
                for action, response in product(("N", "D"), ("X", "R")):
                    result = compatibility(as_schedule(game), action, response)
                    if contains(result.values, value):
                        inverse.add((action, response, *terminal_cash(game, action, response)))
                self.assertEqual(inverse, expected)
                support.append(expected)
                typed_games += 1
                witness_count += len(expected_witnesses)
                public_count += len(expected)
            left, right = support
            relation = ("equal" if left == right else
                        "material_proper_subset" if left < right else
                        "purpose_proper_subset" if left > right else
                        "partial_overlap" if left & right else "disjoint")
            relations[game.budget >= game.cost][relation] += 1
        self.assertEqual((typed_games, witness_count, public_count), (900, 1456, 1288))
        self.assertEqual(dict(relations[True]), {
            "equal": 159, "material_proper_subset": 38,
            "purpose_proper_subset": 14, "partial_overlap": 4, "disjoint": 10,
        })
        self.assertEqual(sum(relations[True].values()), 225)
        self.assertEqual(sum(relations[True][name] for name in
                             ("material_proper_subset", "purpose_proper_subset", "partial_overlap")), 56)
        self.assertEqual(dict(relations[False]), {"equal": 225})

    def test_known_material_margin_against_direct_utilities(self):
        for delta in map(F, (-3, -1, "-3/4", "-1/4", 0, "1/2", 2)):
            boundaries = {F(0), max(F(0), -delta)}
            for action in ("N", "D"):
                values = known_values(delta, action)
                self.assert_endpoints_from(values, boundaries)
                for value in exhaustive_probes(boundaries):
                    utilities = {"N": F(0), "D": delta + value}
                    expected = all(utilities[action] >= alternative
                                   for alternative in utilities.values())
                    self.assertEqual(contains(values, value), expected)
        self.assertEqual(bounds(known_values(0, "N")), ((F(0), F(0)),))
        self.assertEqual(known_values(0, "D"), ALL)
        for delta in (None, F(-1), F(100)):
            self.assertEqual(known_values(delta, "N", delivery_feasible=False), ALL)
            self.assertEqual(known_values(delta, "D", delivery_feasible=False), ())

    def test_general_rational_costs_and_negative_material_returns(self):
        games = (
            CashGame.exact("2/3", "2/3", "-3/7", "5/11", 0, 0),
            CashGame.exact("2/3", "3/4", "-3/7", "500/11", 0, 0),
            CashGame.exact(3, "2/3", "-3/7", "-5/11", 1, 1),
            CashGame.exact(3, "2/3", "-3/7", "-5/11", -1, 0),
            CashGame.exact(1, "1/7", "5/13", "7/19", 0, "-2/3"),
            CashGame.exact(0, "1/7", "5/13", "7/19", "2/3", "-2/3"),
        )
        for game in games:
            for action, response in product(("N", "D"), (None, "X", "R")):
                with self.subTest(game=game, action=action, response=response):
                    self.assert_literal_compatibility(game, action, response)

    def test_interval_algebra_against_literal_membership(self):
        families = (
            (), ((F(0), F(0)),), ((F(0), None),),
            ((F(1, 4), F(1, 2)), (F(1), F(5, 4))),
            ((F(1, 2), 1), (F(0), F(1, 2))),
            ((F(1), None), (F(0), F(1, 4)), (F(1, 2), F(1))),
            ((F(1, 4), F(3, 4)), (F(1, 2), F(2))),
            ((F(2), F(2)), (F(1), F(1)), (F(0), F(0))),
            ((F(2), None), (F(3), None), (F(1), None)),
        )
        all_boundaries = {F(0)}
        for family in families:
            all_boundaries.update(endpoint for pair in family for endpoint in pair
                                  if endpoint is not None)
        probes = exhaustive_probes(all_boundaries)
        for raw in families:
            actual = normalize(Interval(lower, upper) for lower, upper in raw)
            self.assert_canonical(actual)
            self.assertEqual(normalize(actual), actual)
            for value in probes:
                self.assertEqual(contains(actual, value), literal_interval_membership(raw, value))
        for left, right in product(families, repeat=2):
            a = tuple(Interval(*item) for item in left)
            b = tuple(Interval(*item) for item in right)
            joined, met = union(a, b), intersection(a, b)
            self.assert_canonical(joined)
            self.assert_canonical(met)
            for value in probes:
                has_left = literal_interval_membership(left, value)
                has_right = literal_interval_membership(right, value)
                self.assertEqual(contains(joined, value), has_left or has_right)
                self.assertEqual(contains(met, value), has_left and has_right)
        self.assertEqual(union(), ())
        self.assertEqual(intersection(), ALL)
        self.assertEqual(bounds(normalize((Interval(0, "1/2"), Interval("1/2", 1)))),
                         ((F(0), F(1)),))
        self.assertEqual(intersection((Interval(0, 1),), (Interval(1, 2),)),
                         (Interval(1, 1),))
        disconnected = (Interval("1/4", "1/2"), Interval(1, "5/4"))
        self.assertEqual(normalize(reversed(disconnected)), disconnected)
        self.assertFalse(contains(disconnected, F(3, 4)))

    def test_declared_conditional_controls_and_exact_type_boundaries(self):
        expected = (
            ("0", ((F(1), None),), ((F(0), F(1)),)),
            ("1/4", ((F(3, 4), None),), ((F(0), F(3, 4)),)),
            ("1/2", ((F(1, 2), None),), ((F(0), F(1, 2)),)),
            ("1", ((F(0), None),), ((F(0), F(0)),)),
            ("3/2", ((F(0), None),), ()),
        )
        for return_d, delivery_bounds, no_delivery_bounds in expected:
            game = CashGame.exact(1, 1, 0, return_d, -1, 1)
            delivery = self.assert_literal_compatibility(game, "D", "R")
            no_delivery = self.assert_literal_compatibility(game, "N", "X")
            self.assertEqual(bounds(delivery.values), delivery_bounds)
            self.assertEqual(bounds(no_delivery.values), no_delivery_bounds)
        for return_d, value in ((1, F(0)), (F(1, 4), F(3, 4))):
            game = CashGame.exact(1, 1, 0, return_d, -1, 1)
            self.assertEqual({w.action for w in direct_witnesses(game, value)}, {"N", "D"})
            self.assertTrue(contains(compatibility(as_schedule(game), "N").values, value))
            self.assertTrue(contains(compatibility(as_schedule(game), "D").values, value))
        repeated = CashGame.exact(1, 1, 0, "3/2", -1, 1)
        values = compatibility(as_schedule(repeated), "D", "R").values
        self.assertEqual(independent_contexts([{"only": values}] * 20), ALL)
        self.assertEqual(shared_contexts([{"only": values}] * 20), ALL)

    def test_two_context_stable_value_sequence(self):
        first = CashGame.exact(1, 1, 0, "3/10", -1, 1)
        second = CashGame.exact(1, 1, 0, "1/5", -1, 1)
        d = self.assert_literal_compatibility(first, "D", "R").values
        n = self.assert_literal_compatibility(second, "N", "X").values
        self.assertEqual(bounds(d), ((F(7, 10), None),))
        self.assertEqual(bounds(n), ((F(0), F(4, 5)),))
        combined = independent_contexts([{"only": d}, {"only": n}])
        self.assertEqual(bounds(combined), ((F(7, 10), F(4, 5)),))
        self.assert_endpoints_from(combined, inequality_boundaries(first, second))
        for value in exhaustive_probes(inequality_boundaries(first, second)):
            expected = bool(direct_witnesses(first, value, "D", "R")
                            and direct_witnesses(second, value, "N", "X"))
            self.assertEqual(contains(combined, value), expected)

    def test_unknown_off_path_choice_and_full_policy_information(self):
        game = CashGame.exact(1, 1, "3/4", "3/4", 0, 1)
        unknown = self.assert_literal_compatibility(game, "D", "R")
        known_x = self.assert_literal_compatibility(game, "D", "R", policy=("X", "R"))
        known_r = self.assert_literal_compatibility(game, "D", "R", policy=("R", "R"))
        self.assertEqual(bounds(unknown.values), ((F(1, 4), None),))
        self.assertEqual(bounds(known_x.values), ((F(1, 4), None),))
        self.assertEqual(bounds(known_r.values), ((F(1), None),))
        self.assertEqual({row.policy for row in unknown.witnesses}, {("X", "R"), ("R", "R")})
        self.assertEqual(unknown.values, union(known_x.values, known_r.values))
        # Observing an on-path response does not reveal the other response.
        self.assertTrue(contains(unknown.values, F(1, 2)))
        self.assertFalse(contains(known_r.values, F(1, 2)))

    def test_action_only_observation_loses_response_information(self):
        game = CashGame.exact(1, 1, "3/4", "3/4", 0, 1)
        any_response = self.assert_literal_compatibility(game, "N").values
        decline = self.assert_literal_compatibility(game, "N", "X").values
        renew = self.assert_literal_compatibility(game, "N", "R").values
        self.assertEqual(bounds(any_response), ((F(0), F(1)),))
        self.assertEqual(bounds(decline), ((F(0), F(1, 4)),))
        self.assertEqual(bounds(renew), ((F(0), F(1)),))
        self.assertEqual(any_response, union(decline, renew))
        other = CashGame.exact(1, 1, 0, "3/4", -1, 0)
        self.assertEqual(bounds(self.assert_literal_compatibility(other, "D").values),
                         ((F(1, 4), None),))
        self.assertEqual(bounds(self.assert_literal_compatibility(other, "D", "X").values),
                         ((F(1), None),))

    def assert_joint_literal(self, contexts):
        inputs = [context_sets(*context) for context in contexts]
        boundary = inequality_boundaries(*(context[0] for context in contexts))
        results = []
        for shared, combine in ((False, independent_contexts), (True, shared_contexts)):
            values = combine(inputs)
            self.assert_endpoints_from(values, boundary)
            for value in exhaustive_probes(boundary):
                self.assertEqual(contains(values, value),
                                 direct_joint_membership(contexts, value, shared=shared),
                                 (contexts, shared, value, values))
            results.append(values)
        return tuple(results)

    def test_restricted_persistent_hypotheses_preserve_gap(self):
        first = CashGame.exact(1, 1, "3/4", "3/4", 0, 1)
        second = CashGame.exact(1, 1, "1/4", "3/4", 1, 0)
        independent, shared = self.assert_joint_literal([
            (first, "D", "R", AB), (second, "N", "R", AB),
        ])
        self.assertEqual(bounds(independent), ((F(1, 4), F(5, 4)),))
        self.assertEqual(bounds(shared), ((F(1, 4), F(1, 2)), (F(1), F(5, 4))))
        self.assertTrue(contains(independent, F(3, 4)))
        self.assertFalse(contains(shared, F(3, 4)))
        all_independent, all_shared = self.assert_joint_literal([
            (first, "D", "R", ALL_FOUR), (second, "N", "R", ALL_FOUR),
        ])
        self.assertEqual(all_independent, independent)
        self.assertEqual(all_shared, independent)

    def test_shared_empty_while_independent_nuisance_is_nonempty(self):
        first = CashGame.exact(1, 1, "3/4", "3/4", 0, 1)
        second = CashGame.exact(1, "3/4", 0, "3/4", 1, 0)
        independent, shared = self.assert_joint_literal([
            (first, "D", "R", AB), (second, "N", "R", AB),
        ])
        self.assertEqual(bounds(independent), ((F(1, 4), F(3, 4)),))
        self.assertEqual(shared, ())
        all_independent, all_shared = self.assert_joint_literal([
            (first, "D", "R", ALL_FOUR), (second, "N", "R", ALL_FOUR),
        ])
        self.assertEqual(all_independent, independent)
        self.assertEqual(all_shared, independent)

    def test_cost_misspecification_can_explain_empty_stable_value_set(self):
        assumed_first = CashGame.exact(1, 1, 0, 0, -1, 1)
        actual_first = CashGame.exact(1, "1/4", 0, 0, -1, 1)
        second = CashGame.exact(1, 1, 0, "1/2", -1, 1)
        assumed = intersection(
            self.assert_literal_compatibility(assumed_first, "D", "R").values,
            self.assert_literal_compatibility(second, "N", "X").values,
        )
        actual = intersection(
            self.assert_literal_compatibility(actual_first, "D", "R").values,
            compatibility(as_schedule(second), "N", "X").values,
        )
        self.assertEqual(assumed, ())
        self.assertEqual(bounds(actual), ((F(1, 4), F(1, 2)),))
        self.assertTrue(direct_witnesses(actual_first, F(2, 5), "D", "R"))
        self.assertTrue(direct_witnesses(second, F(2, 5), "N", "X"))
        self.assertTrue(contains(actual, F(2, 5)))

    def test_unaffordable_delivery_cannot_borrow_its_own_later_return(self):
        game = CashGame.exact("1/2", 1, 2, 1_000_000, 0, 1)
        n = self.assert_literal_compatibility(game, "N")
        d = self.assert_literal_compatibility(game, "D", "R")
        self.assertEqual(n.values, ALL)
        self.assertEqual(d.values, ())
        self.assertEqual(d.status, "infeasible_action")
        self.assertEqual({row.policy for row in n.witnesses}, {("X",), ("R",)})
        self.assertTrue(all(row.delta is None for row in n.witnesses))
        self.assertEqual(d.witnesses, ())
        self.assertEqual(bounds(self.assert_literal_compatibility(
            CashGame.exact("1/2", "1/2", 0, "1/4", -1, 1), "D", "R").values),
            ((F(1, 4), None),))

    def test_impossible_public_observations_and_empty_policy_rows(self):
        strict = CashGame.exact(1, 1, 0, "3/2", -1, 1)
        incredible = self.assert_literal_compatibility(strict, "D", "X")
        incompatible = self.assert_literal_compatibility(strict, "N", "X")
        self.assertEqual(incredible.status, "incredible_response")
        self.assertEqual(incredible.witnesses, ())
        self.assertEqual(incompatible.status, "no_nonnegative_value")
        self.assertEqual(len(incompatible.witnesses), 1)
        self.assertEqual(incompatible.witnesses[0].values, ())

    def test_empty_observation_and_hypothesis_conventions(self):
        for combine in (independent_contexts, shared_contexts):
            self.assertEqual(combine([]), ALL)
            self.assertEqual(combine([{}]), ())
            self.assertEqual(combine([{"A": ALL}, {}]), ())
            self.assertEqual(combine([{"A": ()}]), ())
            self.assertEqual(combine([{"A": ALL, "B": ()}]), ALL)
        self.assertEqual(independent_contexts([{"A": ALL}, {"B": ALL}]), ALL)
        self.assertEqual(shared_contexts([{"A": ALL}, {"B": ALL}]), ())
        # Different labels cannot silently become the same persistent hypothesis.
        narrow = (Interval("1/4", "1/2"),)
        wide = (Interval(0, 1),)
        self.assertEqual(shared_contexts([{"A": narrow, "B": wide}, {"A": wide}]), narrow)
        self.assertEqual(independent_contexts([{"A": narrow, "B": wide}, {"A": wide}]), wide)

    def test_exact_input_and_observation_errors(self):
        for invalid in (True, False, 0.1, float("nan"), float("inf"), "nan", "inf", "1/0", ""):
            with self.subTest(invalid=invalid):
                with self.assertRaises(ValueError):
                    Interval(invalid)
                with self.assertRaises(ValueError):
                    known_values(invalid, "N")
                with self.assertRaises(ValueError):
                    contains(ALL, invalid)
        for lower, upper in ((-1, None), (1, 0), (0, -1), (0, True), (0, 0.5)):
            with self.subTest(lower=lower, upper=upper), self.assertRaises(ValueError):
                Interval(lower, upper)
        game = as_schedule(CashGame.exact(1, 1, 0, 1, -1, 1))
        for action in ("", "n", "deliver", None, True, 0):
            with self.subTest(action=action):
                with self.assertRaises(ValueError):
                    known_values(0, action)
                with self.assertRaises(ValueError):
                    compatibility(game, action)
        for response in ("", "r", "renew", True, 0):
            with self.subTest(response=response), self.assertRaises(ValueError):
                compatibility(game, "D", response)
        with self.assertRaises(ValueError):
            known_values(None, "N")
        for flag in (None, 0, 1, "yes"):
            with self.subTest(flag=flag), self.assertRaises(ValueError):
                known_values(0, "N", delivery_feasible=flag)
        for policy in (("X",), ("X", "R", "X"), ("R", "R"), ("X", "X"), ("X", "bad")):
            with self.subTest(policy=policy), self.assertRaises(ValueError):
                compatibility(game, "D", policy=policy)

    def test_invalid_sets_and_explicit_workload_limits(self):
        for invalid in (None, 1, True, "[0,1]", [None], [(0, 1)]):
            with self.subTest(invalid=invalid), self.assertRaises(ValueError):
                normalize(invalid)
        # A generator exceeding the interval cap is stopped promptly, even
        # though every interval would merge into one final component.
        with self.assertRaises(ValueError):
            normalize(repeat(Interval(0), MAX_INTERVALS + 1))
        for combine in (independent_contexts, shared_contexts):
            for invalid in (
                None, {}, "contexts", ({} for _ in range(1)),
                [{"": ALL}], [{True: ALL}], [None],
                [{}] * (MAX_CONTEXTS + 1),
                [{str(index): ALL for index in range(MAX_HYPOTHESES + 1)}],
            ):
                with self.subTest(combine=combine.__name__, invalid=type(invalid).__name__):
                    with self.assertRaises(ValueError):
                        combine(invalid)
            # Invalid later data must not be hidden by an earlier empty set.
            with self.assertRaises(ValueError):
                combine([{"A": ()}, {"A": [None]}])
        with self.assertRaises(ValueError):
            intersection((), [None])
        for combine in (union, intersection):
            with self.assertRaises(ValueError):
                combine(None)
            with self.assertRaises(ValueError):
                combine(*([ALL] * (MAX_CONTEXTS + 1)))
        for value in (
            "1" * (MAX_RATIONAL_CHARS + 1),
            f"1e{MAX_DECIMAL_EXPONENT + 1}",
            f"1e-{MAX_DECIMAL_EXPONENT + 1}",
            1 << MAX_RATIONAL_BITS,
            F(1, 1 << MAX_RATIONAL_BITS),
        ):
            with self.subTest(value_kind=type(value).__name__), self.assertRaises(ValueError):
                known_values(value, "N")
        self.assertEqual(known_values("-7.5e-1", "D"), (Interval("3/4"),))
        self.assertFalse(contains(ALL, -1))


class IdentificationRunnerTests(unittest.TestCase):
    def assert_artifact_rows(self, directory, summary):
        def rows(label):
            result = []
            for name in sorted(summary["artifacts"]):
                if name.startswith(label + "-") and name.endswith(".csv"):
                    with (directory / name).open(newline="") as handle:
                        result.extend(csv.DictReader(handle))
            return result

        config = json.loads(CONFIG.read_bytes())
        grid = config["grid"]
        values = (F(grid["material_delivery_value"]), F(grid["purpose_delivery_value"]))
        pair_rows, query_rows, witness_rows = rows("pairs"), rows("queries"), rows("witnesses")
        self.assertEqual((len(pair_rows), len(query_rows), len(witness_rows)), (450, 1800, 1100))
        games = {}
        for row in pair_rows:
            game = CashGame.exact(row["budget"], row["cost"], row["actor_return_n"],
                                  row["actor_return_d"], row["partner_surplus_n"], row["partner_surplus_d"])
            self.assertNotIn(row["pair_id"], games)
            games[row["pair_id"]] = game
            self.assertEqual(int(row["delivery_affordable"]), game.budget >= game.cost)
            supports = []
            for label, value in zip(("material", "purpose"), values):
                expected = {f"{item[0]}/{item[1]}" for item in public_support(game, value)}
                actual = set(filter(None, row[f"{label}_support"].split("|")))
                self.assertEqual(actual, expected)
                supports.append(expected)
                self.assertEqual(int(row[f"{label}_can_deliver"]),
                                 any(item.startswith("D/") for item in expected))
                self.assertEqual(int(row[f"{label}_must_deliver"]),
                                 all(item.startswith("D/") for item in expected))
            left, right = supports
            relation = ("equal" if left == right else
                        "material_proper_subset" if left < right else
                        "purpose_proper_subset" if left > right else
                        "partial_overlap" if left & right else "disjoint")
            self.assertEqual(row["relation"], relation)
            self.assertEqual(set(filter(None, row["common_support"].split("|"))), left & right)
            self.assertEqual(set(filter(None, row["material_only_support"].split("|"))), left - right)
            self.assertEqual(set(filter(None, row["purpose_only_support"].split("|"))), right - left)
        self.assertEqual(set(games.values()), set(config_grid(grid)))
        by_query = {}
        matching_by_query = {}
        expected_status_counts = Counter()
        for row in query_rows:
            self.assertNotIn(row["query_id"], by_query)
            by_query[row["query_id"]] = row
            game = games[row["pair_id"]]
            action, response = row["action"], row["response"]
            self.assertIn(action, ("N", "D"))
            self.assertIn(response, ("X", "R"))
            menu = feasible_menu(game)
            matching = [] if action not in menu else [policy for policy in direct_policies(game)
                                                       if policy[menu.index(action)] == response]
            matching_by_query[row["query_id"]] = set(matching)
            decoded = read_interval_notation(row["compatible_values"])
            self.assertEqual(int(row["interval_count"]), len(decoded))
            boundary = inequality_boundaries(game)
            for lower, upper in decoded:
                self.assertIn(lower, boundary)
                if upper is not None:
                    self.assertIn(upper, boundary)
            possible = False
            for value in exhaustive_probes(boundary):
                expected = bool(direct_witnesses(game, value, action, response))
                possible |= expected
                self.assertEqual(literal_interval_membership(decoded, value), expected)
            for label, value in zip(("material", "purpose"), values):
                self.assertEqual(int(row[f"{label}_compatible"]),
                                 bool(direct_witnesses(game, value, action, response)))
            status = ("infeasible_action" if action not in menu else
                      "incredible_response" if not matching else
                      "compatible" if possible else "no_nonnegative_value")
            self.assertEqual(row["status"], status)
            self.assertEqual(int(row["observation_matching_policies"]), len(matching))
            expected_status_counts[status] += 1
        for pair_id in games:
            actual = {(row["action"], row["response"])
                      for row in query_rows if row["pair_id"] == pair_id}
            self.assertEqual(actual, set(product(("N", "D"), ("X", "R"))))
        found_witnesses = {query_id: set() for query_id in by_query}
        nonempty_counts = Counter()
        for row in witness_rows:
            self.assertIn(row["query_id"], by_query)
            query = by_query[row["query_id"]]
            self.assertEqual(row["pair_id"], query["pair_id"])
            self.assertEqual((row["action"], row["response"]), (query["action"], query["response"]))
            game = games[row["pair_id"]]
            policy = (row["after_n"], row["after_d"]) if game.budget >= game.cost else (row["after_n"],)
            self.assertNotIn(policy, found_witnesses[row["query_id"]])
            found_witnesses[row["query_id"]].add(policy)
            self.assertIn(policy, matching_by_query[row["query_id"]])
            self.assertEqual((F(row["actor_cash"]), F(row["partner_cash"])),
                             terminal_cash(game, row["action"], row["response"]))
            if game.budget < game.cost:
                self.assertEqual(row["after_d"], "")
                self.assertEqual(row["delta_material_d_over_n"], "")
            else:
                expected_delta = (terminal_cash(game, "D", policy[1])[0]
                                  - terminal_cash(game, "N", policy[0])[0])
                self.assertEqual(F(row["delta_material_d_over_n"]), expected_delta)
            decoded = read_interval_notation(row["compatible_values"])
            boundary = inequality_boundaries(game)
            for lower, upper in decoded:
                self.assertIn(lower, boundary)
                if upper is not None:
                    self.assertIn(upper, boundary)
            possible = False
            for value in exhaustive_probes(boundary):
                expected = bool(direct_witnesses(game, value, row["action"], row["response"], policy=policy))
                possible |= expected
                self.assertEqual(literal_interval_membership(decoded, value), expected)
            nonempty_counts[row["query_id"]] += int(possible)
            self.assertEqual(row["status"], "compatible" if possible else "no_nonnegative_value")
            for label, value in zip(("material", "purpose"), values):
                self.assertEqual(int(row[f"{label}_compatible"]),
                                 bool(direct_witnesses(game, value, row["action"], row["response"], policy=policy)))
        self.assertEqual(found_witnesses, matching_by_query)
        for query_id, row in by_query.items():
            self.assertEqual(int(row["policies_with_nonempty_values"]), nonempty_counts[query_id])
        self.assertEqual(summary["query_status_counts"], dict(expected_status_counts))
        example_rows = rows("examples")
        self.assertTrue(example_rows)
        for row in example_rows:
            serialized = tuple((F(item["lower"]), None if item["upper"] is None else F(item["upper"]))
                               for item in json.loads(row["exact_intervals_json"]))
            self.assertEqual(serialized, read_interval_notation(row["compatible_values"]))

    def test_runner_reproduces_artifacts_and_exact_provenance(self):
        with tempfile.TemporaryDirectory() as temporary:
            first, second = Path(temporary) / "first", Path(temporary) / "second"
            summary = run_identification(CONFIG, first)
            again = run_identification(CONFIG, second)
            self.assertEqual(summary, again)
            self.assertEqual(summary["status"], "ok")
            self.assertTrue(summary["analytical_targets"]["all_matched"])
            self.assertTrue(all(row["computed"] == row["expected"] and row["matched"]
                                for row in summary["analytical_targets"]["checks"]))
            self.assertEqual((summary["paired_primitives"], summary["typed_games"],
                              summary["compatibility_queries"], summary["observation_matching_policy_rows"]),
                             (450, 900, 1800, 1100))
            self.assertEqual({path.name for path in first.iterdir()}, {"summary.json", *summary["artifacts"]})
            for path in first.iterdir():
                content = path.read_bytes()
                self.assertEqual(content, (second / path.name).read_bytes())
                self.assertLessEqual(len(content), SHARD_BYTES)
                if path.name != "summary.json":
                    self.assertEqual(summary["artifacts"][path.name], {
                        "bytes": len(content), "sha256": hashlib.sha256(content).hexdigest(),
                    })
            self.assertEqual(json.loads((first / "summary.json").read_bytes()), summary)
            ET.parse(first / "compatible-values.svg")
            provenance = summary["provenance"]
            self.assertEqual(provenance["model_version"], "identification_v1")
            self.assertEqual(provenance["config_sha256"], hashlib.sha256(CONFIG.read_bytes()).hexdigest())
            required_sources = {"competition_purpose/identification.py", "competition_purpose/identification_runner.py",
                                "competition_purpose/renewal.py", "docs/analysis/objective-identification-protocol.md"}
            self.assertLessEqual(required_sources, set(provenance["source_files_sha256"]))
            for name, digest in provenance["source_files_sha256"].items():
                self.assertEqual(digest, hashlib.sha256((ROOT / name).read_bytes()).hexdigest())
            source_bytes = b"".join(path.name.encode("utf-8") + b"\0" + path.read_bytes() + b"\0"
                                    for path in sorted((ROOT / "competition_purpose").glob("*.py")))
            self.assertEqual(provenance["model_source_sha256"], hashlib.sha256(source_bytes).hexdigest())
            self.assert_artifact_rows(first, summary)

    def test_runner_fixture_results_match_declared_controls(self):
        summary, _, _, _ = build(json.loads(CONFIG.read_bytes()))
        example = summary["examples"]

        def decoded(values):
            return tuple((F(item["lower"]), None if item["upper"] is None else F(item["upper"]))
                         for item in values)

        expectations = (
            (example["repetition"]["final"], ((F(0), None),)),
            (example["intervention"]["observations"][0]["cumulative_values"], ((F(7, 10), None),)),
            (example["intervention"]["final"], ((F(7, 10), F(4, 5)),)),
            (example["off_path"]["observed_response_only"]["values"], ((F(1, 4), None),)),
            (example["off_path"]["conditioned_on_complete_policy"]["values"], ((F(1), None),)),
            (example["public_information"]["action_only"]["values"], ((F(1, 4), None),)),
            (example["public_information"]["action_and_response"]["values"], ((F(1), None),)),
            (example["restricted_hypotheses"]["independent"], ((F(1, 4), F(5, 4)),)),
            (example["restricted_hypotheses"]["shared"], ((F(1, 4), F(1, 2)), (F(1), F(5, 4)))),
            (example["all_four_conventions"]["shared"], ((F(1, 4), F(5, 4)),)),
            (example["joint_inconsistency"]["independent"], ((F(1, 4), F(3, 4)),)),
            (example["joint_inconsistency"]["shared"], ()),
            (example["misstated_cost"]["assumed_costs"]["final"], ()),
            (example["misstated_cost"]["corrected_costs"]["final"], ((F(1, 4), F(1, 2)),)),
        )
        for actual, expected in expectations:
            self.assertEqual(decoded(actual), expected)
        self.assertTrue(example["misstated_cost"]["stable_value_compatible_with_corrected_costs"])
        self.assertFalse(example["misstated_cost"]["stable_value_compatible_with_assumed_costs"])
        self.assertTrue(example["public_information"]["action_only_equals_response_union"])

    def test_invalid_config_and_excessive_work_fail_before_output(self):
        template = json.loads(CONFIG.read_bytes())
        cases = []

        def case(path, value):
            item = copy.deepcopy(template)
            target = item
            for name in path[:-1]:
                target = target[name]
            target[path[-1]] = value
            cases.append(item)

        case(("schema_version",), True)
        case(("model",), "unknown")
        case(("extra_field",), 1)
        case(("grid", "budgets"), [0, "0"])
        case(("grid", "budgets"), [-1, 1])
        case(("grid", "budgets"), list(range(MAX_PAIRS // 225 + 1)))
        case(("grid", "renewal_returns"), [])
        case(("grid", "renewal_returns"), [0, 0.25])
        case(("grid", "delivery_cost"), 0)
        case(("grid", "delivery_cost"), "1/0")
        case(("grid", "purpose_delivery_value"), -1)
        case(("fixtures", "repeat_count"), 101)
        case(("fixtures", "intervention"), [])
        case(("fixtures", "corrected_value"), True)
        case(("fixtures", "public_information", "action"), "deliver")
        case(("fixtures", "off_path", "complete_policy"), ["X", "X"])
        case(("fixtures", "persistent_hypotheses", "A", "after_n"), "maybe")
        case(("fixtures", "all_tie_conventions", "XX", "after_d"), "R")
        with tempfile.TemporaryDirectory() as temporary:
            directory = Path(temporary)
            config, output = directory / "invalid.json", directory / "absent"
            existing = directory / "existing"
            existing.mkdir()
            sentinel = existing / "keep.txt"
            sentinel.write_bytes(b"existing artifact remains unchanged\n")
            for index, bad in enumerate(cases):
                with self.subTest(case=index):
                    with self.assertRaises(ValueError):
                        validate(bad)
                    config.write_text(json.dumps(bad))
                    with self.assertRaises(ValueError):
                        run_identification(config, output)
                    self.assertFalse(output.exists())
                    with self.assertRaises(ValueError):
                        run_identification(config, existing)
                    self.assertEqual({path.name for path in existing.iterdir()}, {"keep.txt"})
                    self.assertEqual(sentinel.read_bytes(), b"existing artifact remains unchanged\n")
            oversized = copy.deepcopy(template)
            oversized["description"] = "x" * (MAX_CONFIG_BYTES + 1)
            config.write_text(json.dumps(oversized))
            with self.assertRaises(ValueError):
                run_identification(config, output)
            self.assertFalse(output.exists())
            # This input is small enough to read but would make summary.json
            # exceed its artifact budget.  Failure must still precede mkdir.
            excessive_artifact = copy.deepcopy(template)
            excessive_artifact["description"] = "x" * SHARD_BYTES
            config.write_text(json.dumps(excessive_artifact))
            self.assertLess(config.stat().st_size, MAX_CONFIG_BYTES)
            with self.assertRaises(ValueError):
                run_identification(config, output)
            self.assertFalse(output.exists())

    def test_nonbenchmark_configuration_reports_mismatch_without_coercion(self):
        changed = json.loads(CONFIG.read_bytes())
        changed["grid"]["budgets"] = [0]
        summary, pairs, queries, _ = build(changed)
        self.assertEqual((len(pairs), len(queries)), (225, 900))
        self.assertEqual(summary["counts"]["affordable"]["pairs"], 0)
        self.assertEqual(summary["counts"]["unaffordable"]["identical_supports"], 225)
        self.assertFalse(summary["analytical_targets"]["all_matched"])
        self.assertEqual(summary["status"], "analytical_target_mismatch")
        failures = [row for row in summary["analytical_targets"]["checks"] if not row["matched"]]
        self.assertTrue(failures)
        self.assertTrue(all(row["computed"] != row["expected"] for row in failures))
        with tempfile.TemporaryDirectory() as temporary:
            directory = Path(temporary)
            config = directory / "changed.json"
            config.write_text(json.dumps(changed))
            run = subprocess.run([sys.executable, "-m", "competition_purpose.identification_runner",
                                  "--config", str(config), "--output", str(directory / "out")],
                                 cwd=ROOT, capture_output=True, text=True)
            self.assertEqual(run.returncode, 1, run.stderr)
            self.assertEqual(json.loads(run.stdout)["status"], "analytical_target_mismatch")
            self.assertTrue((directory / "out" / "summary.json").is_file())

    def test_valid_all_empty_examples_still_serialize_and_plot(self):
        # A valid but contradictory collection of observations must yield
        # explicit empty sets, including when every row in the figure is empty.
        config = json.loads(CONFIG.read_bytes())
        config["grid"]["budgets"] = [0]
        config["grid"]["renewal_returns"] = [0]
        config["grid"]["partner_surpluses"] = [-1]
        observation = {
            "schedule": {"budget": 0, "cost": 1, "return_n": 0, "return_d": 0,
                         "surplus_n": -1, "surplus_d": 1},
            "action": "D", "response": "R",
        }
        fixture = config["fixtures"]
        for name in ("repeat_observation", "public_information"):
            fixture[name] = copy.deepcopy(observation)
        fixture["off_path"] = {"observation": copy.deepcopy(observation), "complete_policy": ["X"]}
        for name in ("intervention", "contexts", "inconsistent_contexts", "assumed_cost_contexts", "corrected_cost_contexts"):
            fixture[name] = [copy.deepcopy(observation), copy.deepcopy(observation)]
        with tempfile.TemporaryDirectory() as temporary:
            directory = Path(temporary)
            config_file = directory / "all-empty.json"
            config_file.write_text(json.dumps(config))
            summary = run_identification(config_file, directory / "out")
            self.assertEqual(summary["status"], "analytical_target_mismatch")
            self.assertEqual(summary["examples"]["repetition"]["final"], [])
            self.assertEqual(summary["examples"]["restricted_hypotheses"]["shared"], [])
            self.assertEqual(summary["examples"]["joint_inconsistency"]["independent"], [])
            figure = ET.parse(directory / "out" / "compatible-values.svg")
            texts = " ".join(element.text or "" for element in figure.iter())
            self.assertEqual(texts.count("∅ empty set"), 12)

    def test_cli_replays_valid_config_and_rejects_bad_input_cleanly(self):
        with tempfile.TemporaryDirectory() as temporary:
            directory = Path(temporary)
            output = directory / "valid"
            valid = subprocess.run([sys.executable, "-m", "competition_purpose.identification_runner",
                                    "--config", str(CONFIG), "--output", str(output)],
                                   cwd=ROOT, capture_output=True, text=True)
            self.assertEqual(valid.returncode, 0, valid.stderr)
            self.assertEqual(json.loads(valid.stdout), {
                "status": "ok", "paired_primitives": 450,
                "compatibility_queries": 1800, "analytical_targets_matched": True,
            })
            invalid_config = directory / "invalid.json"
            invalid_config.write_text('{"schema_version":true}')
            invalid_output = directory / "invalid"
            invalid = subprocess.run([sys.executable, "-m", "competition_purpose.identification_runner",
                                      "--config", str(invalid_config), "--output", str(invalid_output)],
                                     cwd=ROOT, capture_output=True, text=True)
            self.assertEqual(invalid.returncode, 2)
            self.assertNotIn("Traceback", invalid.stderr)
            self.assertFalse(invalid_output.exists())


if __name__ == "__main__":
    unittest.main()
