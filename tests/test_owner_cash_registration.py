"""Only static CP139 source, accounting and budget checks; no response search."""
from fractions import Fraction
from hashlib import sha256
import json
from pathlib import Path
import unittest
from zipfile import ZipFile

ROOT = Path(__file__).resolve().parents[1]
ARCHIVES = ROOT / "studies/archives"
CONFIG = ROOT / "configs/continuing-tender-owner-cash.json"
PIN = "8af580c9a05dcf32fbbf1986bd1aae155aa35e903293162f91ede77bf5e78445"


def archive(run):
    result, = ARCHIVES.glob(f"competition-purpose-cp{run}-*.zip")
    return result


def member(run, name):
    with ZipFile(archive(run)) as book:
        return book.read(name)


def hand_net(row):
    return row["Y"] + row["P"] - row["X"] - row["S"]


class OwnerCashRegistration(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.lock = json.loads(CONFIG.read_bytes())
        cls.prev = json.loads(member(138, "CP137-LOCK.json"))
        cls.report = json.loads(member(138, "REPORT.json"))
        cls.table = member(138, "CELLS.bin")
        cls.ranks = member(138, "RAW-RANKS.bin")

    def cell(self, a, d):
        g, = (g for g in self.report["games"] if g["key"] == self.lock["hand"]["key"])
        rows, columns = g["actions"]
        k = g["cell_start"]+rows.index(a)*len(columns)+columns.index(d)
        return self.table[32*k:32*(k+1)]

    def test_exact_pins(self):
        self.assertEqual(sha256(CONFIG.read_bytes()).hexdigest(), PIN)
        self.assertEqual(set(self.lock["archives"]),
                         {archive(n).name for n in (127,134,136,138)})
        self.assertEqual(sum(len(x["members"]) for x in self.lock["archives"].values()),19)
        for name, spec in self.lock["archives"].items():
            self.assertEqual(sha256((ARCHIVES/name).read_bytes()).hexdigest(),spec["sha256"])
            with ZipFile(ARCHIVES/name) as book:
                for m, pin in spec["members"].items():
                    self.assertEqual(sha256(book.read(m)).hexdigest(),pin,(name,m))
        old = (ROOT/"configs/continuing-tender-late-response.json").read_bytes()
        self.assertEqual(old, member(138,"CP137-LOCK.json"))
        self.assertEqual(sha256(old).hexdigest(),self.lock["cp137_root_config_sha256"])

    def test_unchanged_placebos_and_menus(self):
        for k in ("calendar","held_l","axes","coverage"):
            self.assertEqual(self.lock[k],self.prev[k])
        s = self.lock["scores"]
        self.assertEqual(s["placebos"],self.prev["objectives"])
        self.assertEqual(s["new_endpoints"],["H4"])
        self.assertEqual(s["held_D"],self.prev["objectives"]["held_D"])
        self.assertFalse(s["placebos"]["owner_payout_tiebreak"])
        self.assertFalse(s["placebos"]["probability_over_support"])
        self.assertIn("new cash tiebreak support search",self.lock["no_run"])

    def test_inherited_geometry_and_size(self):
        c, l, r = (self.lock[k] for k in ("coverage","limits","receipt"))
        counts = self.report["counts"]
        for k in ("attempted","legal","tickets","dispositions"):
            self.assertEqual(c["literal_"+("attempts" if k=="attempted" else k)],counts[k])
        self.assertEqual(c["literal_no_awards"],counts["no_award"])
        self.assertEqual(len(self.ranks),c["literal_tickets"])
        self.assertEqual(self.ranks.count(255),c["literal_no_awards"])
        self.assertEqual(len(self.table),32*c["canonical_attempts"])
        self.assertEqual(len(self.report["histories"]),c["h3_histories"])
        self.assertEqual(len(self.report["games"]),c["canonical_keys"])
        self.assertEqual(l["legacy_actual_calls"],counts["calls"])
        self.assertEqual(l["legacy_actual_rows"],counts["dated_rows"])
        self.assertLessEqual(counts["calls"],l["max_paired_calls"])
        self.assertLessEqual(counts["dated_rows"],l["max_paired_rows"])
        self.assertEqual(r["total_bytes_per_canonical_attempt"],
                         32+r["new_secondary_signed_bytes"]+r["new_lex_mask_bytes"])
        size = (r["total_bytes_per_canonical_attempt"]*c["canonical_attempts"]
                +l["bytes_per_literal_ticket"]*c["literal_tickets"]
                +l["bytes_per_history"]*c["h3_histories"]
                +l["bytes_per_key"]*c["canonical_keys"]+l["max_other_archive_bytes"])
        self.assertEqual(size,l["max_planned_archive_bytes"])
        self.assertLess(size,l["max_uncompressed_archive_bytes"])

    def test_seed_exit_and_wait_hand_comparison(self):
        h = self.lock["hand"]
        codes = {"active":0,"defaulted":1,"withdrew":2,"declined":3}
        for move, sample in h["D_comparison"].items():
            cell = self.cell(h["B_opening"],move)
            self.assertEqual(cell[2:6],bytes((1,0,1,2)))
            self.assertEqual(cell[9],sample["Y"]+(codes[sample["status"]]<<5))
            self.assertEqual(hand_net(sample),sample["net"])
            self.assertEqual(sample["S"],3)
            self.assertEqual(sample["primary"],"0")
            self.assertTrue(cell[29]&1)  # capacity-only H4 support, not a new solve
        groups = h["D_comparison"]
        self.assertEqual([hand_net(groups[a]) for a in ("outside","withdraw","wait")],[0,-1,-2])
        self.assertEqual(groups["withdraw"]["P"],3-1)

    def test_adverse_primary_over_cash(self):
        a = self.lock["hand"]["adverse_B"]
        base, add = a["kit_p3_base"], a["kit_p3_add"]
        for move, sample, paid in (("kit_p3_base",base,False),("kit_p3_add",add,True)):
            cell = self.cell(move,a["D_opening"])
            self.assertEqual(cell[8],sample["Y"])
            self.assertEqual(bool(cell[10]),paid)
            self.assertEqual(Fraction(sample["primary"]),
                             int(sample["Y"]>=3)+Fraction(9,16)*a["weight"]*paid)
            self.assertEqual(hand_net(sample),sample["net"])
        self.assertLess(hand_net(add),hand_net(base))
        self.assertGreater(Fraction(add["primary"]),Fraction(base["primary"]))

    def test_cash_score_range_and_stop_rules(self):
        c, s, l = (self.lock[k] for k in ("cash","scores","limits"))
        reg = json.loads(member(127,"registration.json"))
        self.assertEqual(l["max_workers"],4)
        self.assertEqual(l["max_seconds_per_cold_lane"],810)
        self.assertEqual(c["floor"],-max(reg["seller_cash_cap_sensitivity"],
                                        c["founder_seed"]["D"]))
        self.assertEqual(c["ceiling"],max(reg["admissible_bids"]))
        self.assertEqual(c["expected_scaled_floor"],s["cash_expectation_scale"]*c["floor"])
        self.assertEqual(c["expected_scaled_ceiling"],s["cash_expectation_scale"]*c["ceiling"])
        self.assertEqual(s["primary_scale"],32)
        self.assertIn("recorded unpaid shortfall",c["exclude"])
        self.assertIn("work toggle changes any losing score coordinate",self.lock["hard_stops"])
        self.assertIn("normalized full receipt differs across repeated keys",self.lock["hard_stops"])


if __name__ == "__main__":
    unittest.main()
