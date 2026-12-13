# CP233: Reported arrears paydown does not reveal who was paid first

**Claim CP233.** Sierra Leone’s published non-cheque arrears totals rule
out one exact common repayment fraction across the listed sectors. Those
totals do not identify a payment queue. A separate exact model shows why
different queues can produce identical aggregate reports.

## What the public source records

The Ministry of Finance’s October 31, 2023
[strategy, p. 27, Table 7a](https://mof.gov.sl/wp-content/uploads/2023/10/SIERRA-LEONE-REVISED-ARREARS-CLEARANCE-STRATEGY-2023-2028-PUBLISHED-31ST-OCTOBER-2023.pdf#page=27)
gives the pre-April 2018 verified non-cheque stock, government-reported
payments in 2020 through June 2023, and the reported end-June 2023 stock.
Amounts are in new leones (NLe). These are selected cohort totals, not
an event log, a bank settlement file, or evidence that payments were
disbursed under the strategy published later that October.

| Sector | Opening NLe | Reported paid NLe | Closing NLe | Paid / opening |
| --- | ---: | ---: | ---: | ---: |
| Security (mainly medical items) | 1,035,378,416.35 | 263,474,597.28 | 771,903,819.07 | 25.45% |
| Social | 288,044.90 | dash, audited as 0.00 | 288,044.90 | 0.00% |
| Agriculture | 101,064,867.16 | 49,599,566.54 | 51,465,300.62 | 49.08% |
| Roads | 653,734,356.95 | 17,073,116.01 | 636,661,240.94 | 2.61% |
| Education | 14,748,232.62 | 2,918,096.55 | 11,830,136.07 | 19.79% |
| Health | 5,385,778.07 | 9,450.00 | 5,376,328.07 | 0.18% |
| Others | 410,259,182.29 | 203,111,331.72 | 207,147,850.57 | 49.51% |
| Total (Table 7a) | 2,220,858,878.34 | 536,186,158.10 | 1,684,672,720.24 | 24.14% |

All seven stock identities and the two printed total identities reconcile
exactly in cents. The parallel [p. 14, Table 4](https://mof.gov.sl/wp-content/uploads/2023/10/SIERRA-LEONE-REVISED-ARREARS-CLEARANCE-STRATEGY-2023-2028-PUBLISHED-31ST-OCTOBER-2023.pdf#page=14)
prints opening and paid totals each one cent lower than the seven rows
and Table 7a, with the same closing total. Both sets of printed totals
are preserved. That page’s small subtitle ends in June 2022, while its
outer caption and selected cumulative/closing columns point to June
2023. Table 7a anchors the stated period; the inconsistent subtitle
is not corrected or used to infer a separate time series. The Social
dash is preserved as printed and treated as zero *in this field*,
because that row’s opening and closing amounts are equal.

Agriculture’s NLe 49,599,566.54 of 101,064,867.16 and roads’ NLe
17,073,116.01 of 653,734,356.95 cannot be the same exact fraction.
The exact cross products in cents differ, as do all 21 pair comparisons.
The displayed fractions are rounded and played no role in the test.
These are shares of recorded stocks, not shares of vendors paid or
a comparison of time-to-payment among equally eligible claims.

### Do not substitute the plan for payments

The same page’s [Tables 7a and 7b](https://mof.gov.sl/wp-content/uploads/2023/10/SIERRA-LEONE-REVISED-ARREARS-CLEARANCE-STRATEGY-2023-2028-PUBLISHED-31ST-OCTOBER-2023.pdf#page=27)
put **projected** non-cheque paydown at NLe 1,000,885,788.85 across
2023–2028, leaving NLe 683,786,931.39 projected after 2028. Table 7b’s
**broader** financing plan lists NLe 1.385 billion cash, 205.74 million
NASSIT bonds, and 470 million expenditure rationalization. Their sum
is NLe 2.06074 billion; it is not that amount in cash or a measured
receipt. In the printed plan, payment minus financing is +2 cents in
2023 and −2 cents in 2027 despite the printed zero gap row. Those
differences net to zero and are not observed cash shortages.

The [stated criteria, pp. 21–24](https://mof.gov.sl/wp-content/uploads/2023/10/SIERRA-LEONE-REVISED-ARREARS-CLEARANCE-STRATEGY-2023-2028-PUBLISHED-31ST-OCTOBER-2023.pdf#page=21)
combine arrival order, critical-service continuity, claim verification,
debt sustainability and negotiated payment plans. This is a description
of published criteria, not evidence of the order or the weight of each
criterion in any actual payment. We did not join the April 2023 payment
workbook, named supplier records, or another cohort.

## A separate test with known payment order

Two equal 35-unit claims are eligible on both days. Opening cash is zero.
An identical 35 arrives before attempts each day; both policies try every
unpaid bill, with either A or B first. Failed claims remain eligible.
The day-one payee changes from A to B when priority switches, but either
aggregate report says that 35 was paid, 35 remains owed, and cash is
zero. By the end of day two both individual amounts are 35 and closing
cash is zero. Even naming payees in the final report does not recover
the day-one order.

With all 70 on day one, or all 70 on day two, the first payee still
depends on priority, but both daily **named totals** match, because both
claims settle on that same funded day. In the dry control neither claim
is paid and there is no first payee. Eight deterministic traces (four
funding paths × two policies) match an independent cutoff calculation.
The exercise is synthetic; it does not reconstruct any Sierra Leone
payment or assert access to its daily ledgers.

**Strongest objection.** Different sectors may have different claim
sizes, readiness, negotiated terms, or rules, and the published
aggregates are not independent bank records. The arithmetic rejects
only a literal common proportion of these stated stocks. Neither the
heterogeneous observations nor the toy counterexample rejects FIFO,
detects a political preference, or calibrates any previous objective.

**Lean vs Python.** Eleven scoped Lean 4.19.0 declarations verify the
exact Agriculture/Roads contrast, the historical one-cent total differences,
and the two-claim observational-equivalence witness and controls. The
source projection and the eight ledger traces are exact Python
calculations checked against independent re-transcription/cutoffs; no
Lean claim authenticates the source, proves all possible mechanisms,
or measures supplier liquidity. The game's inputs and results are
unchanged.

## Reproduce

The [registration](../configs/arrears-order-identification.json) and
[archive](../studies/archives/competition-purpose-cp233-arrears-order-identification.zip)
pin the public PDF by URL and SHA, the exact numerical projection,
main code, independent calculation, report and Lean audit. Neither
the PDF nor any supplier-level data is republished. Run
`python3 studies/verify.py python --archive-shard latest` and
`python3 studies/verify.py lean` (Lean 4.19.0) at the repository root.
For the focused check, extract CP233 in a clean directory, run
`python3 review233.py /absolute/path/to/checkout` and compare stdout
byte-for-byte with `REPORT-233.json`; run
`CP233_REPO=/absolute/path/to/checkout python3 -m unittest -v` there
for 16 Python checks. With Poppler, add `--pdf /path/to/original.pdf`
to verify the official original bytes and reproduce the projection
directly from its layout. That optional original-source comparison is
separate from offline CI.
