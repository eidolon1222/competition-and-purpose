# CP235: What one extra payment observation reveals

**Exact finite model, not an empirical reconstruction.** [CP234](payment-report-identification.md)
showed that naming all the recipients at the end of each day need not
identify who was paid first. CP235 changes the report, not any payment:
does observing a single balance or the first debit amount recover that
missing information?

## Fixed comparison

The [registration](../configs/single-payment-observation.json) pins all
288 CP234 payment sequences: 24 priorities within each of 12 known
claim-menu/funding strata. We kept both aggregate end-of-day records as
a baseline. Five other reports either add one day-one balance after
attempt 1, 2 or 3 (separately), add the amount of the first successful
debit across both days (explicitly none on dry traces), or use the
original named daily cutoffs. The balance records only cash after the
specified attempt, even if it failed. It does not record who was tried.
The first debit records no name, date or ordinal and is not an
attempt counter. Each report partitions the exact same payment traces.

## What becomes identifiable?

| Report | Classes across 12 strata | Unique first payee | Ambiguous first payee | Ambiguous day-one paid set |
|---|---:|---:|---:|---:|
| Daily totals | 14 | 6 | 210 | 60 |
| Daily totals + balance after attempt 1 | 35 | 138 | 78 | 42 |
| Daily totals + balance after attempt 2 | 45 | 56 | 160 | 48 |
| Daily totals + balance after attempt 3 | 32 | 24 | 192 | 54 |
| Daily totals + first debit amount | 30 | 168 | 48 | 36 |
| Daily named | 17 | 38 | 178 | 0 |

The final three columns count the same underlying priority/stratum
instances, not classes, probabilities or real invoices. All reports
explicitly recognize the same 72 dry instances (not included as unique
named first payees). The debit amount identifies every funded first
payee in the two distinct-price menus (144 instances). It identifies
24 more in the duplicate-price menu and leaves 48 ambiguous. Named
reports resolve every day-one set but leave more uncertainty about the
first payee. More classes are not the same as better identification of
a particular target: the attempt-2 balance gives the most classes, but
the attempt-1 balance identifies more first payees. This compares one
snapshot at different times, not a series that also retains earlier ones.

## Why neither report always tells you more

A report refines another if any two priorities it treats as identical
also match under the other report. We checked all 15 pairs of treatments
in each stratum (180 comparisons), retaining both directional
counterexamples when applicable. Every extra report refines daily
totals throughout the grid, but no pair of nonbaseline reports refines
one another in either direction across the entire grid. This does not
mean all strata have tradeoffs. First-debit amount versus named is
equivalent in three strata, strictly more informative in seven, strictly
less in one, and incomparable in one.

**Worked example.** Let A and B cost 2, C cost 4, and D cost 7. Start
with 7 in cash. With ACBD, the ledger first pays 2 to A, then 4 to C.
With BCAD, it instead first pays 2 to B, then 4 to C. Both reports show
6 paid, 9 unpaid and 1 cash at day end, and a first debit of 2. Daily
names separate the two paid sets. Conversely ACBD and CABD both pay A
and C on day one, with identical named reports on both days, but first
debits of 2 and 4. In the full-first-day duplicate control, swapping A
and B leaves all three balances, first amount, and named cutoffs alike,
and changes the first payee. The dry path identifies no first payee.
In the binary split-3 control, DCBA skips D and C on its first two
attempts: the balances are 3, 3 and then 1, and its first debit is 2.
Replacing an attempt-indexed read with a successful-debit-indexed read
would be a different and infeasible measurement on the dry path.

## Validation and limits

A separate literal oracle reconstructed all observations, membership
sets, and both directions of all comparisons, including exact recovery
of CP234's original daily and named partitions. Eighteen focused
Python cases and ten Lean 4.19.0 declarations passed. Lean proves
conditional identity from equal full-debit amounts under injective
face values, and verifies a concrete equal-amount counterexample and
skipped-attempt control. It does not formally prove the Python census.
The source is the prior synthetic archive only. Real amounts might not
be known or unique, debits can be partial or bundled, attempts may not
be logged, and the set of eligible unpaid claims can be uncertain. Even
the unnamed first amount can reveal identity under these particular
assumptions; this is not a real-world anonymity or misconduct claim.

From the repo root, with the pinned compiler available:

```bash
ROOT="$PWD"
T="$(mktemp -d)"
unzip -q studies/archives/competition-purpose-cp235-single-payment-observation.zip -d "$T"
(cd "$T" && sha256sum -c SHA256SUMS && CP235_ROOT="$ROOT" python -m unittest -v)
(cd "$T" && python review235.py "$ROOT" > /tmp/cp235-replay.json)
cmp "$T/REPORT-235.json" /tmp/cp235-replay.json
python studies/verify.py manifest
python studies/verify.py python --archive-shard latest
python studies/verify.py lean
```

[Archive](../studies/archives/competition-purpose-cp235-single-payment-observation.zip) ·
[Next test: minimal combinations](../prompts/235-next-research-step.md)
