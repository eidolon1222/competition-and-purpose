# CP253: Does an unnamed paid count tell us who was paid?

[Registration](../configs/unnamed-payment-count.json) ·
[Prior comparison](joint-settlement-buckets.md) ·
[Reproducible archive](../studies/archives/competition-purpose-cp253-unnamed-payment-count.zip) ·
[Continuation](../prompts/253-next-research-step.md)

## Result

An occurrence bit helps distinguish “nobody was paid” from “at
least one claim was paid.” **An unnamed count helps beyond that
split.** With the strongest ledger, grant known, no quote, and
two-unit paid and cash buckets, the bit restores 36 first-payee
and 36 terminal paid-set singleton identities. The count restores
another **13 first payees and 17 terminal sets**, all on records
already known to have positive payment. It restores the exact
report's recipient candidate sets for all 1,296 rows in that
setting, but it does not restore all exact amounts or classes.

The count can help even without coarsening money amounts: at
ledger mask 3, with no quote, the exact paid and closing totals
alone can conflate two different positive counts. The strongest
exact no-quote ledger is a negative control: the count changes
none of its compatibility classes.

## Comparison

Keep the same 1,296 physical histories, six posted grants,
three price menus and rules, all 24 priority orders, and the
same day clock. The first day pays zero throughout. At the second
cutoff report no new field, a true/false “at least one paid
claim” bit, the exact count of distinct paid claims without
names, or both. Strictly positive prices and the held absence of
repeat payments make a zero count equivalent to zero paid cash
within this model. Count plus bit has exactly the same classes
as count alone.

Cross masks 3 (first two slot closes), 7 (first three slot
closes), 119 (first three slot closes plus attempt flags 2–4),
grant known/hidden, no quote or exact scheduled A or D, and
paid/close widths 1/1, 1/2, 1/4, 2/2 and 4/4. The unpaid field
remains the induced complementary interval. No payment,
available money or timing changes. Exact membership distinguishes
a restored singleton from a smaller but still ambiguous set.
A rule singleton, a first payee, a terminal set and a joint
identity (all three) are separate outcomes. Full-class and
candidate-rule-set parity are tracked separately.

| Mask 119, known grant, no quote, 2/2 | First identified | Terminal set identified | Joint identified | Exact paid-and-close pair identified |
| --- | ---: | ---: | ---: | ---: |
| Neither additional field | 987 | 1,018 | 642 | 1,171 |
| Occurrence bit | 1,023 | 1,054 | 678 | 1,207 |
| Unnamed count | 1,036 | 1,071 | 687 | 1,272 |
| Exact amounts, no additional field | 1,036 | 1,071 | 687 | 1,296 |

The count recovers *both recipient candidate sets* at the
same-field exact-amount comparator in this row of the study,
not just the singleton counts. It still leaves 24 paid/close
pairs ambiguous. The 4/4 control with the same grant, mask and
quote condition has the same result. With grant hidden and
exact D at mask 119 using 4/4, count adds 124 first-payee and
124 terminal singleton identities over the bit. It still
leaves 126 fewer singleton identities for each than the
same-fields exact-amount report. These counts are held rows,
not estimates of prevalence or optimal disclosure cost.

## Literal witnesses

- **Zero versus positive:** With two-unit buckets, a dry binary
  history and a one-unit-grant history paying A can share the
  report. The false occurrence bit gives no recipient; the
  true bit excludes that dry alternative. It does not disclose
  an identity itself.
- **Positive versus positive, strongest ledger:** Grant seven,
  binary skip BCDA pays seven total to ABC, first B. Duplicate
  skip ACBD pays six total to AC, first A. Both reports have
  positive occurrence, three matching earlier balances and
  matching visible flags, with paid in [6,8) and close in
  [0,2). Revealing count three excludes the count-two rival and
  identifies ABC in the worked report. This is not a dry-vs-paid
  recovery.
- **Count adds information even with exact cash amounts:** At mask
  3 and without a menu quote, distinct-collision skip BDAC and
  duplicate skip ADCB both pay six, close at one and report the
  same first two closes (5,5). Their counts are three vs two and
  their first payees B vs A. The named identities are not disclosed
  by the count itself.
- **Same positive count, even with exact prices and amounts:** In
  the duplicate menu with grant seven, skip ABCD and BACD both
  pay two claims with total four and close at three. The first
  payee can still be A or B. Count, exact prices and exact total
  cannot reveal the ordering of two equal-price payments.

## Verification and limits

Independent literal replay matched every physical history and all
**360** partitions. All 90 CP252 no-new-field cases match exact
profile digests and their held membership bits. Sixteen focused
Python and eight Lean 4.19 checks passed. Lean proves an
occurrence bit is derived from count, a zero sum of a list of
positive charges implies no claims, and small non-identification
examples. It does not prove the numerical recovery counts.

The strongest objection is that the observer has a closed menu
and report family, all actual charges are positive, and the count
is exact and deduplicated. A real record with zero-dollar claims,
reversals or duplicate posting does not have the same accounting
or identification guarantee. The result is a finite model
comparison, not a measured reporting cost or a privacy standard.
No empirical evidence, new motive or strategic claim is added.
