import contextlib
from io import StringIO
import json
from pathlib import Path
import unittest

from studies import check_two_tenders, payment_timing, two_tenders

ROOT = Path(__file__).resolve().parents[1]


class BoundedExtensions(unittest.TestCase):
    def test_tender_balances_and_off_path_best_responses(self):
        stored = json.loads((ROOT/"studies/two-tenders-results.json").read_bytes())
        self.assertEqual(stored,json.loads(json.dumps(two_tenders.study())))
        with contextlib.redirect_stdout(StringIO()):
            check_two_tenders.verify(stored)

    def test_reported_quarter_remainders(self):
        output = StringIO()
        with contextlib.redirect_stdout(output):
            payment_timing.main(False)
        self.assertEqual(output.getvalue().splitlines()[1:],[
            "2024-04/06,71.23,25.39,3.38","2024-07/09,93.35,5.96,0.69",
            "2024-10/12,94.93,4.85,0.22","2025-01/03,93.29,5.92,0.79"])
