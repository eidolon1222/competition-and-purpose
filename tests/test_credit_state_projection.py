"""Check when a physical credit bound can be reused for a seller's deviation."""
from fractions import Fraction
import unittest

from studies.funded_input_credit import Firm, Ledger, Plan, clear_tender, financed_capacity, legal_plans
from studies.verify_funded_input_credit import from_ledger, steps


class CreditStateProjectionTests(unittest.TestCase):
    def test_same_tag_state_and_settled_bank_give_different_deviation_values(self):
        for cap in (4, 8):
            market = dict(demand="H", credit=True, cap=cap, extra_cost=1)
            values = {}
            win_rates = {}
            for delivered in (False, True):
                with self.subTest(cap=cap, first_delivery=delivered):
                    first = clear_tender(
                        {"actor": Firm(3)},
                        {"actor": Plan(), "rival": Plan(buy=True, reserve=True, bid=3, addon=True)},
                        founders={"rival": True}, complete=delivered, **market,
                    )
                    self.assertEqual(first.firms["actor"], Firm(2))
                    self.assertEqual(first.firms["rival"], Firm(int(delivered), 1))
                    self.assertEqual(first.draw, int(delivered))
                    self.assertEqual((first.balances["bank"], first.paid_fees), (3, 1))
                    self.assertEqual(set(first.unpaid_upkeep.values()), {0})

                    # Use the same rule for the rival at both H2 histories.
                    floor = Plan(bid=3)
                    tag_bid = Plan(buy=True, bid=3)
                    rival_menu = set(legal_plans(first.firms["rival"], "H", True, 1))
                    self.assertEqual(any(p.bid is not None for p in rival_menu), delivered)
                    rival_plan = floor if floor in rival_menu else Plan()
                    bids = {"actor": tag_bid, "rival": rival_plan}
                    tickets = 1 + int(rival_plan == floor)
                    rewards = []
                    winners = []
                    for ticket in range(tickets):
                        second = clear_tender(
                            first.firms, bids, founders={"next": False}, ticket=ticket, **market,
                        )
                        tag = second.firms["actor"]
                        won = second.sale and second.selected == "actor"
                        self.assertEqual(tag, Firm(2 if won else 0, 1))
                        self.assertIn(from_ledger(second, tag_bid), steps((2, 0), "H", cap, 1, True))
                        rewards.append(financed_capacity(tag))
                        winners.append(won)

                        # Finish the unilateral policy: leave on H3 after either ticket.
                        live = {name: firm for name, firm in second.firms.items() if firm is not None}
                        last = clear_tender(
                            live, {name: Plan(withdraw=(name == "actor")) for name in live},
                            founders={"later": False}, **market,
                        )
                        self.assertIsNone(last.firms["actor"])
                    values[delivered] = Fraction(sum(rewards), tickets)
                    win_rates[delivered] = Fraction(sum(winners), tickets)
            self.assertEqual(win_rates, {False: 1, True: Fraction(1, 2)})
            self.assertEqual(values, {False: 2, True: 1})

    def test_equal_aggregate_claims_can_change_the_next_ordinary_bid(self):
        # A maturity fixture only. Start with one previously funded, collectible unit.
        # Both sellers hold a kit on its last date. No credit decision is taken.
        for winner in ("A", "B"):
            for borrower in ("A", "B"):
                with self.subTest(winner=winner, borrower=borrower):
                    cash = Ledger({"bank": 0, "escrow": 4, "A": 1, "B": 1})
                    due = {name: int(name == borrower) for name in ("A", "B")}
                    self.assertEqual(cash.accounts["bank"] + sum(due.values()), 1)
                    cash.pay("equipped input", winner, "input provider", 1)
                    cash.pay("verified sale", "escrow", winner, 4)
                    for name, amount in due.items():
                        cash.pay("mature principal", name, "bank", amount)
                        due[name] -= amount

                    firms = {}
                    for name in ("A", "B"):
                        charge = min(cash.accounts[name], 1)
                        cash.pay("upkeep", name, "upkeep provider", charge)
                        firms[name] = Firm(cash.accounts[name]) if charge else None
                    loser = "B" if winner == "A" else "A"
                    winner_owes = winner == borrower
                    self.assertEqual(firms[winner], Firm(2 if winner_owes else 3))
                    self.assertEqual(firms[loser], Firm(0) if winner_owes else None)
                    self.assertEqual(financed_capacity(firms[winner]), int(not winner_owes))
                    menu = set(legal_plans(firms[winner], "H", True, 1))
                    self.assertEqual(Plan(bid=3) in menu, not winner_owes)
                    self.assertEqual((cash.accounts["bank"], sum(due.values())), (1, 0))
                    self.assertEqual(sum(cash.accounts.values()), cash.initial_total)
                    self.assertTrue(all(amount >= 0 for amount in cash.accounts.values()))
