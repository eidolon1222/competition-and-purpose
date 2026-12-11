"""Regression tests for the owner, lender and dated first-receipt comparison."""
from fractions import Fraction
import json
from pathlib import Path
import unittest

from studies.funded_input_credit import Firm, Plan, clear_tender, legal_plans
from studies.verify_funded_input_credit import founder_envelope, verify


class FundedInputCreditTests(unittest.TestCase):
    def setUp(self):
        self.options = dict(demand="H", credit=True, cap=4, extra_cost=1)

    def test_fee_uses_existing_cash_and_draw_cannot_fund_a_kit(self):
        financed = Plan(reserve=True, bid=4)
        self.assertIn(financed, set(legal_plans(Firm(1), "H", True, 1)))
        for firm, plan in [
            (Firm(0), financed),
            (Firm(1), Plan(buy=True, reserve=True, bid=4)),
            (Firm(1), Plan(reserve=True, bid=4, addon=True)),
        ]:
            with self.subTest(firm=firm, plan=plan), self.assertRaises(ValueError):
                clear_tender({"seller": firm}, {"seller": plan}, **self.options)
        self.assertNotIn(financed, set(legal_plans(Firm(1), "H", False, 1)))
        self.assertNotIn(financed, set(legal_plans(Firm(1), "L", True, 1)))

    def test_outside_founder_keeps_the_seed_and_incumbents_face_the_same_terms(self):
        outside = clear_tender({}, {}, founders={"new": False}, **self.options)
        self.assertEqual(outside.balances["owner/new"], 3)
        self.assertNotIn("new", outside.firms)
        self.assertEqual((outside.draw, outside.paid_fees), (0, 0))
        plan = Plan(reserve=True, bid=3)
        entry = clear_tender({}, {"new": plan}, founders={"new": True}, **self.options)
        incumbent = clear_tender({"old": Firm(3)}, {"old": plan}, **self.options)
        self.assertEqual(entry.firms["new"], incumbent.firms["old"])
        self.assertEqual((entry.paid_fees, entry.draw), (incumbent.paid_fees, incumbent.draw))
        self.assertEqual(sum(p.amount for p in entry.postings if p.event == "founder capital"), 3)
        self.assertEqual(entry.balances["owner/new"], 0)

    def test_actual_late_premium_reconciles_accounts_in_event_order(self):
        result = clear_tender({"seller": Firm(1)}, {"seller": Plan(reserve=True, bid=4)},
                              **self.options)
        transfers = [(p.event, p.payer, p.payee, p.amount) for p in result.postings]
        drawn = ("input draw", "bank", "input provider", 3)
        receipt = ("seller receipt", "escrow", "firm/seller", 4)
        repayment = ("principal repayment", "firm/seller", "bank", 3)
        upkeep = ("upkeep", "firm/seller", "upkeep provider", 1)
        self.assertLess(transfers.index(drawn), transfers.index(receipt))
        self.assertLess(transfers.index(receipt), transfers.index(repayment))
        self.assertLess(transfers.index(repayment), transfers.index(upkeep))
        self.assertEqual((result.draw, result.balances["bank"], result.balances["capital owner"]),
                         (3, 3, 1))
        self.assertEqual(result.firms["seller"], Firm(0))
        self.assertEqual(result.unpaid_upkeep["seller"], 0)

    def test_withdrawal_and_failure_return_only_available_money(self):
        withdraw = clear_tender({"s": Firm(3)}, {"s": Plan(reserve=True, withdraw=True)},
                                **self.options)
        self.assertEqual((withdraw.selected, withdraw.draw, withdraw.balances["owner/s"]),
                         (None, 0, 1))
        r = clear_tender({"s": Firm(1)}, {"s": Plan(reserve=True, bid=3)},
                         complete=False, **self.options)
        self.assertEqual((r.sale, r.draw, r.paid_fees, r.balances["buyer"]), (False, 0, 1, 4))
        self.assertEqual(r.firms["s"], None)
        self.assertEqual(r.unpaid_upkeep["s"], 1)
        self.assertFalse(any(p.event == "seller receipt" for p in r.postings))

    def test_material_receipt_and_positive_free_purpose_are_separate(self):
        for cap in (4, 8):
            for phase in (0, 2):
                with self.subTest(cap=cap, phase=phase):
                    old, _, _ = founder_envelope(phase, cap, 1, False, 0)
                    new, material, _ = founder_envelope(phase, cap, 1, True, 0)
                    _, costly, _ = founder_envelope(phase, cap, 1, True, 3)
                    _, free, _ = founder_envelope(phase, cap, 0, True, 3)
                    self.assertNotIn(3, old)
                    self.assertIn(3, new)
                    self.assertEqual((material, costly, free), (1, 1, Fraction(27, 16)))

    def test_exact_replay_matches_the_hosted_frozen_result(self):
        path = Path(__file__).resolve().parents[1] / "studies" / "funded-input-credit-results.json"
        expected = json.loads(path.read_text(encoding="utf-8"))
        self.assertEqual(verify(), expected)
