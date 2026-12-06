import csv
from fractions import Fraction as F
import hashlib
from itertools import product
import json
from pathlib import Path
import subprocess
import sys
import tempfile
import unittest

from competition_purpose.renewal import Schedule, public_support, solve
from competition_purpose.renewal_runner import build, validate


ROOT = Path(__file__).resolve().parents[1]
CONFIG = ROOT / "configs/voluntary_renewal.json"
EXAMPLES = ROOT / "examples/renewal"


def literal_oracle(b, r_n, r_d, s_n, s_d, v):
    """Enumerate pairs of terminal alternatives and check every literal deviation."""
    terminal = {
        ("N", "X"): (F(0), F(0), F(0)),
        ("N", "R"): (r_n, s_n, r_n),
        ("D", "X"): (F(-1), F(0), v - 1),
        ("D", "R"): (r_d - 1, s_d, r_d - 1 + v),
    }
    answer = set()
    for after_n, after_d in product("XR", "XR" if b else ("",)):
        allowed = {"N": after_n}
        if after_d:
            allowed["D"] = after_d
        if any(terminal[a, response][1] < terminal[a, alternative][1]
               for a, response in allowed.items() for alternative in "XR"):
            continue
        for a, response in allowed.items():
            terminal_payoff = terminal[a, response]
            if any(terminal_payoff[2] < terminal[other, alternate][2]
                   for other, alternate in allowed.items()):
                continue
            margin = terminal["D", after_d][2] - terminal["N", after_n][2] if after_d else None
            answer.add((tuple(allowed.values()), a, response, *terminal_payoff, margin))
    return answer


def observed(game, v):
    return {(w.policy, w.outcome.action, w.outcome.response, w.outcome.actor_cash, w.outcome.partner_cash,
             w.outcome.actor_utility, w.margin_d_over_n) for w in solve(game, v)}


