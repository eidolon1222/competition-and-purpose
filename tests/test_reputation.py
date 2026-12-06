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

from competition_purpose.reputation import Case, beliefs, candidates
from competition_purpose.reputation_runner import build, validate

ROOT = Path(__file__).resolve().parents[1]
CONFIG = ROOT / "configs/noisy_reputation.json"
REFERENCE = ROOT / "examples/reputation"


def literal(case, institution):
    """Enumerate the complete pure-strategy product and replay terminal payoffs."""
    pi, h, f, r = case
    p_types = (1-pi, pi)
    q = {"D": (h, 1-h), "N": (f, 1-f)}
    results = {}
    all_beliefs = {}

    def outcomes(action, player, rules):
        actor_material = actor_utility = F(0)
        for signal, response in enumerate(rules):
            material = (r if response == "R" else 0) - (action == "D")
            utility = material + (F(3, 4) if (action == "D" and player == 1) else 0)
            actor_material += q[action][signal] * material
            actor_utility += q[action][signal] * utility
        return actor_material, actor_utility

    for a0, a1 in product("ND", repeat=2):
        actions = (a0, a1)
        map_name = "".join(actions)
        joints = [{action: sum((p_types[i] * q[action][s] for i, a in enumerate(actions) if a == action), F(0))
                   for action in "DN"} for s in range(2)]
        masses = [j["D"]+j["N"] for j in joints]
        profit = tuple((j["D"] - j["N"]) / mass for j, mass in zip(joints, masses))
        all_beliefs[map_name] = [
            (j["D"], j["N"], mass, j["D"]/mass, pay)
            for j, mass, pay in zip(joints, masses, profit)
        ]
        for rules in product("XR", repeat=2):
            if institution == "binding_positive":
                if rules != ("R", "X"):
                    continue
            elif any((gain if response == "R" else 0) < (0 if response == "R" else gain)
                     for gain, response in zip(profit, rules)):
                continue
            actual = [outcomes(action, i, rules) for i, action in enumerate(actions)]
            alternate = [outcomes("D" if action == "N" else "N", i, rules) for i, action in enumerate(actions)]
            margin = tuple(outcomes("D", i, rules)[1] - outcomes("N", i, rules)[1] for i in range(2))
            accepted = tuple(a[1] >= b[1] for a, b in zip(actual, alternate))
            results[map_name, "".join(rules)] = (
                accepted, margin, tuple(a[0] for a in actual), tuple(a[1] for a in actual), profit,
                sum((m*g for m, g, rule in zip(masses, profit, rules) if rule == "R"), F(0)),
                sum((j["D"] for j in joints), F(0)),
                sum((m for m, rule in zip(masses, rules) if rule == "R"), F(0)),
            )
    return results, all_beliefs


