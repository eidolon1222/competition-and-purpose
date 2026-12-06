"""CP-ID02 checks against an independent continuous literal-utility oracle.

The exhaustive cells are the predeclared synthetic cases, not observations
or probabilities.  The oracle knows no production inverse/projection code.
Checking all independently derived boundaries and cells, and rejecting any
unjustified production endpoint, covers the continuum for these inputs.
"""

from __future__ import annotations

from collections import Counter
import copy
import csv
from fractions import Fraction as F
import hashlib
from itertools import repeat
import json
from pathlib import Path
import subprocess
import sys
import tempfile
import unittest
import xml.etree.ElementTree as ET

from competition_purpose.identification import intersection, known_values
from competition_purpose.robust_identification import (
    MAX_DECIMAL_EXPONENT, MAX_MEASUREMENTS, MAX_OBSERVATIONS,
    MAX_RATIONAL_BITS, MAX_RATIONAL_CHARS, CostBand, CostMeasurement,
    Interval, JointSet, Observation, World, admissible, equivalent_worlds,
    exact, format_interval, identify, interval_json, joint_json,
    separation_window, translate_world, type_support, utility_difference,
    varying_cost_values, world_support,
)
from competition_purpose.robust_identification_runner import (
    MAX_BANDS, MAX_CASES, MAX_CONFIG_BYTES, MAX_RECORD_LENGTH, MAX_RETURN_VALUES,
    MODEL, SHARD_BYTES, build, run_robust_identification, validate,
)
from robust_identification_oracle import (
    DirectInterval, LiteralProblem, cell_probes, cost_boundaries, cost_probes,
    cost_probes_at_value, direct_cost_membership, direct_cost_section,
    direct_guaranteed_separation, direct_joint_membership, direct_shared_value,
    direct_support, direct_threshold_membership, direct_type_support,
    direct_value_section, direct_varying_value, independent_grid_counts,
    intervention_boundaries, interval_membership, projected_costs,
    projected_thresholds, projected_values, protocol_problems,
    threshold_boundaries, threshold_probes, value_boundaries, value_probes,
    value_probes_at_cost,
)


ROOT = Path(__file__).resolve().parents[1]
CONFIG = ROOT / "configs/robust_objective_identification.json"


def as_joint(problem):
    """Adapt inputs only.  Expected answers never inspect this object."""
    return identify(CostBand(problem.lower, problem.upper, problem.budget),
                    tuple(Observation(r, action) for r, action in problem.observations))


def endpoints(interval):
    return None if interval is None else (interval.lower, interval.upper)


def has(interval, value):
    return interval is not None and interval.contains(value)


def decode_interval_notation(text):
    """Decode the public exact CSV notation independently of production."""
    if text == "empty":
        return None
    if text[0] not in "([" or text[-1] not in ")]":
        raise ValueError(f"invalid interval notation: {text}")
    lower, upper = text[1:-1].split(",")
    lo, hi = None if lower == "-inf" else F(lower), None if upper == "inf" else F(upper)
    if lo is None and text[0] != "(":
        raise ValueError("negative infinity must be open")
    if hi is None and text[-1] != ")":
        raise ValueError("positive infinity must be open")
    if lo is not None and hi is not None and lo > hi:
        raise ValueError("reversed interval")
    return (lo, hi, text[0] == "[", text[-1] == "]")


def notation_membership(decoded, value):
    if decoded is None:
        return False
    lower, upper, lower_closed, upper_closed = decoded
    return ((lower is None or value > lower or (value == lower and lower_closed))
            and (upper is None or value < upper or (value == upper and upper_closed)))


def decoded_json_interval(value):
    if value is None:
        return None
    return (None if value["lower"] is None else F(value["lower"]),
            None if value["upper"] is None else F(value["upper"]),
            value["lower_closed"], value["upper_closed"])


def closed_encoding(expected):
    return None if expected is None else (
        expected.lower, expected.upper, expected.lower is not None, expected.upper is not None)


def literal_classification(interval):
    if interval is None:
        return "empty"
    if interval.lower == interval.upper:
        return "singleton"
    if interval.lower is None or interval.upper is None:
        return "unbounded"
    return "bounded_nonsingleton"


class RobustIdentificationTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.problems = protocol_problems()

    def assert_closed_projection(self, actual, expected, permitted):
        if expected is None:
            self.assertIsNone(actual)
            return
        self.assertIsInstance(actual, Interval)
        self.assertEqual(endpoints(actual), tuple(expected))
        for endpoint, closed in ((actual.lower, actual.lower_closed),
                                 (actual.upper, actual.upper_closed)):
            self.assertEqual(closed, endpoint is not None)
            if endpoint is not None:
                self.assertIsInstance(endpoint, F)
                self.assertIn(endpoint, permitted)

    def assert_literal_witness(self, problem, witness, expected):
        if not expected:
            self.assertIsNone(witness)
        else:
            self.assertIsInstance(witness, World)
            self.assertTrue(direct_joint_membership(problem, witness.value, witness.cost),
                            (problem, witness))

    def assert_joint_against_literal(self, problem):
        joint = as_joint(problem)
        value_expected = projected_values(problem)
        cost_expected = projected_costs(problem)
        threshold_expected = projected_thresholds(problem)
        self.assert_closed_projection(joint.value_projection(), value_expected,
                                      value_boundaries(problem))
        self.assert_closed_projection(joint.cost_projection(), cost_expected,
                                      cost_boundaries(problem))
        self.assert_closed_projection(joint.threshold_projection(), threshold_expected,
                                      threshold_boundaries(problem))
        self.assert_closed_projection(joint.varying_cost_projection(),
                                      projected_values(problem, varying=True),
                                      value_boundaries(problem))
        self.assertEqual(joint.empty, value_expected is None)
        self.assertEqual(tuple((o.return_value, o.action) for o in joint.observations),
                         problem.observations)
        self.assert_literal_witness(problem, joint.witness(), not joint.empty)
        for value in value_probes(problem):
            expected = direct_shared_value(problem, value)
            self.assertEqual(has(joint.value_projection(), value), expected)
            self.assertEqual(has(joint.varying_cost_projection(), value),
                             direct_varying_value(problem, value))
            section = joint.cost_section(value)
            self.assertEqual(endpoints(section), direct_cost_section(problem, value))
            witness = joint.witness(value)
            self.assert_literal_witness(problem, witness, expected)
            if witness is not None:
                self.assertEqual(witness.value, value)
            for cost in cost_probes_at_value(problem, value):
                literal = direct_joint_membership(problem, value, cost)
                self.assertEqual(joint.contains(value, cost), literal)
                self.assertEqual(has(section, cost), literal)
        for cost in cost_probes(problem):
            expected = direct_cost_membership(problem, cost)
            self.assertEqual(has(joint.cost_projection(), cost), expected)
            section = joint.value_section(cost)
            self.assertEqual(endpoints(section), direct_value_section(problem, cost))
            for value in value_probes_at_cost(problem, cost):
                self.assertEqual(has(section, value),
                                 direct_joint_membership(problem, value, cost))
            witness = joint.cost_witness(cost)
            self.assert_literal_witness(problem, witness, expected)
            if witness is not None:
                self.assertEqual(witness.cost, cost)
        for theta in threshold_probes(problem):
            expected = direct_threshold_membership(problem, theta)
            self.assertEqual(has(joint.threshold_projection(), theta), expected)
            witness = joint.threshold_witness(theta)
            self.assert_literal_witness(problem, witness, expected)
            if witness is not None:
                self.assertEqual(witness.cost - witness.value, theta)
        self.assertIsNone(joint.cost_section(-1))
        self.assertIsNone(joint.witness(-1))
        for cost in (problem.lower - 1, problem.upper + 1):
            self.assertIsNone(joint.value_section(cost))
            self.assertIsNone(joint.cost_witness(cost))
            self.assertFalse(joint.contains(0, cost))
        return joint

    def test_predeclared_grid_all_continuous_projections_sections_and_witnesses(self):
        self.assertEqual(len(self.problems), 2532)
        for problem in self.problems:
            with self.subTest(problem=problem):
                self.assert_joint_against_literal(problem)

    def test_grid_classifications_are_independently_computed(self):
        actual = Counter()
        for problem in self.problems:
            joint = as_joint(problem)
            values, varying = joint.value_projection(), joint.varying_cost_projection()
            actual["cases"] += 1
            actual["shared_empty" if values is None else "shared_nonempty"] += 1
            actual["varying_empty" if varying is None else "varying_nonempty"] += 1
            actual["same_value_projection" if values == varying
                   else "different_value_projection"] += 1
            if values is not None:
                actual["value_singleton" if values.is_singleton else "value_nonsingleton"] += 1
                actual["value_unbounded" if values.upper is None else "value_bounded"] += 1
                actual["cost_singleton"] += joint.cost_projection().is_singleton
                actual["threshold_singleton"] += joint.threshold_projection().is_singleton
        self.assertEqual(dict(actual), independent_grid_counts(self.problems))

    def test_zero_width_recovers_cp_id01_and_literal_utility_sets(self):
        checked = 0
        for problem in self.problems:
            if problem.lower != problem.upper:
                continue
            old = intersection(*(known_values(r - problem.lower, action)
                                 for r, action in problem.observations))
            current = as_joint(problem).value_projection()
            self.assertEqual(endpoints(current), projected_values(problem))
            self.assertEqual(() if current is None else (endpoints(current),),
                             tuple((item.lower, item.upper) for item in old))
            checked += 1
        self.assertEqual(checked, 3 * 211)

    def test_main_fraction_example_return_probe_and_cost_measurement(self):
        problem = LiteralProblem.exact("1/4", 1, 2,
                                       (("3/10", "D"), ("1/5", "N")))
        joint = self.assert_joint_against_literal(problem)
        self.assertEqual(endpoints(joint.threshold_projection()), (F(1, 5), F(3, 10)))
        self.assertEqual(endpoints(joint.value_projection()), (F(0), F(4, 5)))
        worlds = (World(0, "1/4"), World("3/4", 1))
        for action, expected in (("D", (F(0), F(4, 5))),
                                 ("N", (F(0), F(3, 4)))):
            after = joint.with_observation(Observation("1/4", action))
            self.assertEqual(endpoints(after.value_projection()), expected)
            for world in worlds:
                self.assertTrue(after.contains(world.value, world.cost))
        measured = joint.measure_cost(1, "1/20")
        self.assertEqual(measured.band, joint.band)
        self.assertEqual(measured.effective_band, CostBand("19/20", 1, 2))
        self.assertEqual(endpoints(measured.value_projection()), (F(13, 20), F(4, 5)))
        self.assertFalse(has(measured.value_projection(), F(0)))
        self.assertTrue(has(measured.value_projection(), F(3, 4)))
        self.assertEqual(joint.measurements, ())
        self.assertEqual(measured.measurements, (CostMeasurement(1, "1/20"),))
        expected = LiteralProblem.exact("19/20", 1, 2, problem.observations)
        for value in value_probes(expected):
            self.assertEqual(has(measured.value_projection(), value),
                             direct_shared_value(expected, value))
        known = identify(CostBand(1, 1, 2), joint.observations)
        self.assertEqual(endpoints(known.value_projection()), (F(7, 10), F(4, 5)))

    def test_exact_threshold_retains_cost_value_dependence(self):
        joint = identify(CostBand("1/4", 1, 2),
                         (Observation("1/4", "D"), Observation("1/4", "N")))
        self.assertEqual(endpoints(joint.threshold_projection()), (F(1, 4), F(1, 4)))
        self.assertEqual(endpoints(joint.value_projection()), (F(0), F(3, 4)))
        self.assertTrue(joint.contains(0, "1/4"))
        self.assertTrue(joint.contains("3/4", 1))
        # A Cartesian product of the marginal projections would admit this.
        self.assertFalse(joint.contains(0, 1))
        measured = joint.measure_cost(1, "1/20")
        self.assertEqual(endpoints(measured.value_projection()), (F(7, 10), F(3, 4)))

    def test_shared_cost_coincidence_and_reversal_characterization(self):
        for problem in self.problems:
            d = [r for r, action in problem.observations if action == "D"]
            n = [r for r, action in problem.observations if action == "N"]
            consistent = not d or not n or max(n) <= min(d)
            shared = projected_values(problem)
            varying = projected_values(problem, varying=True)
            if consistent or varying is None:
                self.assertEqual(shared, varying)
            else:
                self.assertIsNone(shared)
                self.assertLessEqual(max(n), problem.upper)
                self.assertGreater(max(n) - min(d), 0)
                self.assertLessEqual(max(n) - min(d), problem.upper - problem.lower)
        reverse = LiteralProblem.exact("1/4", 1, 2,
                                       (("1/5", "D"), ("3/10", "N")))
        joint = self.assert_joint_against_literal(reverse)
        self.assertEqual(joint.contradiction, "return_order_reversal")
        self.assertEqual(endpoints(joint.varying_cost_projection()), (F(1, 20), F(7, 10)))
        self.assertEqual(varying_cost_values(joint.band, joint.observations),
                         joint.varying_cost_projection())
        self.assertIn("D", direct_support(F(2), F(1, 4), F(2, 5), F(1, 5)))
        self.assertIn("N", direct_support(F(2), F(1), F(2, 5), F(3, 10)))

    def test_unknown_cost_singleton_and_impossible_n_above_upper_cost(self):
        band = CostBand("1/4", 1, 2)
        singleton = identify(band, (Observation(1, "N"),))
        self.assertEqual(endpoints(singleton.value_projection()), (F(0), F(0)))
        self.assertEqual(endpoints(singleton.cost_projection()), (F(1), F(1)))
        self.assertEqual(singleton.witness(), World(0, 1))
        impossible = identify(band, (Observation("5/4", "N"),))
        self.assertTrue(impossible.empty)
        self.assertEqual(impossible.contradiction, "nonnegative_value_impossible")
        for projection in (impossible.value_projection(), impossible.cost_projection(),
                           impossible.threshold_projection()):
            self.assertIsNone(projection)
        for problem in self.problems:
            if problem.lower == problem.upper:
                continue
            joint = as_joint(problem)
            values = joint.value_projection()
            if values is not None and values.is_singleton:
                self.assertEqual(values.lower, 0)
                self.assertEqual(joint.lower_threshold, problem.upper)
                self.assertEqual(joint.witness(), World(0, problem.upper))

    def test_delivery_below_all_possible_costs_identifies_positive_value(self):
        problem = LiteralProblem.exact("1/4", 1, 2, (("1/5", "D"),))
        joint = self.assert_joint_against_literal(problem)
        self.assertEqual(endpoints(joint.value_projection()), (F(1, 20), None))
        self.assertFalse(has(joint.value_projection(), 0))
        self.assertTrue(has(joint.value_projection(), F(1, 20)))

    def test_redundant_observations_and_appending_constraints(self):
        band = CostBand("1/4", 1, 2)
        initial = identify(band)
        repeated = initial.with_observation(Observation("3/2", "D"))
        for _ in range(10):
            repeated = repeated.with_observation(Observation("3/2", "D"))
        self.assertEqual(initial.value_projection(), repeated.value_projection())
        self.assertEqual(initial.cost_projection(), repeated.cost_projection())
        self.assertEqual(initial.threshold_projection(), repeated.threshold_projection())
        tied = repeated.with_observation(Observation("1/4", "D"))
        tied = tied.with_observation(Observation("1/4", "N"))
        self.assertEqual(endpoints(tied.threshold_projection()), (F(1, 4), F(1, 4)))
        for value in (F(0), F(1, 4), F(3, 4), F(1), F(2)):
            self.assertFalse(has(tied.value_projection(), value)
                             and not has(repeated.value_projection(), value))

    def test_admissible_shift_domain_and_all_real_utility_invariance(self):
        band = CostBand("1/4", 1, 2)
        for world in (World(0, "1/4"), World(0, 1), World("3/4", 1), World(2, "1/2")):
            lower = max(band.lower - world.cost, -world.value)
            upper = band.upper - world.cost
            for shift in (lower - 1, lower, (lower + upper) / 2, upper, upper + 1):
                allowed = world.value + shift >= 0 and band.lower <= world.cost + shift <= band.upper
                if not allowed:
                    with self.assertRaises(ValueError):
                        translate_world(world, shift, band)
                    continue
                shifted = translate_world(world, shift, band)
                self.assertTrue(admissible(shifted, band))
                self.assertEqual(shifted, World(world.value + shift, world.cost + shift))
                self.assertEqual(shifted.threshold, world.threshold)
                for r in map(F, (-100, -1, 0, "1/4", 1, 100)):
                    self.assertEqual(utility_difference(world, r), utility_difference(shifted, r))
                    self.assertEqual(world_support(world, r), world_support(shifted, r))
                    self.assertEqual(world_support(world, r),
                                     direct_support(band.budget, world.cost, world.value, r))
        for inadmissible in (World(-1, "1/2"), World(0, 0), World(0, 2)):
            self.assertFalse(admissible(inadmissible, band))
            with self.assertRaises(ValueError):
                translate_world(inadmissible, 0, band)

    def test_nonnegative_return_saturation_and_selected_action_boundary(self):
        negative = (World(1, "1/4"), World(1, "1/2"))
        zero = World("1/4", "1/4")
        self.assertNotEqual(negative[0].threshold, negative[1].threshold)
        for r in map(F, (0, "1/100", "1/4", 1, 100)):
            self.assertEqual(world_support(negative[0], r), {"D"})
            self.assertEqual(world_support(negative[1], r), {"D"})
            self.assertIn("D", world_support(zero, r))
        self.assertEqual(world_support(zero, 0), {"N", "D"})
        all_d = identify(CostBand("1/4", 1, 2),
                         tuple(Observation(r, "D") for r in (0, "1/4", 1, 100)))
        self.assertEqual(endpoints(all_d.threshold_projection()), (None, F(0)))
        self.assertTrue(all_d.contains(zero.value, zero.cost))
        for world in negative:
            self.assertTrue(all_d.contains(world.value, world.cost))
        # All-real interventions can distinguish distinct negative thresholds.
        middle = sum(world.threshold for world in negative) / 2
        self.assertNotEqual(world_support(negative[0], middle),
                            world_support(negative[1], middle))

    def test_exact_separator_windows_against_literal_cost_union_support(self):
        seen = set()
        for problem in self.problems:
            key = (problem.lower, problem.upper)
            if key in seen:
                continue
            seen.add(key)
            band = CostBand(problem.lower, problem.upper, problem.budget)
            for purpose in map(F, ("1/4", "3/4", "3/2")):
                window = separation_window(band, purpose)
                boundaries = intervention_boundaries(problem, purpose)
                expected_any = False
                for r in cell_probes(boundaries, upper_tail=True):
                    expected = direct_guaranteed_separation(problem, purpose, r)
                    expected_any |= expected
                    self.assertEqual(has(window, r), expected, (band, purpose, r, window))
                    for value in (F(0), purpose):
                        self.assertEqual(type_support(band, value, r),
                                         direct_type_support(problem, value, r))
                self.assertEqual(window is not None, expected_any)
                if window is not None:
                    self.assertIn(window.lower, boundaries)
                    self.assertIn(window.upper, boundaries)
                    self.assertFalse(window.upper_closed)
                worlds = equivalent_worlds(band, purpose)
                self.assertEqual(worlds is None, expected_any)
                if worlds is not None:
                    self.assertEqual(tuple(world.value for world in worlds), (F(0), purpose))
                    self.assertTrue(all(admissible(world, band) for world in worlds))
                    self.assertEqual(worlds[0].threshold, worlds[1].threshold)
                    for r in (*cell_probes(boundaries, upper_tail=True), F(-1)):
                        self.assertEqual(world_support(worlds[0], r), world_support(worlds[1], r))
        self.assertEqual(len(seen), 12)

    def test_separator_open_endpoints_zero_and_width_boundaries(self):
        self.assertEqual(separation_window(CostBand("1/4", "1/2", 2)),
                         Interval(0, "1/4", True, False))
        self.assertEqual(separation_window(CostBand("1/4", "3/4", 2)),
                         Interval(0, "1/4", False, False))
        band = CostBand("1/2", 1, 2)
        self.assertEqual(separation_window(band), Interval("1/4", "1/2", False, False))
        self.assertEqual(type_support(band, 0, "1/4"), {"N"})
        self.assertEqual(type_support(band, "3/4", "1/4"), {"N", "D"})
        self.assertEqual(type_support(band, 0, "1/2"), {"N", "D"})
        self.assertEqual(type_support(band, "3/4", "1/2"), {"D"})
        for upper in (1, "5/4"):
            self.assertIsNone(separation_window(CostBand("1/4", upper, 2)))
            self.assertIsNotNone(equivalent_worlds(CostBand("1/4", upper, 2)))

    def test_measurement_precision_intersection_and_explicit_contradiction(self):
        original = identify(CostBand("1/4", 1, 2), (Observation("1/4", "D"),))
        broad = original.measure_cost("1/2", 2)
        self.assertEqual(broad.effective_band, original.band)
        exact_cost = broad.measure_cost("3/4", 0)
        self.assertEqual(exact_cost.effective_band, CostBand("3/4", "3/4", 2))
        self.assertEqual(endpoints(exact_cost.value_projection()), (F(1, 2), None))
        contradictory = original.measure_cost(2, "1/20")
        self.assertTrue(contradictory.empty)
        self.assertIsNone(contradictory.effective_band)
        self.assertEqual(contradictory.contradiction, "inconsistent_cost_measurement")
        self.assertEqual(contradictory.band, original.band)
        for result in (contradictory.value_projection(), contradictory.cost_projection(),
                       contradictory.threshold_projection(), contradictory.varying_cost_projection(),
                       contradictory.cost_section(1), contradictory.value_section(1),
                       contradictory.witness(), contradictory.cost_witness(1),
                       contradictory.threshold_witness(0)):
            self.assertIsNone(result)
        self.assertFalse(contradictory.contains(1, 1))
        self.assertTrue(exact_cost.measure_cost("1/2", 0).empty)
        self.assertEqual(len(original.measurements), 0)

    def test_exact_interval_and_joint_serialization_preserve_constraints(self):
        cases = (None, Interval(None, None), Interval(None, -1),
                 Interval(-1, 0), Interval(0, None), Interval(0, 0),
                 Interval(0, 1, False, False), Interval(0, 1, True, False))
        for interval in cases:
            encoded = interval_json(interval)
            decoded = decode_interval_notation(format_interval(interval))
            if interval is None:
                self.assertIsNone(encoded)
                self.assertIsNone(decoded)
            else:
                self.assertEqual(decoded, (interval.lower, interval.upper,
                                           interval.lower_closed, interval.upper_closed))
                self.assertEqual(encoded, {
                    "lower": None if interval.lower is None else str(interval.lower),
                    "upper": None if interval.upper is None else str(interval.upper),
                    "lower_closed": interval.lower_closed,
                    "upper_closed": interval.upper_closed})
        joint = identify(CostBand("1/4", 1, 2), (Observation("1/4", "D"),)).measure_cost(1, "1/20")
        data = json.loads(json.dumps(joint_json(joint)))
        self.assertEqual(data["prior_cost_band"], {"lower": "1/4", "upper": "1", "budget": "2"})
        self.assertEqual(data["effective_cost_band"], {"lower": "19/20", "upper": "1", "budget": "2"})
        self.assertEqual(data["observations"], [{"return": "1/4", "action": "D"}])
        self.assertEqual(data["cost_measurements"], [{"reading": "1", "absolute_error": "1/20"}])
        self.assertEqual(data["threshold_constraints"], {"lower": None, "upper": "1/4"})
        witness = data["witness"]
        self.assertTrue(joint.contains(F(witness["value"]), F(witness["cost"])))

    def test_invalid_exact_inputs_and_model_domains(self):
        for invalid in (True, False, 0.1, float("nan"), float("inf"),
                        "nan", "inf", "1/0", "", None):
            for operation in (lambda x: CostBand(x, 1, 2),
                              lambda x: Observation(x, "D"),
                              lambda x: CostMeasurement(x, 0),
                              lambda x: World(x, 1)):
                with self.subTest(invalid=invalid, operation=operation), self.assertRaises(ValueError):
                    operation(invalid)
        for arguments in ((0, 1, 2), (-1, 1, 2), (1, "1/2", 2),
                          (1, 2, "3/2"), (1, 1, -1)):
            with self.subTest(arguments=arguments), self.assertRaises(ValueError):
                CostBand(*arguments)
        with self.assertRaises(ValueError):
            Observation(-1, "D")
        for action in (None, True, 0, "", "n", "deliver"):
            with self.subTest(action=action), self.assertRaises(ValueError):
                Observation(0, action)
        with self.assertRaises(ValueError):
            CostMeasurement(1, -1)
        for arguments in ((1, 0), (0, 0, False, True), (0, 0, True, False),
                          (0, 1, 1, True), (0, 1, True, None)):
            with self.subTest(arguments=arguments), self.assertRaises(ValueError):
                Interval(*arguments)
        band = CostBand("1/4", 1, 2)
        for function in (separation_window, equivalent_worlds):
            for purpose in (0, -1, True, 0.75):
                with self.subTest(function=function.__name__, purpose=purpose), self.assertRaises(ValueError):
                    function(band, purpose)
        for value, r in ((-1, 0), (0, -1)):
            with self.assertRaises(ValueError):
                type_support(band, value, r)

    def test_invalid_collections_late_errors_and_bounded_resource_inputs(self):
        band, observation = CostBand("1/4", 1, 2), Observation(0, "D")
        for invalid in (None, 1, True, "observations", [None], [(0, "D")]):
            with self.subTest(invalid=invalid), self.assertRaises(ValueError):
                identify(band, invalid)
        with self.assertRaises(ValueError):
            identify(None)
        with self.assertRaises(ValueError):
            identify(band, (Observation(2, "N"), None))
        with self.assertRaises(ValueError):
            identify(band, repeat(observation, MAX_OBSERVATIONS + 1))
        with self.assertRaises(ValueError):
            JointSet(band, (), repeat(CostMeasurement(1, 0), MAX_MEASUREMENTS + 1))
        with self.assertRaises(ValueError):
            JointSet(band, (), (CostMeasurement(2, 0), None))
        for value in ("1" * (MAX_RATIONAL_CHARS + 1),
                      f"1e{MAX_DECIMAL_EXPONENT + 1}",
                      f"1e-{MAX_DECIMAL_EXPONENT + 1}",
                      1 << MAX_RATIONAL_BITS, F(1, 1 << MAX_RATIONAL_BITS)):
            with self.subTest(kind=type(value).__name__), self.assertRaises(ValueError):
                Observation(value, "D")
        self.assertEqual(Observation("2.5e-1", "D"), Observation("1/4", "D"))


