# CP243: What changes when the second failed claim stops payment?

Hold the same menus, priorities and grant paths as
[CP242](mixed-report-field-budgets.md). The 432 skip ledgers and
432 first-stop ledgers are unchanged. Add 432 matched day-two
paths that skip the first unaffordable attempt and stop after the
second, counting failures cumulatively even when a payment occurs
between them. Keep the original dry first day and reset the failure
counter on day two. A failed attempt is not an unattempted slot.

## Fixed-priority physical outcomes

| Relationship between the three outcomes | Matching priorities |
|---|---:|
| All three equal | 272 |
| Second-stop equals skip only | 102 |
| Second-stop equals first-stop only | 52 |
| All three strictly ordered by total paid | 6 |

An outcome here is the tuple of total paid, closing cash, terminal
names and first payee, not the attempt history. For a fixed priority,
first-stop to second-stop increased total paid on 108 traces;
second-stop to skip increased it on 58. The largest extra payments
were 7 and 3 units respectively. On day two, skip paid 706 and
failed 1,022 attempts; first-stop paid 494, failed 360 and did not
attempt 874 slots; second-stop paid 644, failed 672 and did not
attempt 412. These counts describe the finite grid, not frequencies
of real failures.

For example, with 3 units and order C, A, D, B costing 4, 1, 8, 2:
first-stop pays nothing. Second-stop fails C, pays A, fails D and
does not attempt affordable B; it pays 1 and closes with 2. Skip
also pays B and spends all 3. Paying A does not reset the failure
counter. Fully funded and dry outcomes may match across policies
even though dry attempt histories differ.

## What the report can identify with three candidate rules

All masks include the two daily cutoffs. B fields show padded
post-position cash; F fields show actual attempts. Both the known
stratum and visibility pattern are fixed, but rule and priority
are unknown. The fourth balance duplicates the daily closing cash.

| Optional fields | Classes | Rule | First payee | Terminal set | Joint | Old rule identities lost |
|---|---:|---:|---:|---:|---:|---:|
| None | 48 | 46 | 700 | 1,074 | 28 | 112 |
| B3+F4 | 85 | 328 | 718 | 1,092 | 244 | 368 |
| B1+B2 | 143 | 98 | 1,108 | 1,148 | 82 | 216 |
| B1–B3+F4 | 237 | 392 | 1,112 | 1,148 | 312 | 356 |
| B1–B3 and all flags | 262 | 892 | 1,112 | 1,148 | 764 | 76 |

The old-rule losses are on the same 864 traces, comparing each
mask against its exact conditional two-rule target set. No mask
lost an old first-payee or terminal identification when the third
rule was admitted; joint losses were 112/250/194/314/58 in table
order. In the complete three-rule report, rule identification is
272 skip, 348 first-stop and 272 second-stop. Among these five
masks, B1+B2 preserves exactly the complete terminal-set IDs.
B1–B3+F4 also preserves exactly the first-payee IDs, but not the
rule or joint IDs or the complete candidate partition. This is
not an exhaustive field-minimality claim for the new model.

A first-stop ABCD and second-stop BACD in the duplicate-price
three-unit grant both spend 2, close with 1 and show [1,1,1] and
F4=false, yet pay a different first claim. F3=false versus true
splits them; B1–B3+F4 cannot. Even all flags leave 12, 42 and
12 different-outcome pairs between skip/first-stop,
skip/second-stop and first-stop/second-stop respectively, alongside
96, 204 and 96 same-outcome pairs. A second failure at the final
slot can leave every flag true, even when a rule would otherwise
stop future attempts. Identical report fields do not certify
allocation, rule or motivation.

## Verification and limits

Independent literal replay matched all 1,296 ledgers,
90 pooled partitions and 90 exact two-rule conditional controls.
Lean checks that the ordered paid list and total debit grow
monotonically as the permitted number of failures increases, for
fixed costs, opening cash and priority. It checks finite witnesses
for strict ordering, an intervening payment, dry status and a
last-slot failure. These proofs do not establish greater welfare,
different priority behavior or actual policy compliance. The
numbers above are exact finite Python results; no empirical
refresh, measured reporting cost or procurement claims.
[Archive](../studies/archives/competition-purpose-cp243-second-failure-stop.zip) ·
[Next step](../prompts/243-next-research-step.md).
