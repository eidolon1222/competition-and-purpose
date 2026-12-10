from collections import Counter
import unittest

from studies.equipment_credit_witnesses import witnesses
from studies.funded_input_credit import Plan
from studies.pre_award_equipment import EquipmentBank, Seller, allocations, menu, settle
from studies.verify_pre_award_equipment import build, solve, verify_resolution


class EquipmentCreditTests(unittest.TestCase):
    def test_spendable_principal_and_entitlements_are_separate(self):
        firms = {"A": Seller(3), "B": Seller(3)}
        self.assertEqual(allocations(firms, ("A", "B"), EquipmentBank(1), "H"), ("A", "B"))
        p = {"A": Plan(), "B": Plan(buy=True, bid=3)}
        out = settle(firms, EquipmentBank(1), p, demand="H", cap=4, cost=1, enabled=True,
                     applicants=("A", "B"), grant="A", selected="B")
        self.assertEqual(out.bank, EquipmentBank(0, "A"))
        self.assertEqual(out.firms["A"], Seller(2, 1, True))
        self.assertEqual(allocations(dict(out.firms, C=Seller(3)), ("C",), out.bank, "H"), (None,))
        with self.assertRaises(ValueError):
            allocations(out.firms, ("A",), out.bank, "H")
        with self.assertRaises(ValueError):
            EquipmentBank(1, "A").check(True)

    def test_failed_award_refunds_escrow_and_does_not_refund_the_kit(self):
        res = settle({"T": Seller(1)}, EquipmentBank(1), {"T": Plan(bid=4)},
                     demand="H", cap=4, cost=1, enabled=True, applicants=("T",), grant="T",
                     selected="T", complete=False)
        self.assertIsNone(res.sold)
        self.assertEqual((res.balances["buyer"], res.balances["kit vendor"]), (4, 1))
        self.assertEqual(res.firms["T"], Seller(0, 1, True))
        self.assertEqual(res.bank, EquipmentBank(0, "T"))
        due = settle(res.firms, res.bank, {"T": Plan()}, demand="L", cap=4, cost=1, enabled=True)
        self.assertEqual(due.bank, EquipmentBank(0, loss_to="T"))
        self.assertEqual(due.exits["T"], "equipment default")

    def test_worked_histories_start_at_a_common_seed(self):
        rows = witnesses(Counter(), verify_resolution)
        self.assertEqual(rows["no_early"]["H3"]["first_capacities"], [2, 1])
        self.assertEqual(rows["named_debtor"]["T"]["tag_capacity"], 0)
        self.assertEqual(rows["named_debtor"]["R0"]["tag_capacity"], 1)
        self.assertEqual(rows["input_only_late"]["cash"], 0)
        self.assertEqual(rows["late"]["H1"]["win"]["third_cash"], 3)

    def test_free_and_costly_service_retain_the_common_action_menu(self):
        firm = Seller(1)
        self.assertIn(Plan(bid=3, addon=True), menu(firm, True, "H", 0))
        self.assertNotIn(Plan(bid=3, addon=True), menu(firm, True, "H", 1))
        self.assertIn(Plan(reserve=True, bid=3, addon=True), menu(firm, True, "H", 1))
        self.assertNotIn(Plan(buy=True), menu(firm, True, "H", 1))

    def test_longest_dry_window_contains_at_most_four_or_seven_tenders(self):
        for cap, maximum in [(4, 4), (8, 7)]:
            counts = [sum("HHHL"[(start + i) % 4] == "H" for i in range(cap + 1))
                      for start in range(4)]
            self.assertEqual(max(counts), maximum)

    def test_both_objectives_match_the_separate_scaled_integer_solution(self):
        counts = Counter()
        graph, root = build(3, 4, 1, True, counts)
        for weight in (0, 3):
            result = solve(graph, root, weight)
            self.assertEqual(len(result["live"]), 2)
        self.assertEqual(counts["ledger"], counts["formula"])
