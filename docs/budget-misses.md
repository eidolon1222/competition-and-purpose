# CP306: when is a sparse-library miss unavoidable?

[CP305](structure-transfer.md) measured how often an inherited library
retained every attainable report–interval pair. CP306 asks what it
would take to repair the misses: a different choice of positions at
the same budget, or more positions?

## Exact definition

Every eligible position emits one exact row (report, lower endpoint,
upper endpoint). Write m for the number of distinct rows from all
eleven named placements. Any covering set needs at least m
positions, since one position cannot emit two different rows. Pick
one available position per row to reach m. With all positions
eligible, add unused positions if an exact budget k needs padding.
Thus a joint miss is **budget-infeasible** if m exceeds k, and
**avoidable with hindsight** otherwise. This labels a failure, not a
deployable rule for finding the missing row.

[Registration](../configs/budget-misses.json) freezes the same CP305
census, omission folds, and three libraries per budget. No model or
library was refit. It also freezes the audit design and metrics.

If distinct rows have multiplicities m₁, m₂, … across offsets, the
number of exact-k covers is the coefficient of zᵏ in
∏((1+z)ᵐⁱ − 1). Each factor enumerates nonempty choices of positions
emitting one row; multiplication counts each joint subset once.

## Complete selector-history census

The infeasible counts apply equally to all three named libraries;
they are not attributed to the library. Every other joint miss is
avoidable at that budget.

| Held-out fold | Budget | Selector-histories | Infeasible (all) | Avoidable: CP305 fit / spacing / CP304 frozen |
| --- | ---: | ---: | ---: | ---: |
| Paired | 4 | 22,320 | 484 | 32 / 9,460 / 28 |
| Paired | 5 | 22,320 | 10 | 250 / 9,578 / 242 |
| Separate | 4 | 23,764 | 598 | 52 / 9,846 / 52 |
| Separate | 5 | 23,764 | 18 | 306 / 9,802 / 304 |

At four positions, **1,082 of 1,166** misses by the CP305
libraries were impossible at that budget; **84** were avoidable.
At five, **28 of 584** were impossible and **556** were avoidable.
The decomposition shifts sharply with budget even though total
misses fall. The CP305 four- and five-position libraries are not
nested, so those aggregates do not identify per-history improvements
from adding one particular position. Both selectors are counted, so
these are not independent cases.

The separate fold has 580 histories one row beyond its four-position
budget; the paired fold has 474. With five positions, only six- and
seven-row histories are infeasible. Conditioned on feasibility,
the CP305 fit retains full joint support in 21,804/21,836 (paired)
and 23,114/23,166 (separate) at four positions, versus
22,060/22,310 and 23,440/23,746 at five. The feasible denominator
changes, and the compared libraries are not nested.

**Worked avoidable miss.** In a paired screen history after
prefix [3,5,7,13], there are exactly four rows: reports 15 and 21
can each carry [-8,2] or [-8,0]. The fitted four offsets
[0,15,18,24] retain both report labels and all their flagged hulls,
but not (21,-8,0). Offsets [0,1,2,18] recover all four rows at
the same four-position budget. In the first audited paired
four-slot infeasible witness there are five distinct joint rows.
No four-position substitution can retain them all. Projection and
flagged hulls have different requirements; do not apply the joint
cover cardinality to either summary.

## Independent checks and limits

Each of all twelve preregistered strata (structure × raw/conditioned
× inherited order policy) has two salt-selected keys and 16 audited
selector-histories; keys may recur across strata. The sample covers
28 exact tags rather than CP305's one. Literal counting of all
152,064 four- and five-slot subsets agreed with the coefficient,
budget feasibility and fixed-library joint classifications.
At four positions the sample included 2 paired plus 6 separate
infeasible cases; at five it included two avoidable separate
misses by the fit, with no infeasible case. This is coverage of
known-case variation, not a random population estimate. The full
census, not sample proportions, gives the table above.

Lean proves the minimum length of an exact joint cover given a
deduplicated row roster, constructs distinct positions realizing it,
and shows coverage persists when supplied additional positions.
The proof of padding is conditional on those positions being
available. Neither Lean nor the independent literal audit verifies
real-world certificate accuracy, a cheap method for identifying the
missing row, or empirical outcomes. The strongest objection is that
hindsight has access to the full row roster; an actual decision
maker does not. This is a finite accounting identity and synthetic
census, not evidence about real institutions or competitive markets.

    python3 studies/verify.py python --archive-shard latest-transfer

[Executable archive](../studies/archives/competition-purpose-cp306-budget-misses.zip)
