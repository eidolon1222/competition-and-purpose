# CP293: screening plans before auditing every repair

**Question.** Can a smaller repair-by-plan calculation tighten a
worst-loss audit without accidentally discarding a plan the full
model would choose?

## Design

Keep the same two feasibility bases, 2,128 demand fibers per basis,
25 reports per fiber, three complementary schedule pairs, and five
exact weights used in [CP292](sparse-audit.md). Plans are ranked by
minimizing their worst adjusted gross. For repair r, adjusted gross
is a plan's gross less λ times the least gross of any eligible plan
on r. The loss being audited is the inherited **alternate loss** of
the chosen plan, not this ranking objective.

The screen selects the feasible reference with smallest mass,
breaking ties by numeric mask. No actual chooser, new loss or true
repair is available to it. Its maximum gross is computed from the
reported mask and whether a repair adds, drops, or changes no mark;
subtract λ times the minimum mass to upper-bound its objective.
To lower-bound each candidate, compute its gross on the first one
or three sorted feasible repair masks, subtracting λ times the
reference's gross on those repairs. The actual floor cannot exceed
the reference's gross. Drop a candidate only if its lower bound is
strictly greater than the reference's upper bound. This preserves
ties and the reference. For each omitted report, use the largest
alternate loss among retained candidates as its cap. Screened and
unscreened intervals share the same inspected reports.

The strongest objection is that the screen assumes access to all
eligible masks and all alternate losses. Count gross cells across
all reports for each schedule and reuse them over λ. The closed-form
reference operations, full baseline data in baseline-informed arms,
and independent full-ranking validation are separate from that
meter. This is not a wall-clock, total resource, or data-acquisition
cost comparison. The box used to bound the shift ignores cross-arm
and cross-endpoint dependence; its extremes are not necessarily
attainable outcomes. No empirical or textual evidence about Land
is added.

The four partial panels are unchanged: exact report, fixed five,
fixed five with known baseline maxima, and baseline-ordered five.
Baseline ordering sees all baseline losses but not the new outcomes.
The full census verifies every matching interval and optimizer.

## Exact finite results: local gains did not change any audit interval

Of 1,596,000 schedule/report/weight decisions on the conditioned
basis, the one-repair screen tightened 6,928 report caps and the
three-repair screen tightened 60,088. On the raw basis, the screens
removed at least one plan in 26,816 and 88,268 decisions, respectively,
but tightened **zero** report caps. Every minimizing plan in every
tied set survived both screens.

| Repair cells counted | Raw | Conditioned | Total |
| --- | ---: | ---: | ---: |
| One-repair screen | 2,123,400 | 3,042,000 | 5,165,400 |
| Three-repair screen | 6,200,328 | 8,882,640 | 15,082,968 |
| Full plan × repair census | 9,597,768 | 13,749,840 | 23,347,608 |

The two screens use about 22% and 65% of the census gross cells
respectively, plus 638,400 closed-form reference operations per
screen. This is a fixed-support operation count, not measured savings
in total work. No interval contracted at either depth in any panel,
and no new sign or zero was certified. This holds case by case:
screened intervals were nested, yet the sums of widths were identical
to the unscreened sums for every basis/pair/weight/panel group.
There is no trade of narrower intervals for wider ones.

At positive weights the baseline-ordered audit remained undecided
in 10,272 of 51,072 comparisons, exactly as before. In the complete
census 624 shifts were negative, 460 positive and 49,988 zero.
Both screens still certify none of the 1,084 nonzero directions.
A locally tighter cap matters only if it can lower the largest
remaining cap or inspected loss involved in the interval.

## Worked case

For conditioned odd/even at λ = 1/4, scope `(0,separate,0)`, true
mask 513, stock 1,768,031 and removal 512, the baseline-ordered audit
inspects reports 0, 1, 12, 18 and 20. The three-repair screen cuts
one omitted report's cap from 9 to 1 (report 21 for A's new weight).
But omitted report 2 still has cap 9 there. The maximum upper bound
does not fall, so all three intervals remain [−8, 0]. The census
shift is zero; the sparse audit cannot certify it.

## Verification and limits

A separate literal gross calculation and exact cross-product audit
verified both screens. Every full optimizer survived across
638,400 rank occurrences and 3,192,000 grid decisions. The replay
compares 63,840 paired basis/fiber/weight cases, including zero weight,
and matches CP292's unscreened group tables. Eight focused Python
controls and eight Lean 4.19.0 declarations verify distinct pieces:
strict elimination, tie retention, nesting, and lifting a per-report
cap to a maximum. Lean does not prove the observed frequencies.
The initialized cloud replay timed out with the original Fraction
implementation; exact cross-products preserved the rule and
finished inside the unchanged cap. This negative result motivates
targeting the reports still setting the bounds, not making claims
about market or institutional risk.

[Registration](../configs/plan-screen.json) ·
[Archive](../studies/archives/competition-purpose-cp293-plan-screen.zip) ·
[Validation](validation.md) · [Next run](../prompts/293-next-research-step.md).
