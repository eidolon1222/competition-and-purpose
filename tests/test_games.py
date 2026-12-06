import unittest
from fractions import Fraction as F

from competition_purpose.games import PrisonersDilemma


class RepeatedGameTests(unittest.TestCase):
    def test_exact_default_threshold_and_boundary(self):
        game = PrisonersDilemma()
        self.assertEqual(game.grim_trigger_threshold, F(1, 2))
        self.assertFalse(game.grim_trigger_supported(F(49, 100)))
        self.assertTrue(game.grim_trigger_supported(F(1, 2)))
        self.assertTrue(game.grim_trigger_supported(F(51, 100)))
        self.assertEqual(game.cooperation_and_deviation_values(F(1, 2)), (F(6), F(6)))

    def test_incentive_values_match_threshold_for_different_games(self):
        for game in (PrisonersDilemma(), PrisonersDilemma(10, 4, 2, -3), PrisonersDilemma(7, 6, 1, 0)):
            for i in range(100):
                delta = F(i, 100)
                self.assertEqual(game.grim_trigger_supported(delta), delta >= game.grim_trigger_threshold)

    def test_positive_affine_payoff_changes_preserve_threshold(self):
        original = PrisonersDilemma()
        changed = PrisonersDilemma(22, 16, 10, 7)  # 3*u + 7
        self.assertEqual(original.grim_trigger_threshold, changed.grim_trigger_threshold)

    def test_stage_defection_dominates_and_punishment_is_credible(self):
        game = PrisonersDilemma()
        self.assertGreater(game.temptation, game.reward)
        self.assertGreater(game.punishment, game.sucker)
        self.assertEqual(game.stage_best_response("cooperate"), "defect")
        self.assertEqual(game.stage_best_response("defect"), "defect")
        with self.assertRaises(ValueError):
            game.stage_best_response("unknown")

    def test_invalid_payoffs_and_discount_factors(self):
        for payoffs in ((3, 5, 1, 0), (5, 3, 3, 0), (5, 3, 1, 1)):
            with self.subTest(payoffs=payoffs), self.assertRaises(ValueError):
                PrisonersDilemma(*payoffs)
        for delta in (-1, 1, 2, "nan", True):
            with self.subTest(delta=delta), self.assertRaises(ValueError):
                PrisonersDilemma().grim_trigger_supported(delta)


if __name__ == "__main__":
    unittest.main()

