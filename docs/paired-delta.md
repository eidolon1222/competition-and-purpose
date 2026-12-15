# CP290: the same reports can improve while worst-case improvement differs

**Question.** CP289 found equal counts of improvements and regressions
under complementary weights. Did that equality conceal changes in
which reports benefited, or just differences in their starting losses?
For conditioned reports in this roster, the signed changes are exactly
equal case by case, even in the preregistered held-out complement.
But the agreement does not necessarily survive taking each fiber's
worst report.

## Matched comparison

Replay CP289 first. Keep the cap −2 rosters, feasibility, alternate
scores, 2,128 demand fibers per basis, and exactly 25 reports per fiber
fixed. Unit and double are reference controls. Compare odd/even and
lower/upper as before, and one held-out complementary pair: block01
gives weight two to labels 0 and 1 modulo four; block23 does so for
labels 2 and 3. Both have twelve ones and twelve twos. Nothing is
estimated from the alternate scores.

Use the same exact grid 0,1/4,1/2,3/4,1, including point ties. Each
schedule minimizes its worst floor-adjusted activation across
compatible repairs, then picks the smallest eligible minimizing mask.
For each fixed report compare the loss change from each schedule's
own zero baseline. Let `Δ_A = A(λ)−A(0)` and likewise for B.
The identity `Δ_A−Δ_B = (A(λ)−B(λ))−(A(0)−B(0))` says equal
deltas mean a stationary *signed* loss gap. It is not a causal
predictor. At the fiber level first compute each schedule's maximum
of all 25 report losses at the chosen weight and at zero, then
difference those two maxima. This is not a maximum of paired deltas.

## Results

The integer and independent Fraction evaluations agree on 851,200
ranks, 2,661,488 exact strata, and 4,256,000 common-grid decisions.
All 53,944 half-weight crossing occurrences were inactive for the
full optimizer set. Historical CP289 controls match exactly, as do
all 240 transported picks; naïve new numeric order differs on 120
of those controls. Exact unflipped report deltas are all zero.

Every one of 51,072 conditioned flips has equal signed delta within
each complementary pair at every common weight. At full subtraction,
odd/even improve in the same 1,860 reports and worsen in the same
4,844; lower/upper improve in 1,768 and worsen in 5,188; block01/block23
improve in 1,844 and worsen in 4,772. The changes agree in **magnitude**
as well as sign. This is not equality between the three pairs, or
equality of loss levels. For example, under block01/block23 at zero the
sums are 46,948 and 52,266, then both rise by 616. At full subtraction
their maximum flip losses are 11 and 17 respectively.

| Conditioned complement pair | Report deltas equal at λ=1 (out of 51,072) | Fiber worst-loss deltas equal at λ=1 (out of 2,128) | Fibers with same direction but unequal magnitude |
| --- | ---: | ---: | ---: |
| Odd/even | 51,072 | 2,128 | 0 |
| Lower/upper | 51,072 | 1,648 | 172 |
| Block01/block23 | 51,072 | 1,524 | 236 |

For lower/upper, 252 fibers improve in both schedules and 308 only in
lower; none improves only in upper. For the held-out pair, 488 improve
in both, 256 only in block01, and 112 only in block23. Direction never
strictly reverses. At strict interior weights all conditioned loss
deltas are zero, although some selected masks change. A score-blind
sufficient condition is no switch from either schedule's own baseline:
then both deltas are zero. The report-level equality goes beyond that
control, e.g. 7,388 held-out flip rows at full subtraction switch in
both schedules and still agree on the delta.

On the raw basis, equal case-level deltas do **not** hold everywhere.
At half weight the odd/even, lower/upper, and held-out pairs disagree
in 140, 156, and 148 flips respectively; full-weight disagreements
are 684, 688 and 676. Every one of these cases is a one-unit regression
in one schedule versus no change in the other, and exactly one schedule
changes its selected mask. Despite that, every raw fiber's worst loss
is unchanged in both arms of all pairs.

## Worked case and limits

For the conditioned held-out pair in scope `(0,separate,0)` with true
mask 513, reserve 1768031 and removal 512, the matched fiber's
worst-report loss is **5→1** under block01 and **9→9** under block23.
The fiber deltas are −4 and 0, even though each fixed report within
the fiber has the same change in both schedules. A stable signed gap
for each report is not necessarily a single constant gap across
reports. Different initial loss levels can keep a different report
at the maximum and mask an improvement.

The Lean 4.19.0 audit proves the gap identity, unchanged-pick
sufficiency and finite maximum bounds under stated assumptions.
It also checks an aggregate-alias counterexample: two schedules'
changes (−1,0) and (0,−1) have equal sum but different beneficiary.
The roster-specific equality and the above mismatch are independently
checked finite results, not formal theorems about this simulation.
The strongest objection is that the two-mark repair mechanism,
fixed roster, limited assignments and alternate proxy may force
a pattern that need not persist under richer error or eligibility.
The held-out assignment is a new synthetic stress case, not
out-of-sample empirical evidence. No causal or welfare claim.

[Registration](../configs/paired-delta.json) ·
[Archive](../studies/archives/competition-purpose-cp290-paired-delta.zip) ·
[Validation](validation.md) · [Next run](../prompts/290-next-research-step.md).
