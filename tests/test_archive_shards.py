"""The bounded archive lanes must cover, not replace, the original replay."""
from importlib.util import module_from_spec, spec_from_file_location
import json
from pathlib import Path
import subprocess
import sys
import unittest

ROOT = Path(__file__).resolve().parents[1]
SCRIPT = ROOT / "studies" / "verify.py"
SPEC = spec_from_file_location("verify_archives", SCRIPT)
VERIFY = module_from_spec(SPEC)
SPEC.loader.exec_module(VERIFY)


class ArchiveShardTests(unittest.TestCase):
    def test_real_registry_is_partitioned_exactly_once(self):
        registry = json.loads((SCRIPT.parent / "archives.json").read_bytes())
        by_group = VERIFY.archive_shards(registry)
        early, late = by_group["early"], by_group["late"]
        self.assertEqual(early + late, registry)
        self.assertEqual([x["run"] for x in early], [f"{i:03d}" for i in range(9, 63)])
        self.assertEqual(late[0]["run"], "063")
        early_files, late_files = ({row["archive"] for row in shard} for shard in (early, late))
        self.assertFalse(early_files & late_files)
        self.assertEqual(early_files | late_files, {p.name for p in (SCRIPT.parent / "archives").glob("*.zip")})

    def test_bad_boundary_fails_closed(self):
        for runs in ([], ["009", "063"], ["062", "063"], ["009", "062"],
                     ["009", "062", "062", "063"]):
            with self.subTest(runs=runs), self.assertRaises(ValueError):
                VERIFY.archive_shards([{"run": n} for n in runs])

    def test_non_python_modes_never_accept_partial_coverage(self):
        for mode, group in (("manifest", "early"), ("lean", "late"), ("python", "other")):
            with self.subTest(mode=mode, group=group):
                result = subprocess.run([sys.executable, str(SCRIPT), mode, "--archive-shard", group],
                                        cwd=ROOT, capture_output=True, text=True, timeout=5)
                self.assertEqual(result.returncode, 2)
                self.assertIn("error:", result.stderr)
                self.assertEqual(result.stdout, "")


if __name__ == "__main__":
    unittest.main()
