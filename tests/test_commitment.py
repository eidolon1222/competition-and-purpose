"""Independent exact deviation oracle for the 776 complete commitment games."""

import csv
from fractions import Fraction as F
from itertools import product
import json
from pathlib import Path
import tempfile
import unittest
import xml.etree.ElementTree as ET

from competition_purpose import commitment as model
from competition_purpose.__main__ import main
from competition_purpose.commitment_runner import SHARD_BYTES, run_commitment, validate

ROOT = Path(__file__).resolve().parents[1]
CONFIG = ROOT / "configs/shared_commitment.json"
LITERAL = {(0, 0): (3, 3), (0, 1): (0, 5), (1, 0): (5, 0), (1, 1): (1, 1)}


def bit(actions):
    return "".join(str(int(x)) for x in actions)


def letters(actions):
    return "".join("CD"[a] for a in actions)


def independent(config):
    """Build raw games and deviations without using production configs, transitions, or utilities."""
    for term, b, names in product(
        [None, *product(config["deposits"], config["activation_fees"], config["signals"], config["reservation_fees"])],
        config["equal_budgets"], config["profiles"],
    ):
        objectives = [tuple(F(config["objectives"][p][k]) for k in ("cooperation_value", "delivery_value"))
                      for p in names]
        yield term, b, tuple(names), objectives


def literal_oracle(term, b, values):
    deposit, fee, evidence, reservation = (0, 0, None, 0) if term is None else term
    hists = [choice for choice in product((False, True), repeat=2)
             if not any(choice) or (term is not None and b >= reservation)]
    delivery = []
    for _, w in values:
        scores = [F(), w - 1]
        delivery.append([bool(index) for index in range(2) if scores[index] == max(scores)])
    ds = tuple(product(*delivery))

    def literal(h, act, delivered=(False, False)):
        activated = term is not None and all(h) and b >= reservation + fee + deposit
        materials, utility = [], []
        for i in range(2):
            cash = F(b) + 1 - int(h[i]) * reservation
            revenue = LITERAL[act][i]
            if activated:
                cash -= fee + deposit
                p = F(evidence["detection" if act[i] else "false_positive"])
                cash += deposit * (1 - p)
            cash += revenue
            after = cash - int(delivered[i])
            materials.append(after - (b + 1))
            cooperation, purpose = values[i]
            utility.append(after - (b + 1) + cooperation * (1 - act[i]) + purpose * delivered[i])
        return tuple(materials), tuple(utility), activated

    def change(choice, i):
        x = list(choice)
        x[i] = not x[i]
        return tuple(x)

    best = {}
    for h in hists:
        best[h] = {}
        for act in LITERAL:
            baseline = literal(h, act, ds[0])[1]
            differences = tuple(baseline[i] - literal(h, change(act, i), ds[0])[1][i] for i in range(2))
            if min(differences) >= 0:
                best[h][act] = differences
    witnesses = {}
    outcomes = {}
    selections = 0
    for context in product(LITERAL, repeat=len(hists)):
        # Check all project-action profiles at all feasible histories. No local
        # outcome may be made credible by being unreachable on the chosen path.
        if any(a not in best[h] for h, a in zip(hists, context, strict=True)):
            continue
        selections += 1
        for idx, h in enumerate(hists):
            deviations = []
            for player in range(2):
                flip = change(h, player)
                if flip not in hists:
                    deviations.append(None)
                else:
                    other_idx = hists.index(flip)
                    deviations.append(literal(h, context[idx], ds[0])[1][player]
                                      - literal(flip, context[other_idx], ds[0])[1][player])
            if all(x is None or x >= 0 for x in deviations):
                witnesses[h, tuple(map(letters, context))] = tuple(deviations)
                for d in ds:
                    outcomes[h, letters(context[idx]), d] = literal(h, context[idx], d)
    return best, witnesses, outcomes, selections