class RenewalTests(unittest.TestCase):
    def test_literal_independent_full_grid(self):
        config = json.loads(CONFIG.read_bytes())
        ratios = tuple(map(F, config["renewal_returns"]))
        checked = 0
        for b, r_n, r_d, s_n, s_d in product((0, 1), ratios, ratios, (-1, 0, 1), (-1, 0, 1)):
            for v in (F(0), F(3, 4)):
                game = Schedule(b, 1, r_n, r_d, s_n, s_d)
                self.assertEqual(observed(game, v), literal_oracle(b, r_n, r_d, s_n, s_d, v))
                checked += 1
        self.assertEqual(checked, 900)

    def test_thresholds_with_exact_ties(self):
        expected_m = ["N", "N", "N", "DN", "D"]
        expected_p = ["N", "DN", "D", "D", "D"]
        for r, m, p in zip(map(F, (0, "1/4", "1/2", 1, "3/2")), expected_m, expected_p):
            game = Schedule(1, 1, 0, r, -1, 1)
            for value, expected, threshold in ((0, m, F(1)), (F(3, 4), p, F(1, 4))):
                witnesses = solve(game, value)
                self.assertEqual({w.outcome.action for w in witnesses}, set(expected))
                self.assertTrue(all(w.policy == ("X", "R") and w.margin_d_over_n == r - threshold
                                    for w in witnesses))
        self.assertEqual(public_support(solve(game, 0)), {("D", "R", F(1, 2), 1)})
        self.assertEqual(public_support(solve(game, F(3, 4))), public_support(solve(game, 0)))

    def test_nonconditional_and_reverse_controls(self):
        for s_n, s_d in ((-1, -1), (1, 1), (1, -1)):
            game = Schedule(1, 1, "3/2", "3/2", s_n, s_d)
            for v in (0, F(3, 4)):
                self.assertEqual({w.outcome.action for w in solve(game, v)}, {"N"})

    def test_partner_ties_preserve_contingencies_and_material_outcomes(self):
        game = Schedule(1, 1, 0, "1/4", 0, 0)
        witnesses = solve(game, "3/4")
        self.assertEqual({w.policy for w in witnesses}, set(product("XR", repeat=2)))
        self.assertEqual({row for row in public_support(witnesses) if row[0] == "D"},
                         {("D", "R", F(-3, 4), 0)})
        self.assertEqual({w.outcome.actor_utility for w in witnesses}, {F(0)})
        self.assertEqual({w.outcome.actor_cash for w in witnesses}, {F(-3, 4), F(0)})

    def test_infeasible_d_has_no_phantom_partner_decision(self):
        witnesses = solve(Schedule("1/2", 1, 2, 100, 0, 1), "3/4")
        self.assertEqual({w.policy for w in witnesses}, {("R",), ("X",)})
        self.assertTrue(all(w.margin_d_over_n is None and w.outcome.action == "N" for w in witnesses))

    def test_custom_cost_and_invalid_inputs(self):
        game = Schedule("1/2", "1/2", 0, "1/4", -1, 1)
        self.assertEqual({w.outcome.action for w in solve(game, "1/4")}, {"N", "D"})
        with self.assertRaises(ValueError):
            Schedule(True, 1, 0, 0, 0, 0)
        with self.assertRaises(ValueError):
            Schedule(1, 0, 0, 0, 0, 0)
        with self.assertRaises(ValueError):
            solve(game, -1)
        raw = json.loads(CONFIG.read_bytes())
        for fields in ({"schema_version": True}, {"budgets": [0, "0"]}, {"partner_surpluses": []}):
            with self.assertRaises(ValueError):
                validate({**raw, **fields})

    def test_grid_support_aggregates(self):
        summary, pairs, witnesses = build(json.loads(CONFIG.read_bytes()))
        self.assertEqual((len(pairs), len(witnesses), summary["distinct_typed_public_outcomes"]),
                         (450, 1456, 1288))
        affordable = summary["counts"]["affordable"]
        self.assertEqual([affordable[key] for key in ("both_can_deliver", "both_must_deliver",
                                                      "delivery_diagnostic_of_purpose",
                                                      "any_diagnostic_public_outcome")], [48, 9, 52, 66])
        self.assertEqual(affordable["support_relations"],
                         {"equal": 159, "material_proper_subset": 38, "purpose_proper_subset": 14,
                          "partial_overlap": 4, "disjoint": 10})
        for row in pairs:
            self.assertLessEqual(row["material_can_deliver"], row["purpose_can_deliver"])
            self.assertLessEqual(row["material_must_deliver"], row["purpose_must_deliver"])

    def test_cli_replays_indexed_artifacts(self):
        with tempfile.TemporaryDirectory() as tmp:
            out = Path(tmp)
            subprocess.run([sys.executable, "-m", "competition_purpose", "renewal", "--config",
                            str(CONFIG), "--output", str(out)], cwd=ROOT, check=True, capture_output=True)
            result = json.loads((out / "summary.json").read_bytes())
            reference = json.loads((EXAMPLES / "summary.json").read_bytes())
            for summary in (result, reference):
                summary.pop("provenance")  # environment/checkout may legitimately differ
            self.assertEqual(result, reference)
            self.assertEqual({p.name for p in out.iterdir()}, {"summary.json", *result["artifacts"]})
            for name, metadata in result["artifacts"].items():
                body = (out / name).read_bytes()
                self.assertEqual(body, (EXAMPLES / name).read_bytes())
                self.assertEqual(metadata, {"bytes": len(body), "sha256": hashlib.sha256(body).hexdigest()})
                self.assertLessEqual(len(body), 90_000)
            with (out / "witnesses-01.csv").open(newline="") as file:
                rows = list(csv.DictReader(file))
            self.assertTrue(all(not row["after_d"] and not row["d_minus_n"] for row in rows
                                if int(row["pair_id"]) <= 225))