class RobustIdentificationRunnerTests(unittest.TestCase):
    def assert_count_dictionary(self, actual, problems):
        expected = independent_grid_counts(problems)
        self.assertEqual(actual["records"], expected["cases"])
        for key in ("shared_nonempty", "shared_empty", "varying_nonempty", "varying_empty",
                    "same_value_projection", "different_value_projection", "value_singleton",
                    "value_unbounded", "value_bounded", "cost_singleton", "threshold_singleton"):
            self.assertEqual(actual[key], expected.get(key, 0), key)
        self.assertEqual(actual["shared_nonempty"] - actual["value_singleton"],
                         expected.get("value_nonsingleton", 0))
        self.assertEqual(actual["shared_empty_varying_nonempty"],
                         expected.get("different_value_projection", 0))
        self.assertEqual(actual["different_nonempty_value_projection"], 0)
        for name, projection in (
            ("shared_value_classes", projected_values),
            ("varying_value_classes", lambda p: projected_values(p, varying=True)),
            ("shared_cost_classes", projected_costs),
            ("shared_threshold_classes", projected_thresholds),
        ):
            self.assertEqual(actual[name], dict(Counter(literal_classification(projection(p))
                                                       for p in problems)))

    def assert_serialized_artifacts(self, directory, summary):
        def rows(label):
            answer = []
            for name in sorted(summary["artifacts"]):
                if name.startswith(label + "-") and name.endswith(".csv"):
                    with (directory / name).open(newline="") as handle:
                        answer.extend(csv.DictReader(handle))
            return answer

        config = json.loads(CONFIG.read_bytes())
        problems = protocol_problems()
        expected_problems = set(problems)
        records, supports, windows = rows("records"), rows("supports"), rows("separation-windows")
        self.assertEqual(len(records), len(problems))
        self.assertEqual(len(supports), summary["support_rows"])
        self.assertEqual(len(windows), summary["window_rows"])
        self.assertEqual({int(row["record_id"]) for row in records}, set(range(1, len(records) + 1)))
        found = set()
        bands = {}
        contradictions = Counter()
        for row in records:
            observed = json.loads(row["observations_json"])
            problem = LiteralProblem.exact(row["cost_lower"], row["cost_upper"], row["budget"],
                                           ((o["return"], o["action"]) for o in observed))
            self.assertNotIn(problem, found)
            found.add(problem)
            self.assertIn(problem, expected_problems)
            band = (problem.lower, problem.upper, problem.budget)
            self.assertEqual(bands.setdefault(row["band_id"], band), band)
            self.assertEqual(int(row["record_length"]), len(problem.observations))
            d = [r for r, action in problem.observations if action == "D"]
            n = [r for r, action in problem.observations if action == "N"]
            self.assertEqual(row["constraint_lower_theta"], str(max(n)) if n else "-inf")
            self.assertEqual(row["constraint_upper_theta"], str(min(d)) if d else "inf")
            value = projected_values(problem)
            varying = projected_values(problem, varying=True)
            for field, classification, expected, boundary in (
                ("value_projection", "value_class", value, value_boundaries(problem)),
                ("cost_projection", "cost_class", projected_costs(problem), cost_boundaries(problem)),
                ("threshold_projection", "threshold_class", projected_thresholds(problem), threshold_boundaries(problem)),
                ("varying_cost_value_projection", "varying_value_class", varying, value_boundaries(problem)),
            ):
                decoded = decode_interval_notation(row[field])
                self.assertEqual(decoded, closed_encoding(expected), (problem, field))
                self.assertEqual(row[classification], literal_classification(expected))
                if decoded is not None:
                    for endpoint in decoded[:2]:
                        if endpoint is not None:
                            self.assertIn(endpoint, boundary)
            self.assertEqual(int(row["joint_empty"]), value is None)
            expected_contradiction = ("return_order_reversal" if n and d and max(n) > min(d)
                                      else "nonnegative_value_impossible" if n and max(n) > problem.upper
                                      else "")
            self.assertEqual(row["contradiction"], expected_contradiction)
            if expected_contradiction:
                contradictions[expected_contradiction] += 1
            expected_relation = "same" if value == varying else "shared_empty_varying_nonempty"
            self.assertEqual(row["shared_varying_relation"], expected_relation)
            if value is None:
                self.assertEqual((row["witness_value"], row["witness_cost"]), ("", ""))
            else:
                self.assertTrue(direct_joint_membership(problem, F(row["witness_value"]),
                                                       F(row["witness_cost"])))
        self.assertEqual(found, expected_problems)
        self.assertEqual(summary["counts"]["contradiction_categories"], dict(contradictions))
        self.assert_count_dictionary(summary["counts"], problems)
        for item in summary["by_cost_band"]:
            chosen = tuple(p for p in problems
                           if p.lower == F(item["cost_lower"]) and p.upper == F(item["cost_upper"]))
            self.assertEqual(len(chosen), 211)
            self.assert_count_dictionary(item["counts"], chosen)

        expected_bands = {("grid", label): band for label, band in bands.items()}
        expected_bands.update({("control", item["name"]):
                               (F(item["band"]["lower"]), F(item["band"]["upper"]), F(item["band"]["budget"]))
                               for item in config["fixtures"]["separation_bands"]})
        windows_by_key = {}
        for row in windows:
            key = row["source"], row["band_id"]
            self.assertNotIn(key, windows_by_key)
            windows_by_key[key] = row
            a, b, budget = expected_bands[key]
            problem = LiteralProblem(a, b, budget)
            purpose = F(row["purpose_value"])
            self.assertEqual(purpose, F(config["grid"]["purpose_value"]))
            self.assertEqual((F(row["cost_lower"]), F(row["cost_upper"]), F(row["budget"])),
                             (a, b, budget))
            self.assertEqual(F(row["cost_width"]), b - a)
            decoded = decode_interval_notation(row["window"])
            boundaries = intervention_boundaries(problem, purpose)
            expected_any = False
            for r in cell_probes(boundaries, upper_tail=True):
                expected = direct_guaranteed_separation(problem, purpose, r)
                expected_any |= expected
                self.assertEqual(notation_membership(decoded, r), expected)
            self.assertEqual(int(row["window_exists"]), expected_any)
            self.assertEqual(int(row["zero_in_window"]), direct_guaranteed_separation(problem, purpose, F(0)))
            if decoded is not None:
                self.assertEqual((F(row["lower"]), F(row["upper"]),
                                  bool(int(row["lower_closed"])), bool(int(row["upper_closed"]))), decoded)
                self.assertTrue(all(endpoint in boundaries for endpoint in decoded[:2]))
                self.assertEqual((row["equivalent_material_cost"], row["equivalent_purpose_cost"],
                                  row["equivalent_threshold"]), ("", "", ""))
            else:
                self.assertEqual((row["lower"], row["upper"], row["lower_closed"], row["upper_closed"]),
                                 ("", "", "", ""))
                c0, cp = F(row["equivalent_material_cost"]), F(row["equivalent_purpose_cost"])
                theta = F(row["equivalent_threshold"])
                self.assertTrue(a <= c0 <= b and a <= cp <= b)
                self.assertEqual((c0, cp - purpose), (theta, theta))
        self.assertEqual(set(windows_by_key), set(expected_bands))
        self.assertEqual(summary["separation_grid_bands_with_window"],
                         sum(int(row["window_exists"]) for key, row in windows_by_key.items()
                             if key[0] == "grid"))

        seen_returns = {key: set() for key in expected_bands}
        configured = {F(r) for r in config["grid"]["returns"]}
        for row in supports:
            key = row["source"], row["band_id"]
            a, b, budget = expected_bands[key]
            problem = LiteralProblem(a, b, budget)
            purpose, r = F(row["purpose_value"]), F(row["return"])
            self.assertNotIn(r, seen_returns[key])
            seen_returns[key].add(r)
            self.assertEqual((F(row["cost_lower"]), F(row["cost_upper"])), (a, b))
            self.assertEqual(purpose, F(config["grid"]["purpose_value"]))
            material = direct_type_support(problem, F(0), r)
            purposeful = direct_type_support(problem, purpose, r)
            self.assertEqual(set(filter(None, row["material_support"].split("|"))), material)
            self.assertEqual(set(filter(None, row["purpose_support"].split("|"))), purposeful)
            self.assertEqual(set(filter(None, row["common_support"].split("|"))), material & purposeful)
            expected = direct_guaranteed_separation(problem, purpose, r)
            self.assertEqual(int(row["guaranteed_separation"]), expected)
            self.assertEqual(int(row["in_exact_window"]), expected)
            self.assertEqual(int(row["configured_return"]), r in configured)
            self.assertEqual(int(row["mathematical_boundary"]), r in intervention_boundaries(problem, purpose))
        for key, band in expected_bands.items():
            self.assertEqual(seen_returns[key], configured | intervention_boundaries(
                LiteralProblem(*band), F(config["grid"]["purpose_value"])))

    def test_runner_replay_exact_provenance_and_every_serialized_row(self):
        with tempfile.TemporaryDirectory() as temporary:
            first, second = Path(temporary) / "first", Path(temporary) / "second"
            summary = run_robust_identification(CONFIG, first)
            again = run_robust_identification(CONFIG, second)
            self.assertEqual(summary, again)
            self.assertEqual(summary["status"], "ok")
            self.assertTrue(all(summary["consistency_checks"].values()))
            self.assertEqual(summary["total_records"], len(protocol_problems()))
            self.assertEqual(json.loads((first / "summary.json").read_bytes()), summary)
            manifest = json.loads((first / "artifact-manifest.json").read_bytes())
            self.assertEqual(manifest["model"], MODEL)
            self.assertEqual(manifest["hash_algorithm"], "sha256")
            self.assertEqual(set(manifest["files"]), {"summary.json", *summary["artifacts"]})
            self.assertEqual({path.name for path in first.iterdir()},
                             {"artifact-manifest.json", *manifest["files"]})
            self.assertEqual({path.name for path in first.iterdir()},
                             {path.name for path in second.iterdir()})
            for path in first.iterdir():
                body = path.read_bytes()
                self.assertEqual(body, (second / path.name).read_bytes())
                self.assertLess(len(body), SHARD_BYTES)
                metadata = {"bytes": len(body), "sha256": hashlib.sha256(body).hexdigest()}
                if path.name != "artifact-manifest.json":
                    self.assertEqual(manifest["files"][path.name], metadata)
                if path.name in summary["artifacts"]:
                    self.assertEqual(summary["artifacts"][path.name], metadata)
            figure = ET.parse(first / "joint-cost-value.svg")
            text = " ".join(node.text or "" for node in figure.iter())
            self.assertIn("Entire bounded joint set shown", text)
            self.assertIn("[13/20,4/5]", text)
            provenance = summary["provenance"]
            self.assertEqual(provenance["model_version"], MODEL)
            self.assertEqual(provenance["config_sha256"], hashlib.sha256(CONFIG.read_bytes()).hexdigest())
            required = {"competition_purpose/robust_identification.py",
                        "competition_purpose/robust_identification_runner.py",
                        "competition_purpose/identification.py", "competition_purpose/runner.py",
                        "docs/analysis/robust-objective-identification-protocol.md",
                        "tests/robust_identification_oracle.py", "tests/test_robust_identification.py"}
            self.assertLessEqual(required, set(provenance["source_files_sha256"]))
            self.assertEqual(provenance["unavailable_source_files"], [])
            for name, digest in provenance["source_files_sha256"].items():
                self.assertEqual(digest, hashlib.sha256((ROOT / name).read_bytes()).hexdigest())
            source = b"".join(path.name.encode() + b"\0" + path.read_bytes() + b"\0"
                               for path in sorted((ROOT / "competition_purpose").glob("*.py")))
            self.assertEqual(provenance["model_source_sha256"], hashlib.sha256(source).hexdigest())
            self.assert_serialized_artifacts(first, summary)

    def test_config_matches_protocol_and_all_named_examples_use_literal_utilities(self):
        config = json.loads(CONFIG.read_bytes())
        self.assertEqual(tuple(map(F, config["grid"]["cost_lower_bounds"])), (F(1, 4), F(1, 2), F(1)))
        self.assertEqual(tuple(map(F, config["grid"]["cost_widths"])), (F(0), F(1, 4), F(3, 4), F(1)))
        self.assertEqual(tuple(map(F, config["grid"]["returns"])), tuple(map(F, (0, "1/4", "1/2", "3/4", 1, "5/4", "3/2"))))
        self.assertEqual(config["grid"]["record_lengths"], [0, 1, 2])
        self.assertEqual(F(config["grid"]["budget"]), 2)
        self.assertEqual(F(config["grid"]["purpose_value"]), F(3, 4))
        summary, records, _, _ = build(config)
        self.assertEqual(len(records), validate(config).total_records)
        examples = summary["examples"]
        for name, data in examples.items():
            if name in ("equivalent_worlds", "separation_controls"):
                continue
            prior = data["prior_cost_band"]
            low, high, budget = F(prior["lower"]), F(prior["upper"]), F(prior["budget"])
            for reading in data["cost_measurements"]:
                center, error = F(reading["reading"]), F(reading["absolute_error"])
                low, high = max(low, center - error), min(high, center + error)
            if low > high:
                self.assertIsNone(data["effective_cost_band"])
                self.assertEqual(data["contradiction"], "inconsistent_cost_measurement")
                self.assertTrue(data["empty"])
                self.assertTrue(all(data[field] is None for field in
                                    ("value_projection", "cost_projection", "threshold_projection",
                                     "varying_cost_value_projection", "witness")))
                continue
            self.assertEqual(data["effective_cost_band"],
                             {"lower": str(low), "upper": str(high), "budget": str(budget)})
            problem = LiteralProblem.exact(low, high, budget,
                                           ((row["return"], row["action"]) for row in data["observations"]))
            self.assertEqual(decoded_json_interval(data["value_projection"]), closed_encoding(projected_values(problem)), name)
            self.assertEqual(decoded_json_interval(data["cost_projection"]), closed_encoding(projected_costs(problem)), name)
            self.assertEqual(decoded_json_interval(data["threshold_projection"]), closed_encoding(projected_thresholds(problem)), name)
            self.assertEqual(decoded_json_interval(data["varying_cost_value_projection"]),
                             closed_encoding(projected_values(problem, varying=True)), name)
            self.assertEqual(data["empty"], projected_values(problem) is None)
            if data["witness"] is not None:
                witness = data["witness"]
                self.assertTrue(direct_joint_membership(problem, F(witness["value"]), F(witness["cost"])))
        expected = {"main": (F(0), F(4, 5)), "known_cost": (F(7, 10), F(4, 5)),
                    "exact_threshold": (F(0), F(3, 4)), "measurement": (F(13, 20), F(4, 5)),
                    "exact_threshold_measured": (F(7, 10), F(3, 4)),
                    "new_probe_D": (F(0), F(4, 5)), "new_probe_N": (F(0), F(3, 4)),
                    "singleton": (F(0), F(0))}
        for name, bounds in expected.items():
            self.assertEqual(decoded_json_interval(examples[name]["value_projection"])[:2], bounds)
        worlds = examples["equivalent_worlds"]
        self.assertTrue(worlds["equal_thresholds"])
        self.assertTrue(worlds["admissible_in_main_band"])
        self.assertEqual(worlds["compatible_with_main_record"], [True, True])
        self.assertEqual(worlds["new_probe_supports"], ["D|N", "D|N"])
        self.assertEqual(worlds["survive_each_possible_probe_action"], {"D": True, "N": True})

    def test_valid_changed_config_reports_its_own_counts_and_worlds(self):
        config = json.loads(CONFIG.read_bytes())
        config["grid"]["cost_lower_bounds"] = ["1/4"]
        config["grid"]["cost_widths"] = ["0"]
        config["grid"]["returns"] = ["0"]
        config["fixtures"]["equivalent_worlds"][1]["value"] = "1/2"
        summary, records, _, _ = build(config)
        self.assertEqual(len(records), 7)
        self.assertEqual(summary["total_records"], 7)
        self.assertEqual(summary["status"], "ok")
        self.assertFalse(summary["examples"]["equivalent_worlds"]["equal_thresholds"])
        self.assertEqual(summary["examples"]["equivalent_worlds"]["compatible_with_main_record"], [True, False])
        expected_problems = tuple(LiteralProblem.exact(row["cost_lower"], row["cost_upper"], row["budget"],
                                                      ((o["return"], o["action"]) for o in json.loads(row["observations_json"])))
                                  for row in records)
        self.assert_count_dictionary(summary["counts"], expected_problems)

    def test_invalid_configs_and_size_limits_fail_before_any_output_write(self):
        template = json.loads(CONFIG.read_bytes())
        cases = []

        def change(path, value):
            config = copy.deepcopy(template)
            target = config
            for key in path[:-1]:
                target = target[key]
            target[path[-1]] = value
            cases.append(config)

        change(("schema_version",), True)
        change(("model",), "unknown")
        change(("extra_field",), 1)
        change(("assumptions",), [])
        change(("grid", "cost_lower_bounds"), [0])
        change(("grid", "cost_lower_bounds"), ["1/4", "2/8"])
        change(("grid", "cost_widths"), [-1])
        change(("grid", "budget"), "1/2")
        change(("grid", "returns"), [])
        change(("grid", "returns"), [0, 0.25])
        change(("grid", "returns"), list(range(MAX_RETURN_VALUES + 1)))
        change(("grid", "record_lengths"), [MAX_RECORD_LENGTH + 1])
        change(("grid", "record_lengths"), [0, 0])
        change(("grid", "record_lengths"), [0, 1, 2, 3])
        change(("grid", "purpose_value"), 0)
        change(("fixtures", "new_return_probe"), -1)
        change(("fixtures", "cost_measurement", "absolute_error"), -1)
        change(("fixtures", "equivalent_worlds"), [{"value": "0", "cost": "1/4"}])
        change(("fixtures", "equivalent_worlds"), [{"value": "-1", "cost": "1/4"}, {"value": "3/4", "cost": "1"}])
        change(("fixtures", "cases", "main", "observations"), [{"return": 0, "action": "deliver"}])
        change(("fixtures", "cases", "main", "observations"), [{"return": 0, "action": "D"}] * (MAX_OBSERVATIONS + 1))
        change(("fixtures", "separation_bands"), [])
        change(("fixtures", "separation_bands"), [template["fixtures"]["separation_bands"][0]] * 2)
        too_many_bands = copy.deepcopy(template)
        too_many_bands["grid"].update({"cost_lower_bounds": [f"{n}/100" for n in range(1, 18)],
                                       "cost_widths": [f"{n}/100" for n in range(17)],
                                       "returns": [0], "record_lengths": [0]})
        self.assertGreater(17 * 17, MAX_BANDS)
        cases.append(too_many_bands)
        self.assertGreater(12 * sum(14 ** n for n in (0, 1, 2, 3)), MAX_CASES)
        with tempfile.TemporaryDirectory() as temporary:
            directory = Path(temporary)
            config_path, output = directory / "invalid.json", directory / "absent"
            existing = directory / "existing"
            existing.mkdir()
            sentinel = existing / "keep.txt"
            sentinel.write_bytes(b"keep existing artifact\n")
            for index, config in enumerate(cases):
                with self.subTest(case=index):
                    with self.assertRaises(ValueError):
                        validate(config)
                    config_path.write_text(json.dumps(config))
                    with self.assertRaises(ValueError):
                        run_robust_identification(config_path, output)
                    self.assertFalse(output.exists())
                    with self.assertRaises(ValueError):
                        run_robust_identification(config_path, existing)
                    self.assertEqual({p.name for p in existing.iterdir()}, {"keep.txt"})
                    self.assertEqual(sentinel.read_bytes(), b"keep existing artifact\n")
            for size in (SHARD_BYTES, MAX_CONFIG_BYTES + 1):
                oversized = copy.deepcopy(template)
                oversized["description"] = "x" * size
                config_path.write_text(json.dumps(oversized))
                with self.assertRaises(ValueError):
                    run_robust_identification(config_path, output)
                self.assertFalse(output.exists())

    def test_nonempty_output_is_preserved_and_empty_directory_is_allowed(self):
        config = json.loads(CONFIG.read_bytes())
        config["grid"].update({"cost_lower_bounds": ["1/4"], "cost_widths": [0],
                               "returns": [0], "record_lengths": [0]})
        with tempfile.TemporaryDirectory() as temporary:
            directory = Path(temporary)
            config_path = directory / "config.json"
            config_path.write_text(json.dumps(config))
            existing = directory / "existing"
            existing.mkdir()
            sentinel = existing / "keep.txt"
            sentinel.write_bytes(b"never replace this\n")
            with self.assertRaises(ValueError):
                run_robust_identification(config_path, existing)
            self.assertEqual({path.name for path in existing.iterdir()}, {"keep.txt"})
            self.assertEqual(sentinel.read_bytes(), b"never replace this\n")
            with self.assertRaises(ValueError):
                run_robust_identification(config_path, sentinel)
            empty = directory / "empty"
            empty.mkdir()
            self.assertEqual(run_robust_identification(config_path, empty)["total_records"], 1)

    def test_figures_label_empty_sets_and_unbounded_display_windows(self):
        template = json.loads(CONFIG.read_bytes())
        template["grid"].update({"cost_lower_bounds": ["1/4"], "cost_widths": [0],
                                 "returns": [0], "record_lengths": [0]})
        with tempfile.TemporaryDirectory() as temporary:
            directory = Path(temporary)
            for mode in ("empty", "unbounded"):
                config = copy.deepcopy(template)
                for case in config["fixtures"]["cases"].values():
                    r = F(case["band"]["upper"]) + 1 if mode == "empty" else F(0)
                    case["observations"] = [{"return": str(r), "action": "N" if mode == "empty" else "D"}]
                config_path = directory / f"{mode}.json"
                config_path.write_text(json.dumps(config))
                output = directory / mode
                summary = run_robust_identification(config_path, output)
                figure = ET.parse(output / "joint-cost-value.svg")
                text = " ".join(node.text or "" for node in figure.iter())
                if mode == "empty":
                    self.assertTrue(summary["examples"]["main"]["empty"])
                    self.assertIn("empty joint set", text)
                    self.assertEqual(text.count("∅ empty set"), 7)
                else:
                    self.assertIsNone(summary["examples"]["main"]["value_projection"]["upper"])
                    self.assertIn("Continues upward without bound", text)
                    self.assertIn("not an inferred upper bound", text)

    def test_cli_valid_and_invalid_configs_have_clear_status(self):
        with tempfile.TemporaryDirectory() as temporary:
            directory = Path(temporary)
            valid = subprocess.run([sys.executable, "-m", "competition_purpose.robust_identification_runner",
                                    "--config", str(CONFIG), "--output", str(directory / "valid")],
                                   cwd=ROOT, capture_output=True, text=True)
            self.assertEqual(valid.returncode, 0, valid.stderr)
            status = json.loads(valid.stdout)
            expected = independent_grid_counts()
            self.assertEqual(status["status"], "ok")
            self.assertEqual(status["total_records"], expected["cases"])
            self.assertEqual(status["shared_nonempty"], expected["shared_nonempty"])
            self.assertEqual(status["shared_empty"], expected["shared_empty"])
            invalid_path = directory / "invalid.json"
            invalid_path.write_text('{"schema_version":true}')
            invalid = subprocess.run([sys.executable, "-m", "competition_purpose.robust_identification_runner",
                                      "--config", str(invalid_path), "--output", str(directory / "invalid")],
                                     cwd=ROOT, capture_output=True, text=True)
            self.assertEqual(invalid.returncode, 2)
            self.assertIn("robust-identification:", invalid.stderr)
            self.assertNotIn("Traceback", invalid.stderr)
            self.assertFalse((directory / "invalid").exists())


if __name__ == "__main__":
    unittest.main()
