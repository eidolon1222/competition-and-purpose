"""Static CP137 lock checks. Never enumerate or score a new strategy."""
from collections import Counter
from fractions import Fraction
from hashlib import sha256
import json
from pathlib import Path
import unittest
from zipfile import ZipFile

ROOT = Path(__file__).resolve().parents[1]
ARCHIVES = ROOT / "studies/archives"
CONFIG = ROOT / "configs/continuing-tender-late-response.json"
PIN = "14f0c8f05c85392442104e43020ad80f1743855603e381394c21c125c030c90d"


def archive(run):
    result, = ARCHIVES.glob(f"competition-purpose-cp{run}-*.zip")
    return result


def member(run, name):
    with ZipFile(archive(run)) as book:
        return book.read(name)


class LateResponseRegistration(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.lock = json.loads(CONFIG.read_bytes())
        cls.h3 = json.loads(member(134, "REPORT.json"))
        cls.old = json.loads(member(134, "CP133-LOCK.json"))
        cls.held = json.loads(member(136, "CP135-LOCK.json"))
        cls.c = cls.lock["coverage"]
        cls.limit = cls.lock["limits"]

    def test_exact_source_pins(self):
        self.assertEqual(sha256(CONFIG.read_bytes()).hexdigest(), PIN)
        self.assertEqual(set(self.lock["archives"]),
                         {archive(n).name for n in (127, 130, 131, 132, 134, 136)})
        self.assertEqual(sum(len(x["members"]) for x in self.lock["archives"].values()), 16)
        for name, spec in self.lock["archives"].items():
            self.assertEqual(sha256((ARCHIVES / name).read_bytes()).hexdigest(), spec["sha256"])
            with ZipFile(ARCHIVES / name) as book:
                for m, pin in spec["members"].items():
                    self.assertEqual(sha256(book.read(m)).hexdigest(), pin, (name, m))
        actual = (ROOT / "configs/continuing-tender-post-charge.json").read_bytes()
        self.assertEqual(actual, member(136, "CP135-LOCK.json"))
        self.assertEqual(sha256(actual).hexdigest(), self.lock["cp135_root_config_sha256"])

    def test_action_information_and_score_continuity(self):
        axes, o = self.lock["axes"], self.lock["objectives"]
        for new, old in (("costs", "add_on_costs"), ("caps", "seller_caps"), ("origins", "origins"),
                         ("operating_menu", "operating_menu"), ("entrant_extra", "entrant_extra_action"),
                         ("absent_B_actions", "absent_incumbent_actions"), ("prices", "prices")):
            self.assertEqual(axes[new], self.old[old])
        self.assertEqual(axes["weights"], list(map(int, self.old["scoring"]["B_input_weights"])))
        self.assertEqual(self.lock["calendar"], self.held["calendar"])
        self.assertEqual(self.lock["held_l"], self.held["held_l"])
        self.assertEqual(o["reference"], {"B": "K3+(9/16)*w*newly_paid_B_H3_addon", "D": "K3"})
        self.assertEqual(o["late"], {p: s.replace("K3", "K4") for p, s in o["reference"].items()})
        self.assertEqual(o["held_D"], {"action": "kit_p3_base", "work": "execute"})
        self.assertFalse(o["owner_payout_tiebreak"])
        self.assertFalse(o["probability_over_support"])
        self.assertEqual(o["paid_L_points"], 0)

    def test_prior_literal_and_canonical_coverage(self):
        c, prior = self.c, self.h3["coverage"]
        for current, old in (("h2_roots", "h2_roots"), ("h3_histories", "h3_histories"),
                             ("repeat_histories", "literal_repeated"), ("canonical_keys", "canonical_games")):
            self.assertEqual(c[current], prior[old])
        hist = self.h3["histories"]
        keys = [tuple(x["key"]) for x in self.h3["games"]]
        self.assertEqual(len(hist), len({tuple(h["id"]) for h in hist}))
        self.assertEqual(set(keys), {tuple(h["key"]) for h in hist})
        count = Counter()
        for g in self.h3["games"]:
            count.update(g["counts"])
        self.assertEqual(c["canonical_attempts"], count["attempted"])
        for new, year in (("attempts", "attempted"), ("legal", "legal"), ("rejected", "invalid"),
                          ("tickets", "tickets"), ("no_awards", "no_award"),
                          ("dispositions", "dispositions")):
            self.assertEqual(c["literal_" + new], prior["literal_matrix_scan"][year])
        self.assertEqual(c["literal_attempts"], c["literal_legal"] + c["literal_rejected"])
        self.assertEqual(c["literal_dispositions"], 2*c["literal_tickets"] - c["literal_no_awards"])
        self.assertEqual(c["legacy_cp130_controls"], self.h3["overlap_cp130"]["arms"])
        self.assertEqual(c["legacy_cp136_controls"], len(self.held["controls"]["isolated_boundary_cases"]))

    def test_budget_and_score_scale(self):
        c, d = self.c, self.limit
        self.assertEqual(d["max_paired_calls"], 2*c["literal_dispositions"] + c["literal_attempts"])
        self.assertEqual(d["max_paired_rows"], (d["short_dates"]+d["long_dates"])*c["literal_dispositions"]
                         + d["short_dates"]*c["literal_attempts"])
        planned = (d["bytes_per_canonical_attempt"]*c["canonical_attempts"]
                   + d["bytes_per_literal_ticket"]*c["literal_tickets"]
                   + d["bytes_per_history"]*c["h3_histories"]
                   + d["bytes_per_key"]*c["canonical_keys"] + d["max_other_archive_bytes"])
        self.assertEqual(d["max_planned_archive_bytes"], planned)
        self.assertLess(planned, d["max_uncompressed_archive_bytes"])
        self.assertEqual((d["max_workers"], d["max_seconds_per_cold_lane"],
                          d["max_uncompressed_archive_bytes"]), (4, 810, 1600000))
        cap, discount = self.held["held_l"]["ordinary_capacity_cap"], Fraction(9, 16)
        max_high = 2 + discount*max(self.lock["axes"]["weights"])
        self.assertLess(cap, 2)
        self.assertEqual(d["expected_score_scale"], discount.denominator*d["tickets_per_pair"])
        self.assertEqual(d["scaled_score_max"], max_high*d["expected_score_scale"])
        self.assertLess(d["scaled_score_max"], 256)

    def test_hand_controls_and_registered_stops(self):
        paths = self.lock["controls"]
        self.assertEqual(paths["worked"], self.held["worked"])
        self.assertEqual(paths["worked"]["h3_own_capacity"], [2, 2])
        self.assertEqual(paths["worked"]["post_l_hand_capacity"], [1, 0])
        n = paths["no_award"]
        fee = self.lock["held_l"]["seller_charge"]
        self.assertEqual(n["actions"], ["wait", "wait"])
        self.assertEqual(n["H3_cash"], [n["B_H3_start"][0]-fee, n["D_seed"]-fee])
        self.assertEqual(n["H4_cash"], [x-fee for x in n["H3_cash"]])
        self.assertTrue(all(0 <= x < self.lock["held_l"]["ordinary_base_input"] for x in n["H4_cash"]))
        self.assertEqual(n["H4_capacity"], [0, 0])
        self.assertEqual(n["H4_status"], ["active", "active"])
        self.assertIn("selected-work toggle changes losing firm state or score", self.lock["stop"])
        self.assertIn("all_off_old_support_deviations", paths["stable_retention"])
        self.assertIn("empty_support", paths["stable_retention"])
        self.assertEqual(self.lock["status"], "registered_design_only_no_new_response_solve")


if __name__ == "__main__":
    unittest.main()
