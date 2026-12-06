import csv
import json
import subprocess
import sys
import tempfile
import unittest
import xml.etree.ElementTree as ET
from pathlib import Path

from competition_purpose.runner import MAX_OUTPUT_ROWS, run_baselines, run_sweep

PROJECT = Path(__file__).resolve().parents[1]


class ResearchArtifactTests(unittest.TestCase):
    def test_baselines_generate_valid_reproducible_artifacts(self):
        with tempfile.TemporaryDirectory() as directory:
            first, second = Path(directory) / "first", Path(directory) / "second"
            result = run_baselines(PROJECT / "configs/selection_baselines.json", first)
            run_baselines(PROJECT / "configs/selection_baselines.json", second)
            self.assertEqual(len(result["scenarios"]), 3)
            self.assertEqual(result["initial_land_share_exact"], "1/2")
            final = {s["name"]: s for s in result["scenarios"]}
            self.assertGreater(final["reinvestment_advantage"]["final_land_share"], .98)
            self.assertEqual(final["neutral_comparison"]["final_land_share"], .5)
            self.assertLess(final["compensating_benefit_advantage"]["final_land_share"], .02)
            self.assertTrue(all(s["positive_recurrent_goal_expenditure_assumed"] for s in final.values()))
            self.assertTrue(all("exogenous" in s["compensating_benefit_status"] for s in final.values()))
            for filename in ("trajectories.csv", "summary.json", "selection.svg"):
                self.assertEqual((first / filename).read_bytes(), (second / filename).read_bytes())
            with (first / "trajectories.csv").open() as handle:
                rows = list(csv.DictReader(handle))
            self.assertEqual(len(rows), 303)
            ET.parse(first / "selection.svg")
            self.assertEqual(len(result["provenance"]["config_sha256"]), 64)
            self.assertEqual(len(result["provenance"]["model_source_sha256"]), 64)

    def test_sweep_contains_expected_boundary_and_regimes(self):
        with tempfile.TemporaryDirectory() as directory:
            result = run_sweep(PROJECT / "configs/selection_sweep.json", Path(directory))
            self.assertEqual(result["case_count"], 49)
            self.assertEqual(result["regime_counts"], {
                "land_type_gains_share": 21, "neutral": 7, "purpose_type_gains_share": 21,
            })
            ET.parse(Path(directory) / "regimes.svg")

    def test_invalid_config_does_not_create_outputs(self):
        template = json.loads((PROJECT / "configs/selection_baselines.json").read_text())
        with tempfile.TemporaryDirectory() as directory:
            config = Path(directory) / "invalid.json"
            output = Path(directory) / "should_not_exist"
            for update in ({"stepz": 100}, {"steps": -1}, {"steps": MAX_OUTPUT_ROWS}, {"initial_land_share": "nan"}, {"schema_version": True}):
                bad = {**template, **update}
                config.write_text(json.dumps(bad))
                with self.subTest(update=update), self.assertRaises(ValueError):
                    run_baselines(config, output)
                self.assertFalse(output.exists())

    def test_duplicate_scenarios_and_invalid_growth_are_rejected(self):
        template = json.loads((PROJECT / "configs/selection_baselines.json").read_text())
        with tempfile.TemporaryDirectory() as directory:
            config = Path(directory) / "invalid.json"
            template["scenarios"][1]["name"] = template["scenarios"][0]["name"]
            config.write_text(json.dumps(template))
            with self.assertRaises(ValueError):
                run_baselines(config, Path(directory) / "out")
            template["scenarios"] = [{"name": "bad", "baseline_growth": "0", "goal_cost": "1", "goal_benefit": "0"}]
            config.write_text(json.dumps(template))
            with self.assertRaises(ValueError):
                run_baselines(config, Path(directory) / "out")

    def test_boundary_start_serializes_as_strict_json(self):
        template = json.loads((PROJECT / "configs/selection_baselines.json").read_text())
        template["initial_land_share"] = "0"
        with tempfile.TemporaryDirectory() as directory:
            config = Path(directory) / "boundary.json"
            config.write_text(json.dumps(template))
            result = run_baselines(config, Path(directory) / "out")
            self.assertEqual(result["scenarios"][0]["final_land_log_odds"], "negative_infinity")
            text = (Path(directory) / "out/summary.json").read_text()
            self.assertNotIn("Infinity", text)
            self.assertNotIn("NaN", text)

    def test_cli_game_and_invalid_input_exit_status(self):
        valid = subprocess.run([sys.executable, "-m", "competition_purpose", "game", "--discount", "1/2"], cwd=PROJECT, capture_output=True, text=True)
        self.assertEqual(valid.returncode, 0, valid.stderr)
        self.assertTrue(json.loads(valid.stdout)["cooperation_incentive_satisfied"])
        invalid = subprocess.run([sys.executable, "-m", "competition_purpose", "game", "--discount", "1"], cwd=PROJECT, capture_output=True, text=True)
        self.assertNotEqual(invalid.returncode, 0)
        self.assertIn("discount must lie", invalid.stderr)
        self.assertNotIn("Traceback", invalid.stderr)


if __name__ == "__main__":
    unittest.main()

