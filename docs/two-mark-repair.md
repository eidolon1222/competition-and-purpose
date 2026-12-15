# CP285: the two-mark consistency check did not change a pick

Knowing there should be exactly two marked labels does not say which
repair to make. On the fixed CP284 roster, minimizing the worst activation
cost across all repairs selected exactly the same plan as trusting the
noisy report. It therefore did not relieve CP284's worst clause losses.

## Fixed experiment

We froze every true stock, feasible set and optimizer envelope from CP284.
For each report, a compatible true mask has two marked bits and Hamming
distance at most one: 23 candidates after one reported mark, one after two,
and three after three. We evaluated trust-report activation, worst-repair
activation, and the lowest numeric mask. Both activation rules break any
remaining tie by numeric mask. Neither rule sees the true marked labels
or the alternate clause score when choosing. The cross-aware benchmark
sees that alternate score and is unchanged. Regret counts its basis's extra
misses above the corresponding exact minimum; it is not an economic price.

## Exact outcomes and mechanism

There are 8,512 rows, 212,800 report instances, 425,600 report-by-direction
choices for each policy, and 1,276,800 total decisions. The two activation
rules agree in **all 425,600** matched choices, including 408,576 flipped
choices and 177,280 out-of-stock flipped choices. Improvement, regression
and choice-only witness sets are empty; the negative result is plan
identity, not merely equal averages.

The fixed roster explains the parity. Its plans have 11–15 active labels.
With a one-mark report, every plan contains an unreported label that can
supply the second mark, so taking the worst adds exactly one to every
trusted cost. With three reported marks, one was the true label already
removed from stock: no plan hits all three, and a repair can always retain
both hit labels (if two were hit). The worst cost equals the trusted cost.
Two reported marks allow only the same report. These shifts are constant
within each ranking, so the final numeric key does not change.

The agreement is not a general property of two-mark repairs. With report
`1` and tied plans `1,2`, trust picks `2` and the worst-repair rule
picks `1`: their worst costs tie although the trusted costs differ.
With report `7` and plans `7,11`, trust picks `11` and worst-repair
picks `7`. Neither synthetic test claims these rosters occurred upstream.

At offset −2 conditioned, both activation rules still reach regret 17.
Across 51,072 flips the sum remains 54,904 and 18,440 choices remain above
the fixed cross-aware bound. Numeric's max is 11 and sum is 67,200. Thus the
two activation rules retain a lower equal-list sum than numeric, but
not a lower worst value. No reported error probabilities weight that list.

### Worked case and ambiguity

In scope `[0,"separate",0]`, reserve `1768031`, remove `2048`,
cap 14, fiber 0, falsely adding mask `524288` changes the true report
`2560` to `526848`. Its three compatible masks are `2560`, `524800`,
and `526336`; they yield three distinct activation vectors on the 14
conditioned optima. Yet both rules pick `1241695` (activation 14 under
either ranking), with 17 extra raw misses. The exact report picks
`1765471` with three, and the cross-aware choice `1733215` has zero.
Different repair scores do not imply different winning plans.

In the same offset and direction, 2,000 of 20,032 out-of-stock additions
collapse the three compatible masks to one score vector across the
given roster, although those reports still allow two distinct stock
projections. No flip in this finite grid identifies a unique stock
projection. The packed report keeps these ambiguity counts separate
from plan identity and regret.

## Verification and limits

The complete CP284 report and ordered hashes replay byte for byte.
Independent literal all-pair enumeration reproduces each choice, ambiguity
count, worst-case quantity and scope digest. Eight focused Python tests and
eight Lean 4.19.0 declarations check exact replay and generic reasoning
separately. Lean proves the count cases, constant-offset order invariance
and bounded cost ranking, not the roster's observed shape or any
population behavior. In real use the optimum roster and eligible set might
be unknown or wrong, and errors can multiply. This experiment assumes,
rather than measures, exactly two true marks and at most one error.

[Registration](../configs/two-mark-repair.json) ·
[reproducible archive](../studies/archives/competition-purpose-cp285-two-mark-repair.zip) ·
[next study](../prompts/285-next-research-step.md)