class CommitmentGameTest(unittest.TestCase):
    def test_full_grid_against_independent_literal_game_and_deviations(self):
        config = json.loads(CONFIG.read_bytes())
        n = 0
        for term, b, names, values in independent(config):
            c = None if term is None else model.Contract(term[0], term[1], **term[2], reservation_fee=term[3])
            game = model.Game((b, b), tuple(model.Objective(*o) for o in values), c)
            expected_stage, expected_witnesses, expected_outcomes, expected_selections = literal_oracle(term, b, values)
            sol = model.solve(game)
            self.assertEqual(expected_selections, sol.credible_selection_count)
            self.assertEqual({h: {letters(a): g for a, g in rows.items()} for h, rows in expected_stage.items()},
                             {h: {e.actions: e.utility_advantage_vs_unilateral_flip for e in table}
                              for h, table in zip(sol.histories, sol.credible, strict=True)})
            self.assertEqual(expected_witnesses, {(w.offers, w.continuation_actions): w.offer_advantage_vs_unilateral_flip
                                                 for w in sol.witnesses})
            self.assertEqual(set(expected_outcomes), set(sol.unique_outcomes()))
            for (h, actions, d), (m, u, active) in expected_outcomes.items():
                stage = game.project(h, actions)
                self.assertEqual(game.delivery_payoffs(stage, d), (m, u))
                self.assertEqual(stage.active, active)
            n += 1
        self.assertEqual(n, 776)

    def test_mixed_objective_can_copy_project_without_delivery(self):
        a, b = [model.Game((8, 8), (model.Objective(), second), model.Contract(3, 0, 1, 0, 1))
                for second in (model.Objective(), model.Objective(0, "5/4"))]
        ma, pb = model.solve(a), model.solve(b)
        self.assertEqual(ma.witnesses, pb.witnesses)
        h = (True, True)
        self.assertIn((h, "CC", (False, False)), ma.unique_outcomes())
        self.assertIn((h, "CC", (False, True)), pb.unique_outcomes())
        self.assertEqual(b.delivery_payoffs(b.project(h, "CC"), (False, True)),
                         ((F(2), F(1)), (F(2), F(9, 4))))

    def test_nonactivation_even_with_strict_funded_cooperation(self):
        g = model.Game((8, 8), (model.Objective(), model.Objective()), model.Contract(3, 0, 1, 0, 1))
        sol = model.solve(g)
        self.assertEqual({(h, a) for h, a, _ in sol.unique_outcomes()},
                         {((True, True), "CC"), ((False, False), "DD")})
        self.assertTrue(all(w.deviation_status == ("strict", "strict") for w in sol.witnesses))
        self.assertTrue(all(w.continuation_actions == ("DD", "DD", "DD", "CC") for w in sol.witnesses))

    def test_offer_funding_signal_and_fee_are_separate(self):
        actors = (model.Objective(), model.Objective())
        poor = model.Game((2, 2), actors, model.Contract(3, 0, 1, 0))
        self.assertEqual(poor.project((True, True), "DD").activation_status, "both_offered_not_funded")
        self.assertEqual(poor.project((True, True), "DD").expected_forfeit, (0, 0))
        fees = model.Game((8, 8), actors, model.Contract(3, 0, "3/4", "1/4", 1))
        active = fees.project((True, True), "CD")
        self.assertEqual((active.material, active.expected_forfeit), ((F(-7, 4), F(7, 4)), (F(3, 4), F(9, 4))))
        refused = fees.project((True, False), "CD")
        self.assertEqual((refused.reservation_paid, refused.expected_forfeit), ((1, 0), (0, 0)))
        self.assertNotIn("CC", {row.actions for row in model.project_equilibria(fees, (True, True))})
        costly = model.Game((8, 8), actors, model.Contract(3, 3, 1, 0))
        self.assertEqual({e.actions for e in model.project_equilibria(costly, (True, True))}, {"CC"})
        self.assertFalse(any(all(h) for h, _, _ in model.solve(costly).unique_outcomes()))

    def test_all_ties_and_no_action_alternative_preserved(self):
        g = model.Game((8, 8), (model.Objective(), model.Objective()), model.Contract(2, 0, 1, 0))
        stage = {x.actions: x.deviation_status for x in model.project_equilibria(g, (True, True))}
        self.assertEqual(stage, {"CC": ("tie", "tie"), "CD": ("strict", "tie"), "DC": ("tie", "strict")})
        b = model.Game((2, 2), (model.Objective(), model.Objective("3/2", 1)))
        s = model.solve(b)
        self.assertEqual(s.witnesses[0].deviation_status, ("uncontested", "uncontested"))
        self.assertEqual(set(s.unique_outcomes()), {((False, False), "DC", (False, False)),
                                                   ((False, False), "DC", (False, True))})

    def test_invalid_funding_and_inputs_fail(self):
        for args in ((True, 1, 1, 0), (1, -1, 1, 0), (1, 1, .5, 0), (1, 1, 1, "3/2")):
            with self.assertRaises(ValueError):
                model.Contract(*args)
        g = model.Game((0, 1), (model.Objective(), model.Objective()), model.Contract(1, 0, 1, 0, 1))
        self.assertEqual(g.histories, ((False, False), (False, True)))
        with self.assertRaises(ValueError):
            g.project((True, False), "DD")
        with self.assertRaises(ValueError):
            g.project((False, False), [])


