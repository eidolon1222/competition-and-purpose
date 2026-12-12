"""Small independent controls for the CP180 review."""

from fractions import Fraction as Q
import unittest

from studies import verify_early_choice as review


class EarlyChoiceReview(unittest.TestCase):
    def test_equal_rosters_and_charge_only_on_delivery(self):
        rows, tickets = [], []
        for bid, recipient in review.HISTORIES:
            paid = recipient == "f2"
            extra = paid and bid == "BA"
            states = [
                ["active", 2 if recipient == "f1" else 0, 1, 2 if recipient == "f1" else 0, 0, 0],
                ["active", 3 if extra else 4 if paid else 2, 0, int(paid), 0, 0],
                ["active", 3 if recipient == "f3" else 1, 1, 2 if recipient == "f3" else 1, 0, 0],
            ]
            rows.append([bid, recipient, states, extra])
            tickets.append(dict(profile=bid, recipient=recipient, states=states[:2],
                                f2_inputs=[int(paid), int(extra)], h3_extra=[0, int(extra)],
                                roster=list(review.SELLERS), weight="1/3"))
        review.check_early(tickets, rows)
        tickets[-1]["weight"] = "1/2"
        with self.assertRaisesRegex(ValueError, "unfair"):
            review.check_early(tickets, rows)
        tickets[-1].update(weight="1/3", f2_inputs=[0, 1])
        with self.assertRaisesRegex(ValueError, "delivery cost"):
            review.check_early(tickets, rows)

    def test_default_and_zero_exit_are_distinct(self):
        state = ["active", 0, 1, 0, 0, 0]
        self.assertEqual(review.low_wallet(state, "retire", 1), ["defaulted", 0, 0, 0, 0, 1])
        self.assertEqual(review.low_wallet(state, "retire", 0), ["withdrew", 0, 0, 0, 0, 0])
        self.assertEqual(review.dry(None, Q(1, 4)), {"inactive": 0})

    def test_affordability_refund_and_losing_bid(self):
        self.assertNotIn("kit-3-add-deliver", review.menu(2))
        with self.assertRaisesRegex(ValueError, "affordable"):
            review.return_on_move(2, "kit-3-add-deliver", 3, 5, 3)
        for action in ("kit-3-add-fail", "kit-4-add-deliver"):
            self.assertEqual(review.return_on_move(3, action, 3, 3, 1), Q(5, 4))

    def test_actual_sweep_only_above_cash_cap(self):
        # 4 opening -1 kit -1 input +4 sale -1 charge = 5, with 1 swept.
        self.assertEqual(review.return_on_move(4, "kit-4-deliver", 0, 5, 3), 2 + 1 + Q(4, 5))
        self.assertEqual(review.return_on_move(3, "kit-4-deliver", 0, 5, 3), 3)

    def test_fee_after_service_and_boundary_ties(self):
        self.assertEqual(review.dry(1, Q(1, 4))["retire"], 0)
        for cash, fee in [(2, Q(11, 16)), (4, Q(13, 16))]:
            self.assertEqual(len(set(review.dry(cash, fee).values())), 1)
        for x, margin in [(0, Q(1, 40)), (Q(1, 6), 0), (Q(1, 4), -Q(1, 80))]:
            funded = review.return_on_move(3, "kit-3-deliver", 0, 3, 1)
            wait = 1 + Q(3, 4) * (Q(1, 4) * max(review.dry(3, x).values()) + Q(3, 4) * funded)
            self.assertEqual(wait - Q(12, 5), margin)
        self.assertEqual(1 + Q(3, 4) * (Q(3, 4) * Q(4, 5) * (2 - Q(85, 288))
                                         + Q(1, 4) * Q(27, 8)), Q(12, 5))

    def test_named_purpose_case_from_two_dated_flows(self):
        # Before the fee, dry liquidation can distribute 3 under BB and 2 under BA.
        base = 1 + Q(3, 4) * (Q(1, 4) * Q(4, 5) * (3 - Q(1, 6)) + Q(3, 4) * Q(33, 8))
        extra = 1 + Q(3, 4) * (Q(1, 4) * Q(4, 5) * (2 - Q(1, 6)) + Q(3, 4) * Q(27, 8))
        self.assertEqual((base, extra), (Q(2397, 640), Q(2031, 640)))
        self.assertEqual((3 + Q(3, 4) * (extra - base)) / 3, Q(1097, 1280))

    def test_unweighted_selectors_preserve_each_sign_and_tie(self):
        zero = {0: Q(0)}
        two = {1: Q(1), 3: Q(2)}
        with self.assertRaisesRegex(ValueError, "incomplete"):
            review.compare([zero, two, {}, zero, two, zero], 17)
        result = review.compare([zero, two, zero, zero, two, zero], 17)
        self.assertEqual([(g, n) for g, n, _ in result], [("-1/3", 17), ("0", 34), ("1/3", 17)])
        self.assertEqual(result[0][2], [0, 3, 0, 0, 1, 0])

    def test_use_exact_boundary_instead_of_adjacent_mask(self):
        law = {"cuts": ["0", "1/6", "1"], "slices": [
            {"x": x, "assignments": 256, "points": [["3/4", [[mask, 256]]]]}
            for x, mask in (("1/12", 68), ("1/6", 204), ("7/12", 136))]}
        for x, mask in ((Q(1, 10), 68), (Q(1, 6), 204), (Q(1, 4), 136)):
            self.assertEqual(review.held(law, "3/4", x), (mask, 256))
