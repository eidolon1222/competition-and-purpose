"""Negative controls for the pinned chronological intake."""

import json
from pathlib import Path
import tempfile
import unittest
from unittest.mock import patch

from studies import verify_numbered_no_credit as intake


class NumberedNoCreditIntake(unittest.TestCase):
    def setUp(self):
        self.rows = [{"run": "127"}, {"run": "140"}, {"run": "141"}] + [
            {"run": run, "archive": f"cp{run}.zip", "theorems": 6}
            for run in intake.RUNS
        ]
        self.body = json.dumps(self.rows).encode()
        self.verifier = b"frozen native checker"
        self.lock = {
            "schema": 1,
            "source_commit": "a" * 40,
            "source_tree": "b" * 40,
            "source_verifier_sha256": intake.sha(self.verifier),
            "source_registry_sha256": intake.sha(self.body),
            "source_registry_count": len(self.rows),
            "historical_prefix_count": 2,
            "historical_prefix_sha256": intake.sha(intake.canonical(self.rows[:2])),
            "archive_rows": self.rows[3:],
        }

    def select_modified(self):
        body = json.dumps(self.rows).encode()
        self.lock["source_registry_sha256"] = intake.sha(body)
        return intake.selected_rows(self.lock, body, self.verifier)

    def test_exact_slice_excludes_reporting_study(self):
        self.assertEqual(intake.selected_rows(self.lock, self.body, self.verifier), self.rows[3:])

    def test_changed_registry_or_checker_rejected(self):
        for body, script, cause in (
            (self.body + b"\n", self.verifier, "registry digest"),
            (self.body, self.verifier + b"\n", "verifier digest"),
        ):
            with self.subTest(cause=cause), self.assertRaisesRegex(ValueError, cause):
                intake.selected_rows(self.lock, body, script)

    def test_repinning_registry_does_not_hide_older_drift(self):
        self.rows[0] = {"run": "127", "changed": True}
        with self.assertRaisesRegex(ValueError, "historical registry prefix"):
            self.select_modified()

    def test_reordered_or_duplicate_run_rejected(self):
        self.rows[3], self.rows[4] = self.rows[4], self.rows[3]
        with self.assertRaisesRegex(ValueError, "suffix"):
            self.select_modified()
        self.rows[4] = self.rows[3]
        with self.assertRaisesRegex(ValueError, "duplicate"):
            self.select_modified()

    def test_registry_repin_does_not_hide_archive_record_drift(self):
        self.rows[-1] = self.rows[-1] | {"theorems": 5}
        with self.assertRaisesRegex(ValueError, "archive records"):
            self.select_modified()

    def test_lean_is_selected_even_outside_the_formal_directory(self):
        with tempfile.TemporaryDirectory() as work:
            root = Path(work)
            conf = root / "formal" / "lean-toolchain"
            conf.parent.mkdir()
            conf.write_text("leanprover/lean4:v4.19.0\n")
            default_env = {"ELAN_TOOLCHAIN": "wrong-default"}
            pinned_env = {"ELAN_TOOLCHAIN": "leanprover/lean4:v4.19.0"}
            with patch.object(intake.subprocess, "check_output", return_value=b"Lean (version 4.19.0, ...)") as version:
                self.assertEqual(intake.lean_environment(root, default_env), pinned_env)
                version.assert_called_once_with(["lean", "--version"], cwd=root, env=pinned_env)
            with patch.object(intake.subprocess, "check_output", return_value=b"Lean (version 4.19.1, ...)"):
                with self.assertRaisesRegex(ValueError, "4.19.0 required"):
                    intake.lean_environment(root, default_env)
            conf.write_text("leanprover/lean4:v4.19.1\n")
            with self.assertRaisesRegex(ValueError, "Unexpected numbered Lean toolchain"):
                intake.lean_environment(root, default_env)

    def test_wrong_revision_tree_or_dirty_checkout_rejected(self):
        with tempfile.TemporaryDirectory() as work:
            root = Path(work).resolve()
            for responses, cause in (
                ([str(root / "other")], "checkout root"),
                ([str(root), "c" * 40], "revision"),
                ([str(root), "a" * 40, "c" * 40], "tree"),
                ([str(root), "a" * 40, "b" * 40, " M study.py"], "not clean"),
            ):
                with self.subTest(cause=cause), patch.object(intake, "git", side_effect=responses):
                    with self.assertRaisesRegex(ValueError, cause):
                        intake.check_checkout(root, self.lock)
            with patch.object(intake, "git", side_effect=[str(root), "a" * 40, "b" * 40, ""]):
                intake.check_checkout(root, self.lock)


if __name__ == "__main__":
    unittest.main()
