"""Adversarial controls for the CP154–157 intake boundary."""

from copy import deepcopy
import json
from pathlib import Path
import tempfile
import unittest
from unittest.mock import patch

from studies import verify_numbered_waiting as waiting
from studies.verify_numbered_no_credit import LOCK_PATH as PREDECESSOR_LOCK


class WaitingIntakeTests(unittest.TestCase):
    def setUp(self):
        self.published = json.loads(waiting.LOCK_PATH.read_bytes())
        self.prefix = [{"run": "127"}, {"run": "153", "title": "distinct predecessor"}]
        self.rows = deepcopy(self.published["archive_rows"])
        self.registry = self.prefix + self.rows
        self.verifier = b"fixture verifier"
        self.lock = {
            "schema": 1,
            "source_registry_count": len(self.registry),
            "source_registry_sha256": waiting.sha(waiting.canonical(self.registry)),
            "source_verifier_sha256": waiting.sha(self.verifier),
            "predecessor_prefix_count": len(self.prefix),
            "predecessor_prefix_sha256": waiting.sha(waiting.canonical(self.prefix)),
            "archive_rows": deepcopy(self.rows),
        }

    def select(self, rows=None, verifier=None, *, repin_registry=False):
        body = waiting.canonical(self.registry if rows is None else rows)
        if repin_registry:
            self.lock["source_registry_sha256"] = waiting.sha(body)
        return waiting.selected_rows(self.lock, body, self.verifier if verifier is None else verifier)

    def test_accepts_exact_four_ordered_archives(self):
        self.assertEqual(self.select(), self.rows)
        self.assertEqual(tuple(row["run"] for row in self.rows), waiting.RUNS)

    def test_published_scope_agrees_with_predecessor_and_lean_count(self):
        prior = json.loads(PREDECESSOR_LOCK.read_bytes())
        self.assertEqual(self.published["predecessor_commit"], prior["source_commit"])
        self.assertEqual(self.published["predecessor_prefix_count"], prior["source_registry_count"])
        self.assertEqual(self.published["source_registry_count"], 128)
        self.assertEqual([row["theorems"] for row in self.rows], [8, 9, 9, 9])

    def test_registry_and_verifier_bytes_each_fail_closed(self):
        changed = deepcopy(self.registry)
        changed[-1]["bytes"] += 1
        with self.assertRaisesRegex(ValueError, "registry digest"):
            self.select(changed)
        with self.assertRaisesRegex(ValueError, "verifier digest"):
            self.select(verifier=b"different verifier")

    def test_no_rewritten_predecessor_even_with_recomputed_source_digest(self):
        changed = deepcopy(self.registry)
        changed[0]["title"] = "rewritten historical entry"
        with self.assertRaisesRegex(ValueError, "predecessor registry prefix"):
            self.select(changed, repin_registry=True)

    def test_no_added_duplicate_or_reordered_target(self):
        with self.assertRaisesRegex(ValueError, "registry count"):
            self.select(self.registry + [{"run": "158"}], repin_registry=True)
        changed = deepcopy(self.registry)
        changed[-1] = changed[-2]
        with self.assertRaisesRegex(ValueError, "duplicate IDs"):
            self.select(changed, repin_registry=True)
        changed = self.registry[:-2] + list(reversed(self.registry[-2:]))
        with self.assertRaisesRegex(ValueError, "Unexpected numbered suffix"):
            self.select(changed, repin_registry=True)

    def test_full_archive_records_are_checked(self):
        changed = deepcopy(self.registry)
        changed[-1]["lean_audit"] = "WrongAudit"
        with self.assertRaisesRegex(ValueError, "archive records"):
            self.select(changed, repin_registry=True)

    def test_checkout_is_checked_before_source_execution(self):
        with tempfile.TemporaryDirectory() as work:
            with patch.object(waiting, "check_checkout", side_effect=ValueError("not exact")):
                with patch.object(waiting.subprocess, "run") as process:
                    with self.assertRaisesRegex(ValueError, "not exact"):
                        waiting.replay(Path(work))
                    process.assert_not_called()


if __name__ == "__main__":
    unittest.main()
