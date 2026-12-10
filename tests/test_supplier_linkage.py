"""Independent SQLite and order-statistic checks on the frozen public cohort."""
import json
import sqlite3
import subprocess
import sys
import unittest

from studies.supplier_linkage.analyse import OBSERVED, describe


class SupplierLinkageTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.snapshot = json.loads(OBSERVED.read_text(encoding="utf-8"))
        cls.result = describe(cls.snapshot)

    def test_exact_join_and_date_coverage_with_sql(self):
        rows = self.snapshot["payments"]["rows"]
        with sqlite3.connect(":memory:") as db:
            db.execute("CREATE TABLE i (contract INTEGER, payment INTEGER, supplier INTEGER,"
                       " issue TEXT, due TEXT, paid TEXT, matches INTEGER)")
            db.executemany("INSERT INTO i VALUES (?, ?, ?, ?, ?, ?, ?)",
                           [[row[k] for k in ("contract", "payment", "supplier", "issue",
                                              "due", "buyer_payment", "contract_matches")]
                            for row in rows])
            counts = db.execute(
                "SELECT COUNT(*), COUNT(DISTINCT contract), COUNT(DISTINCT supplier),"
                " COUNT(DISTINCT payment), SUM(matches = 1), COUNT(due), COUNT(paid),"
                " COUNT(CASE WHEN due IS NOT NULL AND paid IS NOT NULL THEN 1 END),"
                " SUM(paid > due), SUM(paid < issue) FROM i"
            ).fetchone()
            self.assertEqual(counts, (60, 60, 60, 11, 60, 48, 43, 34, 9, 11))
            self.assertEqual(db.execute("SELECT COUNT(*) FROM "
                                        "(SELECT DISTINCT contract, payment FROM i)").fetchone()[0], 60)
            intervals = [v for (v,) in db.execute(
                "SELECT CAST(julianday(paid) - julianday(due) AS INTEGER) FROM i"
                " WHERE paid IS NOT NULL AND due IS NOT NULL ORDER BY 1")]
        self.assertEqual((intervals[16] + intervals[17]) / 2, self.result["timing"]["median_days"])
        self.assertEqual(self.result["timing"]["median_days"], -9.5)
        self.assertEqual((intervals[0], intervals[-1]), (-354, 25))

    def test_separate_delivery_and_finance_denominators(self):
        r = self.result
        self.assertEqual([r["contracts_with_execution_rows"], r["contracts_with_real_delivery_dates"],
                          r["contracts_with_following_delivery_date"], r["following_delivery_and_due_known"]],
                         [7, 6, 3, 2])
        self.assertEqual(r["status_date_disagreements"], 0)
        self.assertEqual(r["late_count_bounds_given_missing_only"], [9, 35])
        self.assertEqual(r["exclude_payment_before_issue"]["paired"], 23)
        self.assertEqual(r["exclude_payment_before_issue"]["after_due"], 9)
        self.assertEqual(r["exclude_payment_before_issue"]["median_days"], -12)
        self.assertEqual(r["first_half"]["after_due"], 1)
        self.assertEqual(r["second_half"]["after_due"], 8)
        self.assertEqual(r["exclude_due_more_than_year_after_issue"]["median_days"], -9)
        finance = self.snapshot["financial_coverage"]
        self.assertEqual(finance["document_types"], {"other_document_type": 59,
                                                    "NIT_without_exact_nine_digit_form": 1})
        self.assertEqual(finance["distinct_exact_nits"], 0)
        self.assertIsNone(finance["source_hashes"]["financial_response"])
        self.assertEqual(finance["source_hashes"]["payments"],
                         self.snapshot["payments"]["hashes"]["payments_including_next"])

    def test_published_offline_command_reproduces_the_table(self):
        completed = subprocess.run(
            [sys.executable, str(OBSERVED.with_name("analyse.py"))],
            check=True, capture_output=True, text=True,
        )
        output = json.loads(completed.stdout)
        self.assertEqual(output, self.result)
        for group, expected in {
            "timing": (34, 9, -21, -9.5, 1.25),
            "first_half": (15, 1, -23, -18, -3.5),
            "second_half": (19, 8, -19, -4, 10.5),
            "exclude_payment_before_issue": (23, 9, -21, -12, 8),
            "exclude_due_more_than_year_after_issue": (33, 9, -21, -9, 2),
        }.items():
            values = output[group]
            with self.subTest(group=group):
                self.assertEqual(tuple(values[k] for k in (
                    "paired", "after_due", "q1_days", "median_days", "q3_days",
                )), expected)
