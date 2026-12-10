import unittest

from studies.replay_pinned_shard import partition


class ArchivePartitionTests(unittest.TestCase):
    def test_partitions_keep_order_and_cover_every_entry(self):
        rows = [{"run": n} for n in ("009", "043", "062", "063", "140")]
        shards = partition(rows)
        self.assertEqual(shards["early"], rows[:3])
        self.assertEqual(shards["late"], rows[3:])
        self.assertEqual(shards["early"] + shards["late"], rows)

    def test_ambiguous_or_empty_boundaries_are_rejected(self):
        for runs in [(), ("009", "140"), ("062", "140"), ("009", "062"),
                     ("009", "062", "062", "140"), ("009", "009", "062", "140")]:
            with self.subTest(runs=runs), self.assertRaises(ValueError):
                partition([{"run": n} for n in runs])
