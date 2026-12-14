# CP267: One transfer indicator recovers the full worst-case saving

[CP266](fixed-transfer-portfolio.md) found that a common portfolio
under paired omissions needs 16 menus if chosen before a transfer
is known, but never more than 15 if chosen after it is known.
Which information is enough to get the smaller guarantee?

**Design.** Keep the same 24 menus, 36 arms, five distinct raw
clause families, two omission formulations and 64 latent transfers.
For each of 64 fixed observation masks, a planner learns the
membership of the selected max-six labels in the transfer,
and nothing directly about any other label. The available menus
are identical. One conditional portfolio must work for all
transfers compatible with the observed value. Its smallest size
is the exact minimum hitting the union of their raw clauses.
Worst capacity is the largest of those conditional minima.

| Raw input family | Separate: none → full | Paired: none → full | Smallest sufficient paired disclosure |
| --- | ---: | ---: | --- |
| Common union, 19 masks | 15 → 15 | **16 → 15** | `[1,3,5,6]` |
| Weak no-quote base or max, 18 | 15 → 15 | **16 → 15** | `[1,3,5,6]` |
| Strong no-quote, 16 | 13 → 13 | **14 → 13** | `[1,3,5,6]` |
| Weak no-quote full list, 15 | 13 → 13 | **14 → 13** | `[1,3,5,6]` |
| Exact-D tier, 4 | 4 → 4 | 4 → 4 | None |

For the first four paired families, the 32 masks that include
this indicator are exactly the ones that attain the fully
observed worst size. The other 32 expose varying amounts of
information but never save that menu in the worst case.
For all separate families and the exact-D pair, observing
nothing already attains the full-observation capacity.

## Worked case and a negative result

For the common paired family, disclosing only whether
`[1,3,5,6]` moves gives two signals. Both conditional minima
are 15, with two optimal portfolios when it doesn't move and
three when it does. The first minimum for the no-move signal,
mask 1768031 in the fixed menu order, lacks `[3,3,4,5]`.
Transfer 34 (move `[1,3,5,6]` and `[3,3,3,6]`) requires that
menu in a singleton clause. Hiding the indicator merges the
two signal groups; their union needs 16. This is not a claim
that every 15-menu portfolio fails transfer 34.

Knowing only whether `[2,3,4,6]` moves changes the set of cheapest
choices, not the common paired worst size. At no transfer of
that label, there are four size-16 ties, versus two before any
disclosure. In the first four separate families, each of the
192 one-bit edges leaves the overall guarantee fixed; in each
family 64 edges make some conditional minimum smaller and
32 more edges enlarge a same-size tie set. The exact-D control
has no such changes. In each nontrivial paired family, 32 of
192 edges strictly lower worst capacity; 32 other edges lower
at least one conditional minimum without improving worst capacity
and 64 more enlarge a same-size tie set without doing either.
The remaining edges have no such size or minimum-tie change.

## Verification and limits

Both methods matched all raw clause memberships, minima and
complete ties across 7,290 fibers (217 distinct raw clause
unions), including both CP266 endpoints in all ten cases.
The independent method rebuilt raw clauses from CP265 and
enumerated size layers; maximum 2,517 candidates per union.
The primary search used at most 49 nodes. All 1,920 one-bit
cover edges passed the refinement checks. Sixteen focused
Python tests and eight Lean 4.19.0 declarations verify exact
replay and general information-refinement implications.
Lean proves coarser feasible plans stay feasible when reused
under finer information, and proves the no- and full-information
endpoint reductions; it does not prove the search code correct.

This is conditional feasibility under a synthetic grid,
not a real disclosure, behavioral, privacy, cost or welfare
finding about institutions or Land's thesis. The strongest
assumption is free, truthful disclosure in time to change
plans and no cost to hold or switch them. A smaller conditional
active portfolio may still require an equally large physical
reserve to implement both choices.

Reproduce with Python 3 and Lean 4.19.0:
`python3 studies/verify.py manifest`,
`python3 studies/verify.py python --archive-shard latest`, and
`python3 studies/verify.py lean`.
See [registration](../configs/partial-transfer-disclosure.json),
[replay archive](../studies/archives/competition-purpose-cp267-partial-transfer-disclosure.zip),
and [continuation](../prompts/267-next-research-step.md).