class ReputationTests(unittest.TestCase):
    def test_literal_independent_full_grid(self):
        config = json.loads(CONFIG.read_bytes())
        _, evidence = build(config)
        exported = {(r["case_id"],r["institution"],r["type_map"],r["receiver"]): r
                    for r in evidence["candidates"]}
        exported_beliefs = {(r["case_id"], r["type_map"], r["signal"]): r for r in evidence["beliefs"]}
        seen_rows = seen_beliefs = 0
        for row in evidence["cases"]:
            values = tuple(F(row[k]) for k in ("prior_p", "hit", "false_alarm", "renewal_return"))
            case_id = row["case_id"]
            delivered = {}
            for institution in ("discretion", "binding_positive"):
                oracle, post = literal(values, institution)
                solver = {(w.type_map, w.receiver): (w.actor_best, w.actor_margin, w.actor_cash, w.actor_utility,
                          w.receiver_if_renew, w.receiver_cash, w.delivery_mass, w.renewal_mass)
                          for w in candidates(Case(*values), institution)}
                self.assertEqual(solver, oracle)
                delivered[institution] = sorted({vals[-2] for vals in oracle.values() if all(vals[0])})
                self.assertEqual(row[f"{institution}_delivery_mass_support"],
                                 "|".join(map(str, delivered[institution])))
                accepted_names = {a + "/" + b for (a, b), result in oracle.items() if all(result[0])}
                self.assertEqual(set(row[f"{institution}_support"].split("|")), accepted_names)
                for (a, b), (ok, margin, cash, utility, profit, partner, delivery, renewal) in oracle.items():
                    r = exported[case_id, institution, a, b]
                    self.assertEqual((r["m_best"], r["p_best"]), tuple(map(int, ok)))
                    self.assertEqual(r["supported"], int(all(ok)))
                    self.assertEqual((r["m_tie"],r["p_tie"]), tuple(int(x == 0) for x in margin))
                    exact_columns = ("m_utility_d_minus_n", "p_utility_d_minus_n",
                                     "m_actor_cash", "p_actor_cash", "m_actor_utility", "p_actor_utility",
                                     "positive_if_renew", "negative_if_renew", "receiver_cash", "delivery_mass",
                                     "renewal_mass")
                    self.assertEqual(tuple(F(r[k]) for k in exact_columns),
                                     (*margin, *cash, *utility, *profit, partner, delivery, renewal))
                    seen_rows += 1
            for map_name, belief_coords in post.items():
                for signal, values_s in zip("+-", belief_coords):
                    r = exported_beliefs[case_id, map_name, signal]
                    self.assertEqual(tuple(F(r[k]) for k in ("joint_d", "joint_n", "signal_mass",
                                                            "posterior_d", "if_renew")), values_s)
                    seen_beliefs += 1
            differences = [b-d for d, b in product(delivered["discretion"], delivered["binding_positive"])]
            self.assertEqual(row["binding_all_strictly_higher"], int(min(differences) > 0))
            self.assertEqual(row["binding_some_lower"], int(min(differences) < 0))
        self.assertEqual((len(evidence["cases"]), seen_rows, seen_beliefs), (135, 1206, 1080))

    def test_benchmark_support_and_both_types_absolute_cash(self):
        keys = (0, F(1, 2), 1, 2, 3)
        seen = {"discretion": [], "binding_positive": []}
        for r in keys:
            game = Case("1/2", "3/4", "1/4", r)
            for institution in seen:
                witnesses = [w for w in candidates(game, institution) if w.supported]
                seen[institution].append({w.type_map for w in witnesses})
        self.assertEqual(seen["discretion"], [{"NN"}, {"NN", "ND"}, {"NN", "ND"}, {"NN", "ND"}, {"NN"}])
        self.assertEqual(seen["binding_positive"], [{"NN"}, {"NN", "ND"}, {"ND"}, {"ND", "DD"}, {"DD"}])
        w = next(w for w in candidates(game, "binding_positive") if w.supported)
        self.assertEqual((w.actor_cash, w.actor_utility, w.receiver_cash),
                         ((F(5, 4), F(5, 4)), (F(5, 4), F(2)), F(3, 4)))

    def test_threshold_posteriors_and_fixed_deviation(self):
        game = Case("1/4", "3/4", "1/4", 1)
        p, n = beliefs(game, "ND")
        self.assertEqual((p.signal_mass, n.signal_mass), (F(3, 8), F(5, 8)))
        self.assertEqual((p.posterior_d, n.posterior_d), (F(1, 2), F(1, 10)))
        rows = [w for w in candidates(game, "discretion") if w.type_map == "ND"]
        self.assertEqual({(w.receiver, w.supported) for w in rows}, {("XX", False), ("RX", True)})
        w = next(w for w in rows if w.supported)
        self.assertEqual(w.actor_margin, (F(-1, 2), F(1, 4)))
        self.assertEqual(w.receiver_cash, 0)  # Receiver tie is credible only on positive signal.

    def test_uninformative_and_reverse_technology(self):
        for case in (Case("1/2", "1/2", "1/2", 5), Case("1/2", "1/4", "3/4", 1)):
            for institution in ("discretion", "binding_positive"):
                w = {(w.type_map, w.receiver) for w in candidates(case, institution) if w.supported}
                self.assertIn(("NN", "XX" if institution == "discretion" else "RX"), w)
                self.assertEqual(("ND", "XR") in w, case.hit < case.false_alarm and institution == "discretion")

    def test_binding_pays_receiver_loss_not_discretion(self):
        game = Case("1/2", "3/4", "1/4", 0)
        discretion, binding = ([w for w in candidates(game, i) if w.supported][0]
                               for i in ("discretion", "binding_positive"))
        self.assertEqual(discretion.receiver_cash, 0)
        self.assertEqual(binding.receiver_if_renew, (-1, -1))
        self.assertEqual(binding.receiver_cash, F(-1, 4))

    def test_rejects_noninterior_and_duplicate_inputs(self):
        for args in [(0, "1/2", "1/2", 0), ("1/2", 1, "1/2", 0),
                     ("1/2", "1/2", 0, 0), ("1/2", "1/2", "1/2", -1)]:
            with self.assertRaises(ValueError):
                Case(*args)
        data = json.loads(CONFIG.read_bytes())
        for fields in ({"schema_version": True}, {"priors_p": ["1/2", "0.5"]},
                       {"signal_rates": [["1/2"]]}, {"renewal_returns": []}):
            with self.assertRaises(ValueError):
                validate({**data, **fields})

    def test_complete_comparison_controls(self):
        summary, _ = build(json.loads(CONFIG.read_bytes()))
        pairs = summary["paired_delivery_comparisons"]
        self.assertEqual((pairs["all"]["delivery_support_equal"], pairs["all"]["binding_all_strictly_higher"],
                          pairs["all"]["binding_some_lower"]), (66, 38, 15))
        self.assertEqual(pairs["equal"]["delivery_support_equal"], 27)
        self.assertEqual(pairs["reverse"]["binding_some_lower"], 12)
        self.assertEqual(summary["institutions"]["binding_positive"]["any_receiver_loss"], 82)

    def test_cli_index_and_artifact_replay(self):
        with tempfile.TemporaryDirectory() as work:
            out = Path(work)
            subprocess.run([sys.executable, "-m", "competition_purpose", "reputation", "--config",
                            str(CONFIG), "--output", str(out)], cwd=ROOT, check=True, capture_output=True)
            generated = json.loads((out / "summary.json").read_bytes())
            reference = json.loads((REFERENCE / "summary.json").read_bytes())
            for item in (generated, reference):
                item.pop("provenance")
            self.assertEqual(generated, reference)
            self.assertEqual({p.name for p in out.iterdir()}, {"summary.json", *generated["artifacts"]})
            candidate_rows = 0
            for name, metadata in generated["artifacts"].items():
                body = (out / name).read_bytes()
                self.assertEqual(body, (REFERENCE / name).read_bytes())
                self.assertEqual(metadata, {"bytes": len(body), "sha256": hashlib.sha256(body).hexdigest()})
                self.assertLessEqual(len(body), 90_000)
                if name.startswith("candidates-"):
                    candidate_rows += len(list(csv.DictReader(body.decode().splitlines())))
            self.assertEqual(candidate_rows, generated["candidate_policy_rows"])
