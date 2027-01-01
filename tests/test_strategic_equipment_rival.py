from collections import Counter
from fractions import Fraction as F
import json
from pathlib import Path
import unittest

from studies.pre_award_equipment import EquipmentBank, Seller
from studies.strategic_equipment_rival import CheckedResolver, TwoStageSubgame
from studies.verify_strategic_equipment_rival import calculate, worked_strategic_witnesses

FROZEN = Path(__file__).resolve().parents[1] / "studies/strategic-equipment-rival-results.json"


class StrategicEquipmentRivalTests(unittest.TestCase):
    def test_witnesses_separate_myopic_tie_and_maturity_break(self):
        counts = Counter()
        resolver = CheckedResolver(counts)
        w = worked_strategic_witnesses(resolver)
        self.assertEqual(w["date1_grant_tie"]["abstain"], {"cash": 2, "capacity": 2, "owner": 0})
        self.assertEqual(w["date1_grant_tie"]["win_floor"], {"cash": 4, "capacity": 2, "owner": 0})
        self.assertEqual(w["dry_maturity"]["from_cash_2"], {"cash": 0, "capacity": 0})
        self.assertEqual(w["dry_maturity"]["from_cash_4"], {"cash": 2, "capacity": 0})
        self.assertEqual(w["contested_h_maturity"]["from_cash_2_win_floor"]["capacity"], 0)
        self.assertEqual(w["contested_h_maturity"]["from_cash_4_win_floor"]["capacity"], 1)
        self.assertEqual(w["uncontested_monopoly_control"]["from_cash_2_win_premium"]["capacity"], 1)
        self.assertEqual((w["named_debtor"]["T"]["tag_cash"], w["named_debtor"]["P"]["tag_cash"]), (2, 3))
        self.assertEqual(counts["ledger"], counts["formula"])

    def test_myopic_and_uncontested_controls_expose_exact_obstructions(self):
        resolver = CheckedResolver(Counter())
        myopic = TwoStageSubgame(resolver, cap=4, cost=1, weight_r=0, horizon=1,
                                 compulsory_withdraw=False, r2_present=False).summarize_all_openings()
        self.assertEqual(myopic["min_interruption"], "0")
        self.assertGreater(myopic["zero_interruption_pairs"], 0)

        uncontested = TwoStageSubgame(resolver, cap=4, cost=1, weight_r=0, horizon=2,
                                      compulsory_withdraw=False, r2_present=False).summarize_all_openings()
        self.assertEqual(uncontested["by_phase"]["H1"]["min_interruption"], "0")
        self.assertEqual(uncontested["by_phase"]["H2"]["min_interruption"], "0")
        self.assertEqual(uncontested["by_phase"]["H3"]["min_interruption"], "1/2")

    def test_material_and_purpose_entrants_restore_half_interruption_bound(self):
        resolver = CheckedResolver(Counter())
        for weight_r, cost in ((0, 1), (3, 1), (3, 0)):
            summary = TwoStageSubgame(
                resolver, cap=4, cost=cost, weight_r=weight_r,
                horizon=2, compulsory_withdraw=False, r2_present=True,
            ).summarize_all_openings()
            self.assertEqual(F(summary["min_interruption"]), F(1, 2))
            self.assertEqual(summary["zero_interruption_pairs"], 0)

    def test_matches_frozen_results_when_present(self):
        result = calculate()
        self.assertLessEqual(result["total"], 500_000)
        self.assertEqual(len(result["arms"]), 10)
        if FROZEN.is_file():
            self.assertEqual(result, json.loads(FROZEN.read_text(encoding="utf-8")))


if __name__ == "__main__":
    unittest.main()
