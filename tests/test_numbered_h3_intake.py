"""Fail-closed tests for the pinned CP158–161 intake."""
from copy import deepcopy
import json
from pathlib import Path
import tempfile
import unittest
from unittest.mock import patch

from studies import verify_numbered_h3 as h3
from studies.verify_numbered_waiting import LOCK_PATH as WAITING_LOCK


def original_bytes(rows):
    return (json.dumps(rows, indent=2, sort_keys=True) + "\n").encode()


class H3IntakeTests(unittest.TestCase):
    def setUp(self):
        self.published = json.loads(h3.LOCK_PATH.read_bytes())
        self.prefix = [{"run": "127"}, {"run": "157", "title": "prior replay"}]
        self.rows = deepcopy(self.published["archive_rows"])
        self.registry = self.prefix + self.rows
        self.verifier = b"fixture verifier"
        self.prior = {
            "source_commit": "prior-exact-revision",
            "source_registry_count": len(self.prefix),
            "source_registry_sha256": h3.sha(original_bytes(self.prefix)),
        }
        self.lock = {
            "schema": 1,
            "source_registry_count": len(self.registry),
            "source_registry_sha256": h3.sha(original_bytes(self.registry)),
            "source_verifier_sha256": h3.sha(self.verifier),
            "predecessor_commit": self.prior["source_commit"],
            "predecessor_prefix_count": len(self.prefix),
            "archive_rows": deepcopy(self.rows),
        }

    def select(self, rows=None, verifier=None, *, repin_registry=False):
        body = original_bytes(self.registry if rows is None else rows)
        if repin_registry:
            self.lock["source_registry_sha256"] = h3.sha(body)
        return h3.selected_rows(
            self.lock, self.prior, body, self.verifier if verifier is None else verifier
        )

    def test_exact_four_ordered_suffix(self):
        self.assertEqual(self.select(), self.rows)
        self.assertEqual(tuple(row["run"] for row in self.rows), h3.RUNS)

    def test_published_scope_agrees_with_predecessor_and_lean_count(self):
        prior = json.loads(WAITING_LOCK.read_bytes())
        self.assertEqual(self.published["predecessor_commit"], prior["source_commit"])
        self.assertEqual(self.published["predecessor_prefix_count"], prior["source_registry_count"])
        self.assertEqual(self.published["source_registry_count"], 132)
        self.assertEqual([row["theorems"] for row in self.rows], [8, 9, 8, 9])

    def test_registry_and_verifier_bytes_each_fail_closed(self):
        changed = deepcopy(self.registry)
        changed[-1]["bytes"] += 1
        with self.assertRaisesRegex(ValueError, "registry digest"):
            self.select(changed)
        with self.assertRaisesRegex(ValueError, "verifier digest"):
            self.select(verifier=b"different verifier")

    def test_rewritten_predecessor_rejected_even_with_recomputed_new_pins(self):
        changed = deepcopy(self.registry)
        changed[0]["title"] = "rewritten historical entry"
        with self.assertRaisesRegex(ValueError, "predecessor registry prefix"):
            self.select(changed, repin_registry=True)
        self.lock["predecessor_commit"] = "different prior"
        with self.assertRaisesRegex(ValueError, "predecessor revision"):
            self.select(repin_registry=True)

    def test_no_added_duplicate_or_reordered_target(self):
        with self.assertRaisesRegex(ValueError, "registry count"):
            self.select(self.registry + [{"run": "162"}], repin_registry=True)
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
            with patch.object(h3, "check_checkout", side_effect=ValueError("not exact")):
                with patch.object(h3.subprocess, "run") as process:
                    with self.assertRaisesRegex(ValueError, "not exact"):
                        h3.replay(Path(work))
                    process.assert_not_called()


if __name__ == "__main__":
    unittest.main()
