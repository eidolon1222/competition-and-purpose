"""Regression tests for the independent feasibility and source-support audit."""
import unittest
from fractions import Fraction as F
from itertools import product

from oracle_joint import coin, geometry
from oracle_rational import qualification, segments


class RationalAudit(unittest.TestCase):
    flat = (F(0),F(0),F(0))
    one = (F(1),F(0),F(0))

    def test_strict_optimum_at_crossing(self):
        x = (F(0),F(1),F(0))
        one_minus_x = (F(1),F(-1),F(0))
        value,point,violator = qualification([self.flat]*2,[x,one_minus_x])
        self.assertEqual(value,F(1,2))
        self.assertEqual(point[0],F(1,2))
        self.assertIn(violator[0],(0,1))

    def test_closed_cash_point_and_zero_paid_boundary(self):
        # x+y <= 0 singles out the origin on the unit square.
        cash = (F(0),F(-1),F(-1))
        optimum,point,bad = qualification([cash],[self.one])
        self.assertEqual((optimum,point),(1,(0,0)))
        self.assertIsNotNone(bad)
        optimum,point,bad = qualification([cash],[(F(0),F(1),F(0))])
        self.assertEqual((optimum,point),(0,(0,0)))
        self.assertIsNotNone(bad)

    def test_inconsistent_cash_halfspaces(self):
        cash = [(F(-3,4),F(1),F(0)),(F(1,4),F(-1),F(0))]
        top,point,bad = qualification(cash,[self.one]*2)
        self.assertIsNone(top)
        self.assertIsNone(point)
        self.assertIsNotNone(bad)

    def test_tied_universal_and_disconnected_union(self):
        optimum,_,bad = qualification([self.flat],[self.one])
        self.assertEqual(optimum,1)
        self.assertIsNone(bad)
        self.assertEqual(segments([(0,F(1,4)),(F(1,4),F(1,2)),(1,1)]),
                         [[0,F(1,2)],[1,1]])

    def test_complete_domain_and_two_free_tripwire(self):
        zero_gap = ((F(0),F(0)),(F(0),F(0)))
        with self.assertRaisesRegex(ValueError,"two free"):
            geometry(zero_gap,[(1,1,(0,1,0),(0,1,0))])
        # A is indifferent; B strictly prefers staying out at all A probabilities.
        gap = (zero_gap[0],(F(-1),F(-1)))
        held = [(0,0,(0,0,3),(0,0,3)),(1,0,(0,1,0),(0,0,3)),
                (2,0,(1,1,3),(0,0,3))]
        self.assertEqual(len(geometry(gap,held)),3)
        with self.assertRaisesRegex(ValueError,"differ from Nash"):
            geometry(gap,held[1:])

    def test_ticket_and_private_coin_product(self):
        for a,b in product(map(F,(0,1,"1/3")),map(F,(0,1,"4/5"))):
            neither,left,right,both = coin(a,b)
            self.assertEqual(neither+left+right+both,1)
            self.assertEqual(left+both,a)
            self.assertEqual(right+both,b)
            self.assertEqual(left+both/2+right+both/2,1-neither)


if __name__=="__main__":
    unittest.main()
