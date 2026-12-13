# CP227 | Payment date is not public-record date

**Observed evidence.** Five individual FCA payments under
AI Live Testing Support (OCID `ocds-h6vhtk-055b82`, contract 1,
supplier Advai Ltd, Companies House 12540124) have different
payer-reported payment dates but the same recorded publication
date in the UK Payments Transparency Register. The five total
**£155,403.66 excluding VAT**. This is the sum of these five
record IDs, not a census or contract-spend estimate.

| Official register detail | Payer-reported date | Net GBP | Recorded publication | Calendar days |
|---|---|---:|---|---:|
| [e85bfa19](https://payments-transparency-register.supplier-information.find-tender.service.gov.uk/Home/Details/e85bfa19-1b0a-44c0-9bb1-9c7319de09c5?returnUrl=%2F%3Fpage%3D4%26pageSize%3D10) | 2026-05-06 | 35,000.00 | 2026-12-02 | 210 |
| [4e968993](https://payments-transparency-register.supplier-information.find-tender.service.gov.uk/Home/Details/4e968993-bc39-4aa7-8f1f-a0707c5ed95a?returnUrl=%2F%3Fpage%3D4%26pageSize%3D10) | 2026-06-03 | 29,028.50 | 2026-12-02 | 182 |
| [a5e5674f](https://payments-transparency-register.supplier-information.find-tender.service.gov.uk/Home/Details/a5e5674f-a6d0-43cb-a7bc-89e7fd0b3bd2?returnUrl=%2F%3Fpage%3D2%26pageSize%3D10) | 2026-07-01 | 29,028.50 | 2026-12-02 | 154 |
| [7dbd31fb](https://payments-transparency-register.supplier-information.find-tender.service.gov.uk/Home/Details/7dbd31fb-c62b-41d0-b0bc-ef62c5c4581c?returnUrl=%2F%3Fpage%3D1%26pageSize%3D10) | 2026-08-26 | 31,173.33 | 2026-12-02 | 98 |
| [1ce6c1e7](https://payments-transparency-register.supplier-information.find-tender.service.gov.uk/Home/Details/1ce6c1e7-c770-4e2a-ac54-c9c11768a171?returnUrl=%2F%3Fpage%3D2%26pageSize%3D10) | 2026-09-30 | 31,173.33 | 2026-12-02 | 63 |

## What an as-of evaluator is allowed to see

| End of displayed calendar day | Public projection | Incorrect payment-date projection |
|---|---:|---:|
| 2026-12-01 | 0 of the 5 | 5 of the 5 |
| 2026-12-02 | 5 of the 5 | 5 of the 5 |
| 2026-12-03 | 5 of the 5 | 5 of the 5 |

The public function emits only eligible rows. It never includes hidden
IDs, amounts or a count of rows known to be hidden. The deliberately
wrong payment-clock comparator and its totals are kept in the separate
retrospective audit report. Zero means no qualifying rows **from this
fixture**, not evidence that no payments existed. An independent
SQLite date filter matches the Python replay at all 19 cutoffs.
The fixture is a reconstruction from recorded dates, not a historical
web capture. No claim is made about intra-day availability, private
notice, earlier public sources, bank receipt or spendable cash.

The [official Find a Tender OCDS record](https://www.find-tender.service.gov.uk/api/1.0/ocdsRecordPackages/ocds-h6vhtk-055b82)
provides a second clock check. Its July 8, 2025 tender precedes the
September 8 UK6 release naming Advai in a pending award. The
[September 9 Sell2Wales notice](https://www.sell2wales.gov.wales/search/show/search_view.aspx?ID=SEP542499&catID=)
also names it. The September 25 UK7 release records a September 22
signing date. A September 22 cutoff therefore includes the named
award but not that signing detail. The replay uses individual version
release dates, not the current compiled OCDS record.

The September 2025 award and contract releases show £280,560 net.
The May 2026 and September 2026 contract-amendment releases have
net amount fields of £374,080 and £187,040 respectively. The
September amendment fields £187,040 net and £224,448 gross match
the values displayed by the payment register. This checks numeric
correspondence only, not whether a field represents cumulative
value or how much the five payments cover. Under the
[Cabinet Office guidance](https://www.gov.uk/government/publications/procurement-act-2023-guidance-documents-manage-phase/guidance-contract-payment-information-html#key-points-and-policy-intent),
the cited payment reporting duty uses strictly more than £30,000
**including** VAT and procedures starting on or after April 1,
2026; older contracts can be published voluntarily. This tender
notice was already public in 2025. The fixture establishes no late
reporting or payment violation, and no trigger can be inferred from
a net amount alone.

## Reproduction and limits

The [registration](../configs/public-payment-asof.json) and
[archive](../studies/archives/competition-purpose-cp227-public-payment-asof.zip)
pin the five official factual transcriptions, relevant OCDS
version fields, source URLs and capture fingerprints. Government
source licensing is identified by the [OCDS record's Open Government
Licence](https://www.nationalarchives.gov.uk/doc/open-government-licence/version/3/).
No live requests are needed in CI. Tests cover inclusive dates,
distinct equal-amount IDs, duplicate pagination, foreign contracts,
missing or inconsistent fields, and a synthetic payment record
preceding any visible award. An absent posting date stays unknown;
a conflicting duplicate is quarantined rather than backfilled.

Eight Lean 4.19.0 declarations verify properties of the date-index
filter and the stated five-row examples. They do not prove the
sources complete or independently validate payment receipt.
CP226 was replayed unchanged; no game parameters, empirical
estimates or causal conclusions were added.
[Next: keep three distinct information clocks in a model adapter](../prompts/227-next-research-step.md).
