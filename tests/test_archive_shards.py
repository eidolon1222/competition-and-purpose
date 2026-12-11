"""The bounded archive lanes must cover, not replace, the original replay."""
from importlib.util import module_from_spec, spec_from_file_location
from itertools import combinations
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
        self.assertEqual(tuple(by_group), ("early", "late", "recent"))
        early, late, recent = by_group.values()
        self.assertEqual(early + late + recent, registry)
        self.assertEqual([x["run"] for x in early], [f"{i:03d}" for i in range(9, 63)])
        self.assertEqual((len(late), late[0]["run"], late[-1]["run"]), (77, "063", "160"))
        self.assertEqual(recent[0]["run"], "161")
        files = [{row["archive"] for row in shard} for shard in by_group.values()]
        for left, right in combinations(files, 2):
            self.assertFalse(left & right)
        self.assertEqual(set.union(*files), {p.name for p in (SCRIPT.parent / "archives").glob("*.zip")})

    def test_bad_boundary_fails_closed(self):
        for runs in ([], ["009", "063"], ["062", "063", "160", "161"],
                     ["009", "062", "160"], ["009", "062", "063", "161"],
                     ["009", "062", "062", "160", "161"],
                     ["009", "062", "160", "160", "161"],
                     ["009", "160", "062", "161"]):
            with self.subTest(runs=runs), self.assertRaises(ValueError):
                VERIFY.archive_shards([{"run": n} for n in runs])

    def test_non_python_modes_never_accept_partial_coverage(self):
        for mode, group in (("manifest", "early"), ("manifest", "recent"), ("lean", "late"),
                            ("lean", "recent"), ("python", "other")):
            with self.subTest(mode=mode, group=group):
                result = subprocess.run([sys.executable, str(SCRIPT), mode, "--archive-shard", group],
                                        cwd=ROOT, capture_output=True, text=True, timeout=5)
                self.assertEqual(result.returncode, 2)
                self.assertIn("error:", result.stderr)
                self.assertEqual(result.stdout, "")


if __name__ == "__main__":
    unittest.main()
