# CP291: sharing a worst report twice does not guarantee equal changes

**Question.** Why can complementary schedules with identical
report-by-report changes show different worst-case changes? They can
be held back by different reports. Even when they share a worst report
at both endpoints, the shared report can be different at the two
endpoints, with a different preexisting gap between schedules.

## Method

Replay CP290 first. Use the same −2 raw and conditioned feasibility,
tied rosters, ordinal mask tiebreaker, and alternate losses on the same
2,128 demand fibers per basis and complete 25-report support per fiber.
Compare the same complementary pairs odd/even, lower/upper, and
block01/block23 at the same rational weights 0,1/4,1/2,3/4,1.
For every paired fiber, keep the full set of reports at the maximum
for each schedule before and after subtraction. Ties are not reduced
to a single report. Report index zero is the exact report; 1–24
denote the single-bit flips in ascending bit order.

For one endpoint, call the schedule losses Aᵢ and Bᵢ and the gap
Aᵢ−Bᵢ. The largest such gap among B's worst reports is a lower
bound on max A−max B. The smallest gap among A's worst reports
is an upper bound. Subtract the baseline interval from the new
interval to bracket the shift in the worst loss gap. If paired
report deltas agree, the reportwise gap itself is unchanged, so
the absolute shift in the worst loss gap is at most the range of
baseline report gaps.

Under that equality hypothesis, a constant gap across reports is
sufficient, as is a single report maximizing all four combinations
(two schedules, two endpoints). A common report at each endpoint can
pin the gap exactly at each endpoint without pinning them to the
same value, because the two common reports can differ. These tests
are not needed to define the general interval, which also applies
when report deltas differ.

## Exact results

Independent rankings agree on 638,400 rank occurrences, 2,015,048
arrangement strata and 3,192,000 common-grid decisions. The independent
worst-report summary matches all loss maxima, complete tied supports
and brackets. CP290 casewise delta tables and 240 transported
selection-control outcomes reproduce. The observed root set is
unchanged (0,1/2,1); this study focuses on report supports, not
candidate-plan tie transitions.

At full subtraction the conditioned basis shows:

| Pair | Different changes in worst loss (of 2,128) | Different despite a shared worst report at both endpoints | Equal changes without one shared report across all four sets |
| --- | ---: | ---: | ---: |
| Odd/even | 0 | 0 | 598 |
| Lower/upper | 480 | 16 | 496 |
| Block01/block23 | 604 | 68 | 282 |

The constant-gap sufficient condition holds in 732, 720, and 720
fibers respectively and never fails. Across all six basis/pair
groups the general brackets contain every observed shift.
For conditioned full subtraction they give an exact value
in 1,630, 1,192, and 1,362 fibers, respectively. In those groups
they certify exact zero in 1,630, 1,176 and 1,294, and positive
shifts in 0, 16 and 68. Every raw bracket certifies zero shift;
some raw report-level changes still differ, so that conclusion
does not rely on the conditioned equality hypothesis. In the two
diverging conditioned pairs the largest observed absolute shift is
6, versus a largest baseline gap range of 17. No positive
range is attained by its own absolute shift anywhere on this roster.
At strict interior weights all conditioned worst shifts are zero.

## Worked case

For conditioned block01/block23 in scope `(0,separate,0)` with true
mask 2560, stock 1768031 and removal 512, both schedules have
unique worst report index **20** at zero, with loss 9 in both. At
full subtraction A's worst is report **18** at loss 5, and that
report is among B's tied worst reports at loss 3. So the shared
report pins the baseline worst gap to 0 and the full-subtraction gap
to 2. A and B improve by 4 and 6 respectively even though every
fixed report changes by the same amount in both schedules. The
absolute shift of 2 lies below this fiber's baseline gap span of 5.

The converse also fails: a conditioned odd/even fiber with true
mask 513, stock 1768031 and removal 512 has maxima 9→9 and 1→1.
Odd's worst is report 20 at both weights, which is not an even
maximizer at either. Equal worst-case changes need not have any
common maximizer at all.

## Scope of proof and evidence

Eight Lean 4.19.0 declarations verify endpoint and shift brackets,
constant-gap and common-index sufficiency, the range bound, and an
equality counterexample without a stable shared index. These are
mathematical claims conditional on the specified score arrays and
hypotheses; the incidence counts and case examples are independently
checked finite model outcomes. Eight focused Python controls cover
ties, changed common reports, separate support and rowwise gap
failure. The strongest objection is that the chosen report support,
loss proxy and synthetic schedule assignments determine the worst
cases. This is not a measured risk, an empirical result, or a
historical finding about Land.

[Registration](../configs/worst-support.json) ·
[Archive](../studies/archives/competition-purpose-cp291-worst-support.zip) ·
[Validation](validation.md) · [Next run](../prompts/291-next-research-step.md).
