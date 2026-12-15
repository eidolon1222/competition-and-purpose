# CP295: spend the same budget on different reports

CP294 found that tighter bounds on individual reports did not narrow
the final audit. Here the audit can inspect one, three, or five
additional reports, each revealing both schedules' alternate losses.
Does it help to inspect the largest possible loss first?

## What the two policies knew

Both start with every baseline loss, the resulting two known baseline
maxima, the same five-report panel, and the same CP294 sharp-three
new-weight caps. The panel contains report 0 and four more ranked by
the larger baseline loss across the two schedules, breaking ties by
index. One policy fills from the lowest unused index. The other ranks
unused indices by the larger cap across schedules, also breaking ties
by index. Both rankings are frozen before either policy sees any extra
new-weight losses. A census is a validation control, never a selector.
The separate exact-report-only control uses CP294's no-screen
information level (only index zero and support-wide loss bound).
At zero weight the comparison is known to be zero by identity; slots
at that weight are budget accounting, not repeat observations.

For each schedule the sampled maximum is a lower bound. The larger
of that maximum and all omitted caps is an upper bound. With known
baseline maxima, subtract the two new-weight max intervals and the
known baseline difference. Additional exact disclosures can only
narrow the box for a nested panel. Equal-size panels need not be
nested, so neither order is guaranteed to win.

The strongest objection is that the caps already require modeled
eligible plans, their alternate losses, and compatible repairs.
Matching disclosures does not price this information for a real
auditor. Cap construction is counted separately and reused across
weights. The comparison gives both policies the caps, but only one
uses them for ordering. The two-schedule box need not be jointly
attainable; none of the observed frequencies calibrate a real market.
The inherited alternate-loss envelopes are computed with modeled
ground-truth stock and marks. Treat them as supplied side information:
the order does not receive the true repair or undisclosed optimizer
directly, but this design does not establish a blinded way to construct
those inputs from a field report, or even that the inputs conceal
ground truth.

## Exact finite results

Among the 51,072 positive-weight pairs, the five-report baseline left
10,272 undecided. The table counts pairs whose interval narrowed or
became a certified exact zero relative to that baseline. All gains
were in the conditioned basis; raw pairs were already resolved.

| Extra reports per policy | Index: narrower / newly zero | Largest cap: narrower / newly zero | Largest cap strictly better than index |
| ---: | ---: | ---: | ---: |
| 1 | 32 / 0 | 120 / 64 | 88 |
| 3 | 32 / 0 | 200 / 168 | 168 |
| 5 | 32 / 0 | 456 / 376 | 424 |

Largest-cap intervals never widened relative to the index policy in
this roster, but this is not a theorem about equal budgets. At five
extra reports, its lower endpoint was higher in 360 pairs and its
upper endpoint lower in 224 (some pairs improved at both ends);
9,896 remained undecided. Each policy still missed all maximizers of
at least one schedule in 96 comparisons at each tested budget. Neither
certified any of the census's 624 negative or 460 positive effects.
The remainder of the 51,072 full-census comparisons were zero.
The exact- and no-extra controls reproduce CP294, including its
16,464 undecided exact-report-only comparisons.

The cap ledger counts 3,891,268 plain preprocessing cells shared
across schedules, 2,885,568 weighted reference cells, and 15,082,968
candidate gross cells shared across weights for constructing
3,192,000 report caps. These are counts of modeled operations, not
elapsed time or physical observations. At budget five each policy
buys 255,360 additional reports (510,720 schedule slots) over
positive weights, or 319,200 reports (638,400 slots) including the
nominal zero-weight arms. Each budget is a separate comparison.

## Worked case and failure

In conditioned odd versus even at weight 1/4, with true mask
1,049,088 and removal 512, the baseline maxima are 9 and 1.
The initial new-weight intervals are odd [9,9] and even [1,9],
so the paired shift is in [−8,0]. Index priority sees report 2
(loss pair 0,1), leaving the interval unchanged. Largest-cap
priority spends the same single observation on report 21 (loss
pair 1,1), removing the remaining even cap of 9 and certifying
[0,0]. Neither policy needed to observe the new optimizer directly
to select the extra report.

It can still miss a consequential report. In the first missed-peak
case (conditioned odd versus even, weight 1/4, true mask 16,896
and removal 512), both policies select report 1. Its two caps were 9,
but both revealed losses are 0. Only reports 15 and 21 attain the
even maximum of 1; neither was selected. Both boxes stay [−8,1]
despite a census shift of zero.

## Verification

The full run checked 2,128 distinct fibers, 638,400 rank calls,
3,192,000 cap decisions, 63,840 pairs and 383,040 budget-policy
decisions. An independently written literal oracle checked panel
selection and Cartesian corners on 1,440 fixed-sample pairs
(8,640 budget-policy intervals), using the inherited baseline
and cap vectors as inputs, not independently re-estimating them.
Eight Python controls include a constructed case where index wins.
Eight Lean 4.19.0 declarations verify generic soundness and nested
containment, plus an equal-budget non-nesting witness on report
caps. They do not prove the observed policy ranking. Reproduce
from the repository root with `python studies/verify.py python
--archive-shard latest-observe` and `python studies/verify.py lean`.

[Registration](../configs/frozen-disclosure.json) ·
[Archive](../studies/archives/competition-purpose-cp295-frozen-disclosure.zip) ·
[Validation](validation.md) · [Next run](../prompts/295-next-research-step.md).
