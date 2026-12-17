"""The bounded archive lanes must cover, not replace, the original replay."""
from contextlib import redirect_stdout
from importlib.util import module_from_spec, spec_from_file_location
import io
from itertools import combinations
import json
from pathlib import Path
import subprocess
import sys
import tempfile
import textwrap
import unittest
from unittest import mock

ROOT = Path(__file__).resolve().parents[1]
SCRIPT = ROOT / "studies" / "verify.py"
SPEC = spec_from_file_location("verify_archives", SCRIPT)
VERIFY = module_from_spec(SPEC)
SPEC.loader.exec_module(VERIFY)
WORKFLOW = (ROOT / ".github/workflows/research-checks.yml").read_text()
LANES = (("python_archives", "early", "EARLY"),
         ("python_archives_late", "late-head", "LATE"),
         ("python_archives_late_tail", "late-tail", "LATE_TAIL"),
         ("python_archives_recent", "recent-head", "RECENT"),
         ("python_archives_latest", "latest-head", "LATEST"),
         ("python_archives_latest_tail", "latest-tail-head", "LATEST_TAIL"),
         ("python_archives_latest_new", "latest-new-head", "LATEST_NEW"),
         ("python_archives_latest_inc", "latest-inc-head", "LATEST_INC"),
         ("python_archives_latest_current", "latest-current-head", "LATEST_CURRENT"),
         ("python_archives_latest_screen", "latest-screen-head", "LATEST_SCREEN"),
         ("python_archives_latest_observe", "latest-observe-early", "LATEST_OBSERVE"),
         ("python_archives_latest_observe_tail", "latest-observe-tail", "LATEST_OBSERVE_TAIL"),
         ("python_archives_latest_prefix", "latest-prefix-early", "LATEST_PREFIX"),
         ("python_archives_latest_prefix_tail", "latest-prefix-tail", "LATEST_PREFIX_TAIL"),
         ("python_archives_latest_placement", "latest-placement-head", "LATEST_PLACEMENT"),
         ("python_archives_latest_transfer", "latest-transfer-head", "LATEST_TRANSFER"),
         ("python_archives_latest_extension", "latest-extension-head", "LATEST_EXTENSION"),
         ("python_archives_latest_protected", "latest-protected", "LATEST_PROTECTED"))


