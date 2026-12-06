import math
import unittest
from fractions import Fraction as F

from competition_purpose.selection import (
    Scenario, exact_next_share, exact_share_after, log_fraction, rational, trajectory,
)


class SelectionMathematicsTests(unittest.TestCase):
    def test_closed_form_matches_independently_iterated_rational_recurrence(self):
        for p0 in (F(1, 100), F(1, 3), F(1, 2), F(99, 100)):
            for wl, wg in ((F(11, 10), F(21, 20)), (F(3, 5), F(3, 5)), (F(3, 7), F(8, 9))):
                iterative = p0
                for step in range(31):
                    with self.subTest(p0=p0, wl=wl, wg=wg, step=step):
                        self.assertEqual(iterative, exact_share_after(p0, wl, wg, step))
                        self.assertGreater(iterative, 0)
                        self.assertLess(iterative, 1)
                    iterative = exact_next_share(iterative, wl, wg)

    def test_log_odds_trajectory_matches_exact_finite_horizon_values(self):
        for wl, wg in ((F(11, 10), F(21, 20)), (F(11, 10), F(23, 20)), (F(7, 5), F(7, 5))):
            for state in trajectory(F(2, 7), wl, wg, 150):
                exact = exact_share_after(F(2, 7), wl, wg, state.step)
                self.assertAlmostEqual(state.land_share, float(exact), places=14)
                self.assertAlmostEqual(state.purpose_share, float(1 - exact), places=14)
                self.assertAlmostEqual(state.land_share + state.purpose_share, 1, places=14)

    def test_selection_directions_and_neutrality(self):
        for p in (F(1, 100000), F(1, 2), F(99999, 100000)):
            self.assertGreater(exact_next_share(p, F(11, 10), F(21, 20)), p)
            self.assertLess(exact_next_share(p, F(11, 10), F(23, 20)), p)
            self.assertEqual(exact_next_share(p, F(11, 10), F(11, 10)), p)

    def test_boundaries_are_absorbing_without_mutation_or_entry(self):
        for p in (F(0), F(1)):
            states = list(trajectory(p, F(1), F(2), 5))
            self.assertTrue(all(s.land_share == p and s.purpose_share == 1 - p for s in states))
            self.assertEqual(exact_share_after(p, F(1), F(2), 50), p)

    def test_swapping_labels_reverses_shares(self):
        forward = list(trajectory(F(2, 7), F(11, 10), F(21, 20), 30))
        reversed_labels = list(trajectory(F(5, 7), F(21, 20), F(11, 10), 30))
        for first, second in zip(forward, reversed_labels):
            self.assertAlmostEqual(first.land_share, second.purpose_share, places=14)

    def test_long_horizon_does_not_overflow_and_retains_log_odds(self):
        final = None
        for final in trajectory(F(1, 2), F(2), F(1), 10000):
            pass
        self.assertIsNotNone(final)
        self.assertEqual(final.land_share, 1.0)
        self.assertEqual(final.purpose_share, 0.0)
        self.assertTrue(math.isfinite(final.land_log_odds))
        self.assertGreater(final.land_log_odds, 6000)
        # Exact positive fitness cannot produce finite-round absorption.
        self.assertLess(exact_share_after(F(1, 2), F(2), F(1), 100), 1)

    def test_extreme_growth_ratios_and_near_equal_ratios_have_stable_logs(self):
        huge = F(10**1000)
        self.assertAlmostEqual(log_fraction(huge), 1000 * math.log(10), places=10)
        self.assertAlmostEqual(log_fraction(1 / huge), -1000 * math.log(10), places=10)
        self.assertGreater(log_fraction(1 + F(1, 10**20)), 0)

    def test_cost_benefit_boundary_is_exact(self):
        for c, b in ((F(1, 20), F(0)), (F(1, 20), F(1, 20)), (F(1, 20), F(1, 10))):
            case = Scenario("test", F(1, 10), c, b)
            self.assertEqual(case.purpose_fitness - case.land_fitness, b - c)
        self.assertEqual(Scenario("tie", "0.1", "0.05", "1/20").regime, "neutral")

    def test_invalid_fitness_shares_and_round_counts_are_rejected(self):
        for p in (-1, 2, "nan", "inf", float("nan"), True):
            with self.subTest(p=p), self.assertRaises(ValueError):
                list(trajectory(p, F(1), F(1), 5))
        for fitness in (0, -1, "nan", float("inf")):
            with self.subTest(fitness=fitness), self.assertRaises(ValueError):
                exact_next_share(F(1, 2), fitness, F(1))
        for steps in (-1, 1.5, True):
            with self.subTest(steps=steps), self.assertRaises(ValueError):
                list(trajectory(F(1, 2), F(1), F(1), steps))

    def test_invalid_costs_and_nonpositive_growth_are_rejected(self):
        for r, c, b in ((0, -1, 0), (0, 0, -1), (-1, 0, 0), (0, 1, 0), (0, 2, 0)):
            with self.subTest(r=r, c=c, b=b), self.assertRaises(ValueError):
                Scenario("bad", r, c, b)

    def test_rational_parsing_does_not_import_binary_float_error(self):
        self.assertEqual(rational(0.1), F(1, 10))
        self.assertEqual(rational("0.10"), F(1, 10))
        with self.assertRaises(ValueError):
            rational("1/0")


if __name__ == "__main__":
    unittest.main()

