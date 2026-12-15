# CP287: partway subtraction does not recover the conditioned gain

**Question.** Can a little subtraction of the best activation available
under each compatible priority report obtain the lower worst alternate
loss CP286 observed at full subtraction, without its individual losses?
No on the registered roster. Under the conditioned basis, every amount
strictly below full subtraction picks exactly the same plans as no
subtraction. Under the raw basis, even an arbitrarily small positive
amount can make the alternate score worse.

## Fixed comparison and exact arrangement

Use CP286's 30 ordered scopes, 640 stock cases, 2,128 demand fibers,
8,512 rows, and true-plus-each-single-flip reports. The raw and
conditioned optimizer rosters, actual activation proxy, compatible
two-mark repairs, alternate scores and cross-aware benchmark remain
fixed. For each given tied plan, take its highest score across repairs.
The score is its activation for that repair minus a weight times the
minimum activation among all given tied plans for the same repair.
Minimize that maximum; choose the smallest numeric mask only after
finding the complete minimizing set. Neither the alternate score nor
the true mark enters the selector.

Deduplicate coincident affine lines to generate every distinct
intersection. Evaluate both endpoints, every isolated interior
intersection, and one exact rational representative in each open cell.
Order does not vary inside a cell because no two distinct nonparallel
affine lines cross there. The second evaluator independently indexes
each literal two-mark mask and reports at Hamming distance at most
one, builds its own arrangement with fractions and compares complete
minimizer membership at every representative.

All 425,600 report-by-basis rankings (212,800 underlying reports)
matched the CP286 full endpoint sets and independent evaluator on
1,276,800 strata. Minimum activation across repairs differed by
at most one unit for each roster and report; there were **zero strict
interior intersections**, so there is exactly one common open cell
`(0,1)`. The representative `1/2` is not a fitted choice. Constant
floors and identical repair-cost vectors preserved the complete sets.
Exact unflipped reports, nominal and +1 offsets did not change.
No registered stratum was omitted.

## Endpoint effects (51,072 flips per row)

Changes below are transition counts, not field frequencies. The
ordinary sum gives each enumerated flip the same weight solely to
describe this finite roster.

| Cap/basis | Full sets changed, 0 to open | Picks changed, 0 to open | Full sets changed, open to 1 | Picks changed, open to 1 | Alternate loss: better/worse, open to 1 |
| --- | ---: | ---: | ---: | ---: | ---: |
| −2 raw | 644 | 116 | 5,568 | 4,496 | 0 / 0 |
| −2 conditioned | 0 | 0 | 17,464 | 15,424 | 3,744 / 10,072 |
| −1 raw | 0 | 0 | 408 | 304 | 0 / 0 |
| −1 conditioned | 0 | 0 | 1,672 | 1,544 | 200 / 1,168 |

Every 0-to-open change removes a zero-endpoint tie. For 528 of those
644 rows the selected mask stays fixed; in all other 116 cases alternate
loss rises immediately for every positive weight (infimum zero but
not attained at zero), and stays raised under full subtraction. No
interior improvement over zero was attainable. All 25,112 open-to-one
set changes add full-subtraction endpoint ties, with 3,344 changing
only membership, not selection. The resulting picks at weight 1 change
many alternate scores even though no line crosses in the interior.

For −2 conditioned, the worst reported loss remains 17 at every weight
below one, then falls to 11; 1,144 of 2,128 individual fibers have a
lower worst report loss and none rises at one. Summed alternate loss
instead rises from 54,904 to 56,672. For −1 conditioned, the worst falls
from 9 to 7, and the sum rises from 4,868 to 7,252. For −2 raw, the
interior sum rises from 1,508 to 1,624 without reducing the maximum
of one. No interior weight trades off these full-subtraction outcomes
on this exact roster.

## Hand-checkable evidence

The −2 conditioned witness with report mask 524801 has repairs
(513, 524289, 524800) and floors (13, 13, 14). Plan 1243742 has
activation vector (14, 13, 14), hence worst adjusted score
`14−13λ` on [0,1]. Plan 719454 has (14, 14, 15), hence
`15−14λ` on that interval. Their difference is `1−λ`. They
tie only at one, where 719454 joins the full set and wins the
numeric tiebreaker. In the complete ranked roster the alternate
loss drops from 9 to 1 on this report at one only. With report
515 in that same row, the full-subtraction tie instead raises
alternate loss from 0 to 1.

The −2 raw report 1049120 has floors (13, 14, 14). At zero,
both (14,14,14) and (13,14,14) have maximum 14 and numeric mask
4913247 wins. With every positive weight the latter vector's
maximum is `14−14λ` rather than the former's `14−13λ`;
the new numeric winner 5912671 has alternate loss 1 rather than 0.

## What is proved and what is not

Lean 4.19.0 checks eight generic declarations, including endpoint
identities and an invariant strict lexicographic order between
integer affine scores for open rational weights and slope
difference at most one. Equal intercepts are ordered by opposite
floor, and different integer intercepts retain their strict order.
The proof is about two affine lines under stated hypotheses; it
does not formalize the executable roster, alternate loss, or data.
The full membership, picks, and counts are independent exact finite
computation under the pinned assumptions, not Lean theorems.

**Strongest objection.** The one-unit span is driven by the two-mark
report model, unit mark weights and fixed rosters, not an observed
property of real institutions. With just two repairs and eligible
cost vectors (0,3) and (2,2), the same-repair minima are (0,2);
the scores are `max(0,3−2λ)` and 2, and the optimizer really
switches at 1/2 with an isolated tie. There is no universal
no-interior-change claim. Neither equal counting of synthetic
errors nor the alternate scoring proxy identifies real probabilities,
welfare, revenues, cooperation, or a test of Land's historical thesis.
No empirical evidence or novelty claim is added.

Reproduce with the [registered inputs](../configs/partial-floor.json)
and [complete archive](../studies/archives/competition-purpose-cp287-partial-floor.zip);
[validation](validation.md) and [next stress test](../prompts/287-next-research-step.md).
