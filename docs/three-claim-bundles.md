# CP231: two smaller claims can beat the highest-ranked claim

[CP230](matched-cash-payment-order.md) held funds fixed while changing a
two-claim queue. CP231 tests a distinct question with three claims: does
sorting by each claim's own score find the best combined score among sets
of claims that can actually be paid?

**Worked example.** With 70 units, A costs 70 and ranks first at score 13.
B and C each cost 35 and score 9. Paying A leaves nothing for the others.
Paying B and C costs the same 70 and scores 18. The combined improvement
comes with a tradeoff: material falls from 12 to 10, and purpose rises from
1 to 8. Both debit orders for B and C reach the same paid set.

## Exact synthetic comparison

In four menus and six cash paths, the same fully disclosed claims, costs,
signals, and deadline are available to each comparison. The ranked rules
use arrival, declared urgency, or decreasing material-plus-purpose score
with ties resolved by arrival. Each tries all three requests, even if a
previous one failed. All claims in a proposed bundle must fit using only
admitted funds. No policy borrows, defers, or invokes later cash.

The finite benchmark computes the best unweighted sum of the two stipulated
components over all eight subsets in each of 24 menu/cash settings. It
keeps the empty set and infeasible rows; all 114 feasible subsets were paid
through the inherited ledger in every within-bundle order (158 replays).
An omitted claim is not recorded as attempted or rejected by the benchmark.

| Ranked rule | Strictly lower combined score than the bundle | Equal score | Largest gap |
| --- | ---: | ---: | ---: |
| Arrival | 34 | 110 | 12 |
| Urgency | 18 | 126 | 5 |
| Score | 18 | 126 | 5 |

Each row covers 144 matched settings including all six arrival orders.
There are seven menu/cash settings with tied best bundles. For example,
in the tie menu at 70, A and BC both score 18, but material/purpose are
16/2 and 9/9. The archive keeps both; the benchmark does not pick one.
In every strict urgency or score gap, all maximizing bundles lower material
compared with that ranked result. Fully funded controls pay all three.
Early and same-day credit with identical admitted funds produce the same
settlement. Late cash changes the retrospective balance, not the deadline
decision. Counts describe only the registered grid, not a population.

## Verification and limits

Independent literal enumeration matches 192 subset rows, 158 feasible
bundle-order replays, and 432 ranked evaluations with 1,656 ledger events.
Fourteen Python tests and ten audited Lean 4.19.0 declarations check scoped
conservation, funding bounds and the finite strict/tie arithmetic. Lean does
not verify equivalence to the Python implementation, the values, or any
empirical mechanism.

The exact benchmark sees the same data but may omit an otherwise payable
claim, unlike a queue that tries each claim. Its advantage here is the
ability to choose the subset under a fixed objective, not privileged
information or a claim that the policy is implementable under real payment
obligations. Funding rules, values, urgency and simultaneity are assumptions.
No new empirical evidence or game changes; the public fixture is unchanged.

[Registration](../configs/three-claim-bundles.json) ·
[Offline source, Lean and exact report](../studies/archives/competition-purpose-cp231-three-claim-bundles.zip) ·
[Next study](../prompts/231-next-research-step.md)
