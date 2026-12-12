"""Adversarial controls for the CP162–179 intake, independent of network access."""

import json
from pathlib import Path
import unittest
from unittest.mock import patch

from studies import verify_numbered_exit as intake


def encode(rows):
    return (json.dumps(rows, indent=2, sort_keys=True) + "\n").encode()


class ExitIntake(unittest.TestCase):
    def setUp(self):
        self.lock = json.loads(intake.LOCK_PATH.read_bytes())
        self.prior = json.loads(intake.PREDECESSOR.read_bytes())
        self.rows = [{"run": str(i)} for i in range(30, 162)]
        self.prior["source_registry_sha256"] = intake.sha(encode(self.rows))
        self.rows.extend(self.lock["archive_rows"])
        self.lock["source_verifier_sha256"] = intake.sha(b"verifier")

    def check(self, verifier=b"verifier", suffix=b""):
        body = encode(self.rows)
        self.lock["source_registry_sha256"] = intake.sha(body)
        return intake.selected_rows(self.lock, self.prior, body + suffix, verifier)

    def test_published_scope(self):
        self.assertEqual(self.lock["source_registry_count"], 150)
        self.assertEqual([row["run"] for row in self.check()], list(map(str, range(162, 180))))
        self.assertEqual(sum(row["theorems"] for row in self.check()), 144)

    def test_digests(self):
        with self.assertRaisesRegex(ValueError, "registry digest"):
            self.check(suffix=b" ")
        with self.assertRaisesRegex(ValueError, "verifier digest"):
            self.check(b"other")

    def test_inherited_history_even_if_new_registry_repinned(self):
        self.rows[0]["bytes"] = 0
        with self.assertRaisesRegex(ValueError, "prefix"):
            self.check()

    def test_revision_and_boundary(self):
        self.lock["predecessor_prefix_count"] -= 1
        with self.assertRaisesRegex(ValueError, "boundary"):
            self.check()
        self.lock["predecessor_commit"] = "other"
        with self.assertRaisesRegex(ValueError, "revision"):
            self.check()

    def test_reorder_duplicate_or_append(self):
        for tail in (self.rows[-2:][::-1], self.rows[-1:] * 2, self.rows[-2:] + [{"run": "180"}], []):
            self.rows[148:] = tail
            with self.assertRaisesRegex(ValueError, "sequence"):
                self.check()

    def test_metadata(self):
        self.rows[-1] = dict(self.rows[-1], lean_audit="OtherAudit")
        with self.assertRaisesRegex(ValueError, "metadata"):
            self.check()

    def test_no_execution_before_checkout_check(self):
        with patch.object(intake, "check_checkout", side_effect=ValueError("dirty")), \
                patch.object(intake.subprocess, "run") as process:
            with self.assertRaisesRegex(ValueError, "dirty"):
                intake.replay(Path("."))
            process.assert_not_called()
