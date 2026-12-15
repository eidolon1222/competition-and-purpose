# CP294: sharper floors and equal-budget report screens

**Question.** Does a tighter reference bound, or spending the same
repair-check budget on higher-loss candidates first, actually improve
the final audit?

Use the same roster, report support, schedules, five rational weights
and audit panels as [CP293](plan-screen.md). The screens only see
eligible masks, their alternate losses, the schedule and the public
observed report. The true repair, actual optimizer and unseen
outcomes are used only for validation. The ordered audit still has
all baseline losses; the other panels do not acquire that information.

## Two changes

First, retain CP293's coarse reference upper bound as a control.
For each possible repair, the smallest eligible gross **without**
the schedule bonus is a lower bound on its exact floor, since the
bonus is nonnegative. Subtract λ times that repair's lower floor
from the reference's gross and take the maximum. This upper-bounds
the reference but never exceeds the old bound. Candidate lower
bounds stay unchanged. Test the first one and three repairs at
both reference-bound strengths without changing rank ties.

Second, keep the old coarse reference and process candidates
by decreasing alternate loss, breaking ties by mask. Stop at
the first plan not refuted by the first three repairs or on
reaching the reference. Its loss caps all plans that have not
been visited, so there is no need to continue down the loss
ranking. A second viewer spends **exactly the same number** of
candidate gross cells on a fixed repair-major, mask-minor sweep.
It knows the budget, not the frontier's scores or refutations.
Both leave all plans not strictly refuted in contention. In
particular, unfinished testing cannot lower a bound by fiat.

The strongest objection is that both policies already know the
alternate loss of every eligible plan. The sharper reference also
prices a plain plan × repair table plus a reference gross sequence.
Count this separately from weighted candidate cells and reuse
that plain preprocessing across schedules. The worklist comparison
matches realized gross cells within each report, schedule and
weight, excludes shared reference cells, and gives no cross-weight
caching credit. These are operation counts, not runtime savings.
Intervals are conservative boxes (not physically attainable
completions), and there is no new empirical or textual evidence.

## Finite results

The sharper upper bound was strictly lower in 1,689,584 of
3,192,000 schedule/report/weight decisions, but at depth three
reduced the report loss cap beyond the coarse control in only
504 decisions, all conditioned (312 at depth one). The raw basis
provided zero extra cap reductions. This used 3,891,268 plain
preprocessing cells shared across schedules and 2,885,568 weighted
reference cells reused across weights.

The frontier and sweep each spent 2,970,544 candidate repair
cells across the full grid plus their same shared reference work.
The frontier gave a lower report cap in 60,088 decisions, all
conditioned, and the sweep never gave a lower cap on this roster.
They tied on 3,131,912 decisions; 2,846,912 ties used less than
the full candidate budget. In the raw basis, reaching the reference
first left both policies with zero candidate queries. The frontier
reached the complete coarse depth-three cap with early stopping;
its lower cap than the sweep was a local result only.

**No tested policy narrowed any final interval.** All seven
screen/control arms give each partial audit panel the same widths
and sign classifications as unscreened CP293. For example, at
positive weights the baseline-ordered audit still leaves 10,272
of 51,072 comparisons undecided, and it certifies none of the
1,084 nonzero shifts revealed by the full census. The ordering
benefit is in what can be ruled out about one report, not in what
the final audit can distinguish.

## Worked case

For conditioned odd scheduling at report 21 in scope `(0,separate,0)`,
true mask 513 and removal 1, the frontier and sweep each spend
three candidate cells at λ = 0. The frontier removes the
high-loss candidate and gives a cap of 1; the sweep leaves the
cap at 9. This local gain does not narrow the final comparison
interval. At zero weight, the paired worst-loss shift is already
exactly zero by identity; at positive weights, the complete
replay still finds no interval gains. A separate positive-weight
example is report 10 at λ = 1/2, conditioned odd schedule, true
mask 1,049,088 and removal 512: the sharper reference upper
bound drops from 17 to 16 in scaled units, lowering its
depth-three cap from 9 to 1 without improving the final audit.

## Verification

The full model checked 638,400 rank occurrences and all 3,192,000
grid decisions for retention of every tied optimizer. All
63,840 paired comparisons match the coarse CP293 controls.
A separate literal oracle checked 72,000 predetermined decisions,
and eight Python controls cover budgets, ties, unknown candidates,
and controls. Eight Lean 4.19.0 declarations verify conditional
bounds and fail-closed retention, not the finite incidences.
The exact archive can be replayed via `python studies/verify.py
python --archive-shard latest-screen` and `python studies/verify.py
lean` from the repository root.

[Registration](../configs/floor-frontier.json) ·
[Archive](../studies/archives/competition-purpose-cp294-floor-frontier.zip) ·
[Validation](validation.md) · [Next run](../prompts/294-next-research-step.md).
