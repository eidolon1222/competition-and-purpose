# CP304: can one sparse placement library transfer across cases?

CP303 showed that a small subset chosen after seeing each history can
recover its full report–interval correspondence. Can a single fixed
library chosen on other cases recover the same information? This is
an exact model result about reporting, not an observed market result.

## Design

[Registration](../configs/sparse-library.json) freezes the eleven CP303
offsets and case-key split before the main replay. The full inherited
case key assigns related histories, both evidence tiers and both
selectors to one side. This yields **96 training and 32 held-out case
keys**, not thousands of independent cases. There are 23,042 distinct
histories: 34,564 training and 11,520 held-out selector-histories.
Each selector-history has equal weight; a key with more histories can
carry more weight. “Held-out” refers to the split and is distinct
from the “held” selector, which uses the inherited original rule.

For budgets 3, 4 and 5, assess every positional subset (957 total).
Select the subset recovering the greatest number of complete training
joint views and break ties lexicographically by sorted positions. All
three training maxima were unique. Both policies use the same budget.
The untrained comparator spans 0 to 24 and snaps each evenly spaced
target to the closest family offset. Fitted libraries have no endpoint
requirement. Neither policy can create new report–interval pairs.

## Exact results

All counts are selector-histories. The three views require complete
preservation: **choices** (possible reports), **joint** (attainable
report–interval pairs), and **hull** (each report's two extremes and
whether the extreme-spanning interval is itself attained).

| Budget | Fitted offsets | Spaced offsets | Train joint (fit / spaced) out of 34,564 | Held-out joint (fit / spaced) out of 11,520 | Held-out joint wins / losses / ties |
| --- | --- | --- | ---: | ---: | ---: |
| 3 | 0, 15, 24 | 0, 12, 24 | 19,396 / 228 | 6,196 / 92 | 6,104 / 0 / 5,416 |
| 4 | 12, 15, 18, 21 | 0, 9, 15, 24 | 33,750 / 19,468 | 11,172 / 6,228 | 4,944 / 0 / 6,576 |
| 5 | 1, 6, 12, 15, 21 | 0, 6, 12, 18, 24 | 34,210 / 20,088 | 11,300 / 6,588 | 4,722 / 10 / 6,788 |

| Budget | Held-out choices (fit / spaced) | Held-out hull (fit / spaced) |
| --- | ---: | ---: |
| 3 | 6,202 / 102 | 6,198 / 96 |
| 4 | 11,194 / 6,234 | 11,180 / 6,230 |
| 5 | 11,318 / 6,608 | 11,316 / 6,602 |

Every tested sparse arm preserved the available *set of certificate
classes* for its own full family here, despite joint and sometimes
width-range losses. The fitted libraries are not nested. The five-slot
library's higher recovery count does not establish per-history
dominance over the four-slot library or its five-slot comparator.

**Worked loss.** In a held-out conditioned screen history after
prefix [21, 2], report 4 can carry either [-2, 2] or [-2, 0].
The fitted five slots include offset 21 (the former interval), but no
offset among 3, 9 and 24 (the latter interval). The evenly spaced five
include 0 and 24, retaining both. The fitted set preserves every report
and the entire flagged-hull view while missing the single attainable
row (4, -2, 0). Both preserve the set of certificate classes. There
were ten comparator-only joint successes in total, without assuming
all ten share this mechanism.

## Verification and limits

The executable study and exact report are in the
[CP304 archive](../studies/archives/competition-purpose-cp304-sparse-library.zip).
The bit-mask objective and an independently written literal set-based
objective agreed across all 957 training candidates after exact
collapse to 58 weighted ordered equality patterns. The archive reruns
the entire pinned CP303 replay and byte-compares its report. An
additional post-result regression reconstructs both policy views for
all seven recorded held-out witnesses using the independent set-based
view checker.

**Empty preregistered audit stratum.** All 1,440 inherited CP303
hindsight/literal-audit selector-histories fell in training. The
preregistered held-out intersection was empty. There is therefore no
held-out hindsight estimate or broad independent literal validation of
the held-out scores. The seven checked witnesses do not fill that
gap. The split was not redrawn.

Lean 4 checks exact row coverage under inclusion, monotonicity of the
count under pointwise success inclusion, and a finite counterexample
where a strict training winner loses on holdout. Training dominance
requires the stated optimality premise; Lean does not prove that the
Python enumerator selected the reported offsets or that the synthetic
result transfers. The strongest objection is that separated keys share
structural rules and the gains compare with one fixed spacing rule.
Joint-view fidelity does not validate the accuracy or social value of
the underlying simulated certificate. No new empirical observations
or literature novelty claim.

Run the exact placement replay from the repo root:

    python3 studies/verify.py python --archive-shard latest-placement

It includes CP302–304 under the existing per-replay and workflow caps.
