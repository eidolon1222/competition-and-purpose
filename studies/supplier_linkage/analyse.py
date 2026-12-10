"""Describe the frozen Colombian invoice cohort without any network calls."""
import json
from collections import Counter
from datetime import date
from pathlib import Path
from statistics import median, quantiles

OBSERVED = Path(__file__).with_name("observed.json")


def days_between(end, start):
    return (date.fromisoformat(end) - date.fromisoformat(start)).days


def timing(rows):
    paired = [r for r in rows if r["buyer_payment"] and r["due"]]
    days = [days_between(r["buyer_payment"], r["due"]) for r in paired]
    limits = quantiles(days, n=4, method="inclusive") if len(days) > 1 else []
    return {
        "paired": len(paired),
        "after_due": sum(d > 0 for d in days),
        "on_due": days.count(0),
        "before_due": sum(d < 0 for d in days),
        "min_days": min(days, default=None),
        "q1_days": limits[0] if limits else None,
        "median_days": median(days) if days else None,
        "q3_days": limits[2] if limits else None,
        "max_days": max(days, default=None),
    }


def describe(snapshot):
    cohort = snapshot["payments"]
    rows = cohort["rows"]
    if cohort["buyer_payment_field"] != "fecha_real_de_pago" or cohort["right_boundary_tied"]:
        raise ValueError("The field or cohort boundary differs from the registration")

    def count_distinct(*keys):
        return len({tuple(row[k] for k in keys) for row in rows
                    if all(row[k] is not None for k in keys)})

    def inconsistent(row):
        return bool(row["buyer_payment"] and row["buyer_payment"] < row["issue"])

    dated = [row for row in rows if row["buyer_payment"]]
    later = [row for row in dated
             if any(d > row["buyer_payment"] for d in row["reported_delivery_dates"])]
    full = timing(rows)
    unknown = len(rows) - full["paired"]
    split = len(rows) // 2
    # The long positive due-date horizon is a data-quality sensitivity only.
    within_year = [row for row in rows if not row["due"]
                   or days_between(row["due"], row["issue"]) <= 365]
    return {
        "cohort": len(rows),
        "unique_issue_dates": len({row["issue"] for row in rows}),
        "unmatched_contracts": sum(r["contract_matches"] == 0 for r in rows),
        "ambiguous_contracts": sum(r["contract_matches"] > 1 for r in rows),
        "distinct_contracts": count_distinct("contract"),
        "distinct_suppliers": count_distinct("supplier"),
        "distinct_contract_payment_keys": count_distinct("contract", "payment"),
        "distinct_contract_invoice_keys": count_distinct("contract", "invoice"),
        "distinct_payment_codes_alone": count_distinct("payment"),
        "distinct_invoice_codes_alone": count_distinct("invoice"),
        "status": dict(sorted(Counter(r["status"] for r in rows).items())),
        "missing": {k: sum(row[k] is None for row in rows)
                    for k in ("issue", "lodged", "due", "buyer_payment", "supplier")},
        "status_date_disagreements": sum((r["status"] == "Pagado") != bool(r["buyer_payment"])
                                        for r in rows),
        "payment_before_issue": sum(inconsistent(r) for r in rows),
        "payment_before_lodged": sum(bool(r["lodged"]) and r["buyer_payment"] < r["lodged"]
                                     for r in dated),
        "timing": full,
        "first_half": timing(rows[:split]),
        "second_half": timing(rows[split:]),
        "exclude_payment_before_issue": timing([r for r in rows if not inconsistent(r)]),
        "exclude_due_more_than_year_after_issue": timing(within_year),
        "late_count_bounds_given_missing_only": [full["after_due"], full["after_due"] + unknown],
        "contracts_with_execution_rows": len({r["contract"] for r in rows if r["execution_row_count"]}),
        "contracts_with_real_delivery_dates": len({r["contract"] for r in rows if r["reported_delivery_dates"]}),
        "contracts_with_following_delivery_date": len({r["contract"] for r in later}),
        "following_delivery_and_due_known": sum(r["due"] is not None for r in later),
        "corporate_linkage": snapshot["financial_coverage"]["document_types"],
    }


if __name__ == "__main__":
    print(json.dumps(describe(json.loads(OBSERVED.read_text(encoding="utf-8"))),
                     ensure_ascii=False, indent=2, sort_keys=True))
