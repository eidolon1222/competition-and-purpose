"""Static CP135 pin/coverage and single hand-fixture checks, not an H4 scan."""
from collections import Counter
from fractions import Fraction
from hashlib import sha256
import json
from pathlib import Path
from unittest import TestCase
from zipfile import ZipFile

ROOT = Path(__file__).resolve().parents[1]
PIN = "a9b2ce0b88ad294ff1cbd9b6aa1f46fe82d33afb3e7a850fea3d3d5b2ad36c9d"


class PostChargeRegistrationTests(TestCase):
    @classmethod
    def setUpClass(cls):
        cls.raw = (ROOT / "configs/continuing-tender-post-charge.json").read_bytes()
        cls.lock = json.loads(cls.raw)

    def prior(self, cp, member):
        name, = (n for n in self.lock["archives"] if f"-cp{cp}-" in n)
        with ZipFile(ROOT / "studies/archives" / name) as z:
            return z.read(member)

    def test_exact_source_pins(self):
        self.assertEqual(sha256(self.raw).hexdigest(), PIN)
        self.assertEqual(len(self.lock["archives"]), 4)
        self.assertEqual(sum(len(x["members"]) for x in self.lock["archives"].values()), 16)
        for name, row in self.lock["archives"].items():
            p = ROOT / "studies/archives" / name
            self.assertEqual(sha256(p.read_bytes()).hexdigest(), row["sha256"])
            with ZipFile(p) as z:
                for member, pin in row["members"].items():
                    self.assertEqual(z.namelist().count(member), 1)
                    self.assertEqual(sha256(z.read(member)).hexdigest(), pin)
        for member in ("ledger127.py", "registration.json"):
            self.assertEqual(self.prior(127, member), self.prior(134, member))
        self.assertEqual(self.prior(131, "MATCHED.json"), self.prior(134, "CP131-MATCHED.json"))

    def test_static_support_multiplicity_and_budgets(self):
        r = json.loads(self.prior(134, "REPORT.json"))
        limits, spec = self.lock["limits"], self.lock["primary"]
        counts = Counter(tuple(x["key"]) for x in r["histories"])
        self.assertEqual(len(counts), limits["expected_canonical_keys"])
        self.assertEqual(sum(counts.values()), limits["expected_h3_histories"])
        self.assertEqual(len({tuple(x["id"]) for x in r["histories"]}), sum(counts.values()))
        self.assertEqual(set(counts), {tuple(x["key"]) for x in r["games"]})
        for w in ("0", "3"):
            n = sum(len(x["support"][w]) for x in r["games"])
            m = sum(len(x["support"][w]) * counts[tuple(x["key"])] for x in r["games"])
            self.assertEqual(n, spec["weighted_support_memberships_by_key"][w])
            self.assertEqual(m, spec["weighted_support_memberships_lifted_to_histories"][w])
        branches = limits["max_tickets_per_pair"] * limits["max_dispositions_per_ticket"]
        self.assertEqual(branches * sum(spec["weighted_support_memberships_by_key"].values()),
                         limits["max_canonical_projected_dispositions"])
        b = branches * sum(spec["weighted_support_memberships_lifted_to_histories"].values())
        self.assertEqual(b, limits["max_literal_projected_dispositions"])
        n = b + limits["max_separate_control_branches"]
        self.assertEqual(n * 2, limits["max_total_literal_prefix_replays"])
        dates = len(self.lock["calendar"])
        self.assertEqual(n * (2 * dates - 1), limits["max_total_literal_date_rows"])
        self.assertEqual([limits["max_workers"], limits["max_seconds_per_cold_lane"],
                          limits["max_uncompressed_archive_bytes"]], [4, 810, 1600000])

    def test_same_ticket_hand_example_from_pinned_parent(self):
        r, w = json.loads(self.prior(134, "REPORT.json")), self.lock["worked"]
        row, = (x for x in r["games"] if x["key"] == w["key"])
        self.assertEqual(row["sha256"], w["matrix_sha256"])
        q, = (p for p in row["support"][str(w["weight"])] if [p["a"], p["b"]] == w["actions"])
        ticket, = (x for x in q["tickets"] if x[0] == w["winning_ticket_role"])
        self.assertEqual(ticket[1], w["disposition_ids"])
        win, failure = ticket[2]
        self.assertEqual([win[1], failure[1]], [True, False])
        self.assertEqual([win[3], failure[3]], [False, False])
        for pos, k in ((1, "h3_cash"), (2, "h3_usable_kit"), (3, "h3_own_capacity")):
            self.assertEqual([o[4][pos] for o in ticket[2]], w[k])
        held = self.lock["held_l"]
        self.assertEqual(w["post_l_hand_cash"], [i - held["seller_charge"] for i in w["h3_cash"]])
        self.assertEqual(w["post_l_hand_capacity"], [min(c // held["ordinary_base_input"],
                         held["ordinary_capacity_cap"]) for c in w["post_l_hand_cash"]])
        self.assertEqual(w["post_l_hand_status"], ["active", "active"])

    def test_l_and_later_evaluation_are_frozen_but_not_executed(self):
        physical = json.loads(self.prior(127, "registration.json"))
        old = json.loads(self.prior(134, "CP133-LOCK.json"))
        l = self.lock["held_l"]
        self.assertEqual(self.lock["calendar"], old["dates"] + ["L"])
        self.assertEqual([x[0] for x in self.lock["calendar"][-4:]], physical["primary_willingness_cycle"])
        self.assertEqual({k: l[k] for k in ("d", "join", "plans")}, {"d": "L", "join": False, "plans": {}})
        self.assertEqual(l["seller_charge"], physical["seller_charge_per_active_date"])
        self.assertEqual(l["ordinary_base_input"], physical["ordinary_base_input"])
        self.assertEqual(l["ordinary_capacity_cap"], physical["ordinary_capacity_cap"])
        self.assertEqual(physical["kit_life_dates_including_purchase_date"], 2)
        self.assertTrue(l["kit_age_after_charge"])
        self.assertFalse(l["demand_order"] or l["allow_recapitalization"])
        c = self.lock["controls"]
        self.assertEqual((c["caps"], c["origins"], c["add_on_costs"], c["purpose_weights"]),
                         (old["seller_caps"], old["origins"], old["add_on_costs"], [0, 3]))
        scoring = self.lock["optional_future_objectives"]
        self.assertEqual(Fraction(scoring["paid_L_coefficient"]), Fraction(scoring["paid_H3_coefficient"])
                         * Fraction(physical["purpose_objective_discount"]))
        self.assertEqual((scoring["D"], scoring["paid_L_units"]), ("K4", 0))
        self.assertFalse(scoring["execute_now"] or scoring["owner_payout_tiebreak"])
        self.assertTrue(self.lock["primary"]["no_resolve"])
        self.assertEqual(self.lock["status"], "registered_design_only_no_post_l_scan_or_strategy_solve")