class CommitmentArtifactsTest(unittest.TestCase):
    def test_cli_full_artifacts_replay_and_match_configured_provenance(self):
        with tempfile.TemporaryDirectory() as tmp:
            first, second = Path(tmp) / "first", Path(tmp) / "second"
            self.assertEqual(main(["commitment", "--config", str(CONFIG), "--output", str(first)]), 0)
            report = run_commitment(CONFIG, second)
            self.assertEqual(report["case_count"], 776)
            self.assertEqual(report["case_flags"]["credible_active_cc"], 76)
            self.assertEqual(report["case_flags"]["supports_active_cc"], 30)
            self.assertEqual(report["case_flags"]["supports_strict_offer_and_project_cc"], 6)
            self.assertEqual(report["material_imitation_crosscheck"]["exact_project_and_offer_support_matches"], 194)
            for path in first.iterdir():
                self.assertEqual(path.read_bytes(), (second / path.name).read_bytes())
            tables = {}
            for name, files in report["file_index"].items():
                collected = []
                for part in files["files"]:
                    self.assertLessEqual((first / part).stat().st_size, SHARD_BYTES)
                    with (first / part).open() as file:
                        collected.extend(csv.DictReader(file))
                self.assertEqual(len(collected), files["rows"])
                tables[name] = collected
            self.assertEqual([len(tables[k]) for k in ("scenarios", "histories", "continuations", "witnesses", "outcomes")],
                             [776, 3080, 3300, 2081, 2150])
            histories = {}
            for row in tables["histories"]:
                histories.setdefault(row["case_id"], {}).update({row["offers"]: row["credible_projects"].split("|")})
            for row in tables["witnesses"]:
                record = dict(x.split(":") for x in row["selected_credible_project_continuations"].split("|"))
                self.assertEqual(set(record), set(histories[row["case_id"]]))
                self.assertTrue(all(a in histories[row["case_id"]][h] for h, a in record.items()))
                self.assertEqual(row["project"], record[row["offers"]])
            ET.parse(first / "support.svg")

    def test_config_validator_rejects_duplicate_signal_and_nonexact_probabilities(self):
        raw = json.loads(CONFIG.read_bytes())
        changes = ({"schema_version": True}, {"signals": [raw["signals"][0], raw["signals"][0]]},
                   {"signals": [{"detection": .75, "false_positive": 0}]}, {"profiles": [["M", "X"]]})
        for change in changes:
            with self.assertRaises(ValueError):
                validate(raw | change)


if __name__ == "__main__":
    unittest.main()
