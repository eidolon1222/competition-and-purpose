"""Static CP133 registration checks; do not generate or solve a new game."""
from hashlib import sha256
from pathlib import Path
from unittest import TestCase
from zipfile import ZipFile
import json

ROOT = Path(__file__).resolve().parents[1]
PIN = ROOT / "configs/continuing-tender-terminal-response.json"
EXPECTED = "accca5111d1b03c48662d42ca7f527cd140651940c878be87db3f03ec21eef1b"


class TerminalResponseRegistrationTests(TestCase):
    @classmethod
    def setUpClass(cls):
        cls.raw = PIN.read_bytes()
        cls.lock = json.loads(cls.raw)

    def prior(self, cp, member):
        name, = (name for name in self.lock["archives"] if f"-cp{cp}-" in name)
        with ZipFile(ROOT / "studies/archives" / name) as z:
            return json.loads(z.read(member))

    def test_exact_pins(self):
        self.assertEqual(sha256(self.raw).hexdigest(), EXPECTED)
        self.assertEqual(len(self.lock["archives"]), 4)
        for filename, pin in self.lock["archives"].items():
            path = ROOT / "studies/archives" / filename
            self.assertEqual(sha256(path.read_bytes()).hexdigest(), pin["sha256"])
            with ZipFile(path) as z:
                for member, digest in pin["members"].items():
                    self.assertEqual(z.namelist().count(member), 1)
                    self.assertEqual(sha256(z.read(member)).hexdigest(), digest)

    def test_inherited_space_and_new_scoring_are_distinct(self):
        old = self.prior(132, "LOCK.json")
        physical = self.prior(127, "registration.json")
        lock = self.lock
        for key in ("dates", "origins", "seller_caps", "add_on_costs", "h1_commitments"):
            self.assertEqual(lock[key], old[key])
        self.assertEqual(lock["operating_menu"], old["b_action_space"])
        self.assertEqual(lock["prices"], physical["admissible_bids"])
        self.assertEqual(lock["fresh_entrant_seed"], physical["tag_and_fresh_founder_initial_cash"])
        self.assertEqual(lock["scoring"]["paid_point_weights"], old["paid_b_add_on_scores"])
        self.assertEqual(lock["scoring"]["B_input_weights"], old["registration_weights"])
        self.assertFalse(lock["scoring"]["owner_payout_tiebreak"])
        self.assertEqual(lock["scoring"]["CP130_overlap_reference_only"], ["capacity", "lex"])
        self.assertNotIn(lock["entrant_extra_action"], lock["operating_menu"])
        self.assertEqual(lock["absent_incumbent_actions"], ["absent"])

    def test_history_target_and_overlap_controls_from_archives(self):
        old, ref = self.prior(132, "VALUE.json"), self.prior(130, "TERMINAL.json")
        roots = len(old["arms"]) * len(self.lock["h1_commitments"]) * 2
        limits = self.lock["limits"]
        self.assertEqual(roots, limits["expected_h2_roots"])
        histories = sum(a["counts"]["nodes"] for a in old["arms"]) - roots
        self.assertEqual(histories, limits["expected_h3_opening_histories"])
        self.assertEqual(len(ref["arms"]), 16)
        self.assertEqual({(a["opening"]["cash"], a["opening"]["kit"]) for a in ref["arms"]},
                         {(2, 0), (3, 0)})
        for a in ref["arms"]:
            self.assertEqual((len(a["matrix_rows"]), len(a["matrix_columns"])), (11, 12))

    def test_closed_budget_for_all_willing_controls(self):
        lock = self.lock
        limits = lock["limits"]
        caps, costs, origins = (lock[key] for key in ("seller_caps", "add_on_costs", "origins"))
        active = sum(c + 1 for c in caps) * 2 * len(costs) * len(origins)
        absent = len(caps) * len(costs) * len(origins) * len(lock["absent_incumbent_statuses"])
        n = len(lock["operating_menu"])
        a = active * n * (n + 1) + absent * (n + 1)
        b = limits["expected_h3_opening_histories"] * n * (n + 1)
        self.assertEqual([active, absent, a, b], [limits[k] for k in (
            "max_active_keys", "max_absent_keys", "max_canonical_pairs_before_gates",
            "max_literal_duplicate_check_pairs")])
        self.assertLessEqual(a + b + 16 * n * (n + 1), limits["max_total_physical_pair_attempts"])
        self.assertEqual(4 * limits["max_total_physical_pair_attempts"], limits["max_total_h3_branches"])
        self.assertEqual(lock["status"], "registered_design_only_no_terminal_solve")