class ArchiveShardTests(unittest.TestCase):
    def test_real_registry_is_partitioned_exactly_once(self):
        registry = json.loads((SCRIPT.parent / "archives.json").read_bytes())
        by_group = VERIFY.archive_shards(registry)
        self.assertEqual(tuple(by_group), ("early", "late-head", "late-tail", "recent-head", "latest-head",
                                           "latest-tail-head", "latest-new-head", "latest-inc-head", "latest-current-head", "latest-screen-head", "latest-observe-early", "latest-observe-tail", "latest-observe-head", "latest-prefix-early", "latest-prefix-tail", "latest-prefix-head", "latest-placement-head", "latest-transfer-head", "latest-extension-head", "latest-protected", "latest-extension", "latest-transfer", "latest-placement", "latest-prefix", "latest-observe", "latest-screen", "latest-current",
                                           "latest-new-inc", "latest-tail-new",
                                           "latest-tail", "late", "latest", "recent"))
        early, late_head, late_tail, head, latest_head, tail_head, new_head, inc_head, current_head, screen_head, observe_early, observe_tail, observe_head, prefix_early, prefix_tail, prefix_head, placement_head, transfer_head, extension_head, protected, extension, transfer, placement, prefix, observe, screen, current, new_inc, tail_new, latest_tail, late, latest, recent = by_group.values()
        self.assertEqual(early + late_head + late_tail + head + latest_head + tail_head + new_head + inc_head + current_head + screen_head + observe_early + observe_tail + prefix_early + prefix_tail + placement_head + transfer_head + extension_head + protected, registry)
        self.assertEqual(late, late_head + late_tail)
        self.assertEqual((late_head[-1]["run"], late_tail[0]["run"]), ("140", "141"))
        self.assertEqual(latest, latest_head + latest_tail)
        self.assertEqual(latest_tail, tail_head + tail_new)
        self.assertEqual(tail_new, new_head + new_inc)
        self.assertEqual(new_inc, inc_head + current)
        self.assertEqual(current, current_head + screen)
        self.assertEqual(screen, screen_head + observe)
        self.assertEqual(observe, observe_head + prefix)
        self.assertEqual(prefix, prefix_head + placement)
        self.assertEqual(placement, placement_head + transfer)
        self.assertEqual(transfer, transfer_head + extension)
        self.assertEqual(extension, extension_head + protected)
        self.assertEqual((extension_head[-1]["run"], protected[0]["run"]), ("309", "310"))
        self.assertEqual((transfer_head[-1]["run"], extension[0]["run"]), ("306", "307"))
        self.assertEqual((placement_head[-1]["run"], transfer[0]["run"]), ("304", "305"))
        self.assertEqual(prefix_head, prefix_early + prefix_tail)
        self.assertEqual((prefix_early[-1]["run"], prefix_tail[0]["run"]), ("300", "301"))
        self.assertEqual((prefix_head[-1]["run"], placement[0]["run"]), ("301", "302"))
        self.assertEqual(observe_head, observe_early + observe_tail)
        self.assertEqual((observe_early[-1]["run"], observe_tail[0]["run"]), ("297", "298"))
        self.assertEqual((observe_head[-1]["run"], prefix[0]["run"]), ("298", "299"))
        self.assertEqual((screen_head[-1]["run"], observe[0]["run"]), ("294", "295"))
        self.assertEqual((current_head[-1]["run"], screen[0]["run"]), ("292", "293"))
        self.assertEqual((inc_head[-1]["run"], current[0]["run"]), ("289", "290"))
        self.assertEqual((new_head[-1]["run"], new_inc[0]["run"]), ("286", "287"))
        self.assertEqual((tail_head[-1]["run"], tail_new[0]["run"]), ("282", "283"))
        self.assertEqual((latest_head[-1]["run"], latest_tail[0]["run"]), ("270", "271"))
        self.assertEqual(recent, head + latest)
        self.assertEqual([x["run"] for x in early], [f"{i:03d}" for i in range(9, 63)])
        self.assertEqual((len(late), late[0]["run"], late[-1]["run"]), (77, "063", "160"))
        self.assertEqual(recent[0]["run"], "161")
        self.assertEqual([x["run"] for x in head], [f"{i:03d}" for i in range(161, 166)])
        self.assertEqual(latest[0]["run"], "166")
        self.assertEqual(latest[-1], registry[-1])
        files = [{row["archive"] for row in shard} for shard in (early, late_head, late_tail, head, latest_head, tail_head, new_head, inc_head, current_head, screen_head, observe_early, observe_tail, prefix_early, prefix_tail, placement_head, transfer_head, extension_head, protected)]
        for left, right in combinations(files, 2):
            self.assertFalse(left & right)
        self.assertEqual(set.union(*files), {p.name for p in (SCRIPT.parent / "archives").glob("*.zip")})

    def test_extension_chain_requires_every_exact_member_before_success(self):
        registry = json.loads((SCRIPT.parent / "archives.json").read_bytes())
        lane = VERIFY.archive_shards(registry)["latest-extension-head"]
        calls = []
        def check(n, dst, env):
            self.assertTrue((dst / f"REPORT-{n}.json").is_file())
            calls.append(("tests", n))
            return "Ran 1 test"
        def replay(n, dst, env):
            calls.append(("replay", n))
            self.assertTrue((dst / f"solve{n}.py").is_file())
        with tempfile.TemporaryDirectory() as work, mock.patch.object(
            VERIFY, "extension_member_tests", side_effect=check
        ), mock.patch.object(VERIFY, "extension_replay", side_effect=replay), redirect_stdout(io.StringIO()) as out:
            VERIFY.extension_chain(Path(work), lane)
        self.assertEqual(calls, [("tests", "307"), ("tests", "308"), ("tests", "309"), ("replay", "309")])
        self.assertEqual(out.getvalue().splitlines(), [
            f"CP{n}: Ran 1 test, independent replay passed" for n in ("307", "308", "309")])

    def test_extension_chain_does_not_certify_an_incomplete_or_failed_chain(self):
        registry = json.loads((SCRIPT.parent / "archives.json").read_bytes())
        lane = VERIFY.archive_shards(registry)["latest-extension-head"]
        with tempfile.TemporaryDirectory() as work, self.assertRaisesRegex(ValueError, "roster"):
            VERIFY.extension_chain(Path(work), lane[1:])
        unpack = VERIFY.unpack
        def drift(item, dst):
            unpack(item, dst)
            if item["run"] == "307":
                (dst / "REPORT-307.json").write_text("wrong ancestor bytes")
        with tempfile.TemporaryDirectory() as work, mock.patch.object(
            VERIFY, "unpack", side_effect=drift
        ), mock.patch.object(VERIFY, "extension_member_tests", return_value="Ran 1 test"), mock.patch.object(
            VERIFY, "extension_replay"
        ) as replay, redirect_stdout(io.StringIO()) as out, self.assertRaisesRegex(ValueError, "no longer binds"):
            VERIFY.extension_chain(Path(work), lane)
        replay.assert_not_called()
        self.assertEqual(out.getvalue(), "")
        with tempfile.TemporaryDirectory() as work, mock.patch.object(
            VERIFY, "extension_member_tests", return_value="Ran 1 test"
        ), mock.patch.object(VERIFY, "extension_replay", side_effect=TimeoutError), redirect_stdout(
            io.StringIO()) as out, self.assertRaises(TimeoutError):
            VERIFY.extension_chain(Path(work), lane)
        self.assertEqual(out.getvalue(), "")

    def test_protected_chain_replays_cp312_and_binds_prior_reports(self):
        registry = json.loads((SCRIPT.parent / "archives.json").read_bytes())
        lane = VERIFY.archive_shards(registry)["latest-protected"][:3]
        self.assertEqual(tuple(x["run"] for x in lane), ("310", "311", "312"))
        with tempfile.TemporaryDirectory() as work, mock.patch.object(
            VERIFY, "extension_replay"
        ) as replay, redirect_stdout(io.StringIO()) as out:
            member = mock.Mock(return_value="Ran 1 test")
            VERIFY.extension_chain(Path(work), lane, ("310", "311", "312"), member)
        self.assertEqual([call.args[0] for call in member.call_args_list], ["310", "311", "312"])
        self.assertEqual(replay.call_count, 1)
        self.assertEqual(replay.call_args.args[0], "312")
        self.assertEqual(out.getvalue().splitlines(), [
            f"CP{n}: Ran 1 test, independent replay passed" for n in ("310", "311", "312")])

    def test_protected_chain_replays_cp314_and_fails_closed_on_cp313_drift(self):
        registry = json.loads((SCRIPT.parent / "archives.json").read_bytes())
        lane = VERIFY.archive_shards(registry)["latest-protected"][:5]
        runs = ("310", "311", "312", "313", "314")
        self.assertEqual(tuple(x["run"] for x in lane), runs)
        with tempfile.TemporaryDirectory() as work, mock.patch.object(
            VERIFY, "extension_replay"
        ) as replay, redirect_stdout(io.StringIO()) as out:
            member = mock.Mock(return_value="Ran 1 test")
            VERIFY.extension_chain(Path(work), lane, runs, member)
        self.assertEqual([x.args[0] for x in member.call_args_list], list(runs))
        self.assertEqual(replay.call_count, 1)
        self.assertEqual(replay.call_args.args[0], "314")
        self.assertEqual(out.getvalue().splitlines(), [
            f"CP{n}: Ran 1 test, independent replay passed" for n in runs])
        unpack = VERIFY.unpack
        def drift(item, dst):
            unpack(item, dst)
            if item["run"] == "313":
                (dst / "REPORT-313.json").write_text("wrong ancestor bytes")
        with tempfile.TemporaryDirectory() as work, mock.patch.object(
            VERIFY, "unpack", side_effect=drift
        ), mock.patch.object(VERIFY, "extension_replay") as replay, redirect_stdout(
            io.StringIO()) as out, self.assertRaisesRegex(ValueError, "CP314.*CP313"):
            VERIFY.extension_chain(Path(work), lane, runs, mock.Mock(return_value="Ran 1 test"))
        replay.assert_not_called()
        self.assertEqual(out.getvalue(), "")

    def test_protected_chain_replays_cp316_and_fails_closed_on_cp315_drift(self):
        registry = json.loads((SCRIPT.parent / "archives.json").read_bytes())
        lane = VERIFY.archive_shards(registry)["latest-protected"][:7]
        runs = ("310", "311", "312", "313", "314", "315", "316")
        self.assertEqual(tuple(x["run"] for x in lane), runs)
        with tempfile.TemporaryDirectory() as work, mock.patch.object(
            VERIFY, "extension_replay"
        ) as replay, redirect_stdout(io.StringIO()) as out:
            member = mock.Mock(return_value="Ran 1 test")
            VERIFY.extension_chain(Path(work), lane, runs, member)
        self.assertEqual([x.args[0] for x in member.call_args_list], list(runs))
        self.assertEqual(replay.call_count, 1)
        self.assertEqual(replay.call_args.args[0], "316")
        self.assertEqual(out.getvalue().splitlines(), [
            f"CP{n}: Ran 1 test, independent replay passed" for n in runs])
        unpack = VERIFY.unpack
        def drift(item, dst):
            unpack(item, dst)
            if item["run"] == "315":
                (dst / "REPORT-315.json").write_text("wrong ancestor bytes")
        with tempfile.TemporaryDirectory() as work, mock.patch.object(
            VERIFY, "unpack", side_effect=drift
        ), mock.patch.object(VERIFY, "extension_replay") as replay, redirect_stdout(
            io.StringIO()) as out, self.assertRaisesRegex(ValueError, "CP316.*CP315"):
            VERIFY.extension_chain(Path(work), lane, runs, mock.Mock(return_value="Ran 1 test"))
        replay.assert_not_called()
        self.assertEqual(out.getvalue(), "")

    def test_protected_chain_replays_cp318_and_fails_closed_on_cp317_drift(self):
        registry = json.loads((SCRIPT.parent / "archives.json").read_bytes())
        lane = VERIFY.archive_shards(registry)["latest-protected"][:9]
        runs = ("310", "311", "312", "313", "314", "315", "316", "317", "318")
        self.assertEqual(tuple(x["run"] for x in lane), runs)
        with tempfile.TemporaryDirectory() as work, mock.patch.object(
            VERIFY, "extension_replay"
        ) as replay, redirect_stdout(io.StringIO()) as out:
            member = mock.Mock(return_value="Ran 1 test")
            VERIFY.extension_chain(Path(work), lane, runs, member)
        self.assertEqual([x.args[0] for x in member.call_args_list], list(runs))
        self.assertEqual(replay.call_count, 1)
        self.assertEqual(replay.call_args.args[0], "318")
        self.assertEqual(out.getvalue().splitlines(), [
            f"CP{n}: Ran 1 test, independent replay passed" for n in runs])
        unpack = VERIFY.unpack
        def drift(item, dst):
            unpack(item, dst)
            if item["run"] == "317":
                (dst / "REPORT-317.json").write_text("wrong ancestor bytes")
        with tempfile.TemporaryDirectory() as work, mock.patch.object(
            VERIFY, "unpack", side_effect=drift
        ), mock.patch.object(VERIFY, "extension_replay") as replay, redirect_stdout(
            io.StringIO()) as out, self.assertRaisesRegex(ValueError, "CP318.*CP317"):
            VERIFY.extension_chain(Path(work), lane, runs, mock.Mock(return_value="Ran 1 test"))
        replay.assert_not_called()
        self.assertEqual(out.getvalue(), "")

    def test_protected_chain_replays_cp320_and_fails_closed_on_cp319_drift(self):
        registry = json.loads((SCRIPT.parent / "archives.json").read_bytes())
        lane = VERIFY.archive_shards(registry)["latest-protected"][:11]
        runs = ("310", "311", "312", "313", "314", "315", "316", "317", "318", "319", "320")
        self.assertEqual(tuple(x["run"] for x in lane), runs)
        with tempfile.TemporaryDirectory() as work, mock.patch.object(
            VERIFY, "extension_replay"
        ) as replay, redirect_stdout(io.StringIO()) as out:
            member = mock.Mock(return_value="Ran 1 test")
            VERIFY.extension_chain(Path(work), lane, runs, member)
        self.assertEqual([x.args[0] for x in member.call_args_list], list(runs))
        self.assertEqual(replay.call_count, 1)
        self.assertEqual(replay.call_args.args[0], "320")
        self.assertEqual(out.getvalue().splitlines(), [
            f"CP{n}: Ran 1 test, independent replay passed" for n in runs])
        unpack = VERIFY.unpack
        def drift(item, dst):
            unpack(item, dst)
            if item["run"] == "319":
                (dst / "REPORT-319.json").write_text("wrong ancestor bytes")
        with tempfile.TemporaryDirectory() as work, mock.patch.object(
            VERIFY, "unpack", side_effect=drift
        ), mock.patch.object(VERIFY, "extension_replay") as replay, redirect_stdout(
            io.StringIO()) as out, self.assertRaisesRegex(ValueError, "CP320.*CP319"):
            VERIFY.extension_chain(Path(work), lane, runs, mock.Mock(return_value="Ran 1 test"))
        replay.assert_not_called()
        self.assertEqual(out.getvalue(), "")

    def test_protected_chain_replays_cp321_and_fails_closed_on_cp320_drift(self):
        registry = json.loads((SCRIPT.parent / "archives.json").read_bytes())
        lane = VERIFY.archive_shards(registry)["latest-protected"][:12]
        runs = ("310", "311", "312", "313", "314", "315", "316", "317", "318", "319", "320", "321")
        self.assertEqual(tuple(x["run"] for x in lane), runs)
        with tempfile.TemporaryDirectory() as work, mock.patch.object(
            VERIFY, "extension_replay"
        ) as replay, redirect_stdout(io.StringIO()) as out:
            member = mock.Mock(return_value="Ran 1 test")
            VERIFY.extension_chain(Path(work), lane, runs, member)
        self.assertEqual([x.args[0] for x in member.call_args_list], list(runs))
        self.assertEqual(replay.call_count, 1)
        self.assertEqual(replay.call_args.args[0], "321")
        self.assertEqual(out.getvalue().splitlines(), [
            f"CP{n}: Ran 1 test, independent replay passed" for n in runs])
        unpack = VERIFY.unpack
        def drift(item, dst):
            unpack(item, dst)
            if item["run"] == "320":
                (dst / "REPORT-320.json").write_text("wrong ancestor bytes")
        with tempfile.TemporaryDirectory() as work, mock.patch.object(
            VERIFY, "unpack", side_effect=drift
        ), mock.patch.object(VERIFY, "extension_replay") as replay, redirect_stdout(
            io.StringIO()) as out, self.assertRaisesRegex(ValueError, "CP321.*CP320"):
            VERIFY.extension_chain(Path(work), lane, runs, mock.Mock(return_value="Ran 1 test"))
        replay.assert_not_called()
        self.assertEqual(out.getvalue(), "")

    def test_protected_chain_replays_cp322_and_fails_closed_on_cp321_drift(self):
        registry = json.loads((SCRIPT.parent / "archives.json").read_bytes())
        lane = VERIFY.archive_shards(registry)["latest-protected"][:13]
        runs = ("310", "311", "312", "313", "314", "315", "316", "317", "318", "319", "320", "321", "322")
        self.assertEqual(VERIFY.PROTECTED_CHAIN, runs)
        self.assertEqual(tuple(x["run"] for x in lane), runs)
        with tempfile.TemporaryDirectory() as work, mock.patch.object(
            VERIFY, "extension_replay"
        ) as replay, redirect_stdout(io.StringIO()) as out:
            member = mock.Mock(return_value="Ran 1 test")
            VERIFY.extension_chain(Path(work), lane, runs, member)
        self.assertEqual([x.args[0] for x in member.call_args_list], list(runs))
        self.assertEqual(replay.call_count, 1)
        self.assertEqual(replay.call_args.args[0], "322")
        self.assertEqual(out.getvalue().splitlines(), [
            f"CP{n}: Ran 1 test, independent replay passed" for n in runs])
        unpack = VERIFY.unpack
        def drift(item, dst):
            unpack(item, dst)
            if item["run"] == "321":
                (dst / "REPORT-321.json").write_text("wrong ancestor bytes")
        with tempfile.TemporaryDirectory() as work, mock.patch.object(
            VERIFY, "unpack", side_effect=drift
        ), mock.patch.object(VERIFY, "extension_replay") as replay, redirect_stdout(
            io.StringIO()) as out, self.assertRaisesRegex(ValueError, "CP322.*CP321"):
            VERIFY.extension_chain(Path(work), lane, runs, mock.Mock(return_value="Ran 1 test"))
        replay.assert_not_called()
        self.assertEqual(out.getvalue(), "")

    def test_bad_boundary_fails_closed(self):
        valid = ["009", "062", "063", "140", "141", "160", "161", "165", "166", "270", "271", "282", "283", "286", "287", "289", "290", "292", "293", "294", "295", "297", "298", "300", "301", "304", "305", "306", "307", "309", "310"]
        boundaries = (1, 3, 5, 7, 9, 11, 13, 15, 17, 19, 21, 22, 23, 24, 25, 27, 29)
        for runs in ([], *([*valid[:i], *valid[i+1:]] for i in boundaries),
                     *([*valid[:i], valid[i], *valid[i:]] for i in boundaries),
                     [*valid[:3], "160", "141", "140", *valid[6:]], valid[:-1]):
            with self.subTest(runs=runs), self.assertRaises(ValueError):
                VERIFY.archive_shards([{"run": n} for n in runs])

    def test_non_python_modes_never_accept_partial_coverage(self):
        for mode, group in (("manifest", "early"), ("manifest", "recent"), ("lean", "late"), ("lean", "late-head"), ("manifest", "late-tail"),
                            ("lean", "recent"), ("manifest", "latest"), ("lean", "recent-head"),
                            ("manifest", "latest-head"), ("lean", "latest-tail"), ("manifest", "latest-tail-head"),
                            ("lean", "latest-tail-new"), ("manifest", "latest-new-head"),
                            ("lean", "latest-new-inc"), ("manifest", "latest-inc-head"),
                            ("lean", "latest-current-head"), ("manifest", "latest-screen"), ("lean", "latest-screen-head"), ("manifest", "latest-observe"), ("lean", "latest-observe-head"), ("manifest", "latest-observe-early"), ("lean", "latest-observe-tail"), ("manifest", "latest-prefix"), ("lean", "latest-prefix-head"), ("manifest", "latest-prefix-early"), ("lean", "latest-prefix-tail"), ("manifest", "latest-placement"), ("lean", "latest-placement-head"), ("manifest", "latest-transfer"), ("lean", "latest-transfer-head"), ("manifest", "latest-extension"), ("lean", "latest-extension-head"), ("manifest", "latest-protected"), ("lean", "latest-current"), ("python", "other")):
            with self.subTest(mode=mode, group=group):
                result = subprocess.run([sys.executable, str(SCRIPT), mode, "--archive-shard", group],
                                        cwd=ROOT, capture_output=True, text=True, timeout=5)
                self.assertEqual(result.returncode, 2)
                self.assertIn("error:", result.stderr)
                self.assertEqual(result.stdout, "")

    def test_all_lanes_wired_to_combined(self):
        self.assertIn("needs: [" + ", ".join(job for job, _, _ in LANES) + "]", WORKFLOW)
        for job, selection, key in LANES:
            start = WORKFLOW.index(f"  {job}:\n")
            self.assertIn(f"--archive-shard {selection}\n", WORKFLOW[start:].split("\n\n")[0] + "\n")
            self.assertIn(f"ARCHIVE_{key}_RESULT: ${{{{ needs.{job}.result }}}}", WORKFLOW)

    def test_guard_rejects_failure_or_skipping(self):
        block = WORKFLOW.split("        run: |\n", 1)[1].split("      - uses:", 1)[0]
        guard = textwrap.dedent(block)
        names = [f"ARCHIVE_{key}_RESULT" for _, _, key in LANES]
        success = dict.fromkeys(names, "success")
        self.assertEqual(subprocess.run(["bash", "-c", guard], env=success, capture_output=True).returncode, 0)
        for name in names:
            for status in ("failure", "cancelled", "skipped"):
                with self.subTest(lane=name, status=status):
                    result = subprocess.run(["bash", "-c", guard], env=success | {name: status},
                                            capture_output=True)
                    self.assertEqual(result.returncode, 1)
                    self.assertIn(status.encode(), result.stderr)


if __name__ == "__main__":
    unittest.main()
