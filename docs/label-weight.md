# CP289: equal weight counts do not make the assignments interchangeable

**Question.** Does CP288's inactive half-weight crossing survive more
fixed assignments of the very same weight multiset? On this roster,
yes. What changes materially is which plan gets picked under each
assignment, and its alternate loss. Changing the assignment is not
the same as renaming the whole state and transporting the selection
rule.

## Fixed design

CP288 replayed exactly before the new run. At cap offset −2, hold
eligibility, the raw and conditioned tied-plan rosters, the exact plus
24 one-bit report variants, two-mark repairs, alternate scores and the
cross-aware lower bound fixed. Compare four public schedules assigning
twice the weight to exactly twelve of the 24 labels: odd, even, lower
IDs 0–11, and upper IDs 12–23. Each schedule gives weight one to the
remaining twelve. Equal unit weights and equal double weights are
reference controls. No parameter is fitted to alternate losses.

The plan's activation for a repair is its cardinality plus the
weighted marks it contains. Subtract λ times the minimum activation
over that same repair and fixed roster, then take the worst across
repairs. Minimize this score; break ties by smallest original numeric
mask. Compare each schedule against its own λ=0, and compare
complementary schedules at the same λ. The single common grid
`(0,1/4,1/2,3/4,1)` covers every exact point and open cell given the
two-unit floor spread and integer intercepts. No best weight or
assignment was selected separately for each report.

## What survived, and what did not

Two exact evaluators agreed on 638,400 rank occurrences, 1,990,928
arrangement strata and 3,192,000 common-grid decisions. All **37,864**
strict-interior half-weight crossings were inactive: full optimizer sets
were identical on both flanks and at the point. No isolated interior
ties or active transitions. The matched unit/double/odd statistics
reproduced CP288. Some changes occur immediately after zero, and others
only at full subtraction; these are not half-weight switches.

At λ=1/2, among 51,072 conditioned flips, the odd/even complement
produced **9,952 disjoint optimizer sets** and **5,668 distinct selected
alternate losses**. Lower/upper produced 9,196 disjoint sets and 6,024
distinct selected losses. The raw basis was less sensitive but not
invariant: odd/even had 4,440 disjoint sets and 684 distinct losses;
lower/upper had 3,240 disjoint sets and 680 distinct losses.

| Conditioned schedule | Flip loss sum, 0 to 1 | Worst flip loss, 0 to 1 | Individual better / worse at 1 |
| --- | ---: | ---: | ---: |
| Odd | 56,234 → 56,666 | 17 → 17 | 1,860 / 4,844 |
| Even | 42,844 → 43,276 | 17 → 11 | 1,860 / 4,844 |
| Lower | 42,328 → 45,456 | 11 → 11 | 1,768 / 5,188 |
| Upper | 54,904 → 58,032 | 17 → 17 | 1,768 / 5,188 |

Equal counts of individual improvements and regressions do not imply
equal maximum losses or unchanged identities. At one, 920 conditioned
flips improve under all four assignments, 2,390 worsen under all four,
1,788 improve under at least one with no regressions under the rest,
and 5,252 worsen under at least one with no gains under the rest.
The remaining 40,722 stay unchanged across all four. No conditioned
flip both improved under one schedule and worsened under another.
For worst loss per conditioned fiber, full subtraction improves all
four in 156 of 2,128 fibers, improves at least one and harms none in
a further 712, and leaves 1,260 unchanged under all four.
No conditioned alternate scores improve or regress at any strict
interior weight. In the raw basis, some schedules regress on 168
flips somewhere inside (0,1); none improves. Worst raw loss is
unchanged for every fiber in all four schedules.

## Counterexample and transported-order control

For conditioned report 1049089 in scope `(0,separate,0)`, the repair
masks are (513, 1048577, 1049088). With odd premiums the two candidate
masks 1767518 and 719454 have cost vectors (13,14,14) and (15,13,15).
Giving the same twelve premium weights to even labels instead yields
(13,15,15) and (14,13,14). The exhaustive half-weight optima are the
singletons 1767518 (odd, alternate loss 0) and 719454 (even, alternate
loss 1). The difference also exists at λ=0; it is not caused by a
half-weight crossing.

In the separate control we reversed all 24 positions, transported the
odd premiums to even, and transformed the same eligible plans and
reports (with the repair mapping). In 48 first-exact-report/basis cases
the repair floors and every optimizer stratum transported exactly.
The original numeric key, transported via the inverse map, agreed on
all 240 grid picks. Naively ordering the new numeric masks instead
changed 120 of those picks. This is a comparator change, not a failure
of transported-score invariance.

## Scope of proof and evidence

Eight audited Lean 4.19.0 declarations include generic best-set and
pick transport under score and key preservation. They do not prove
that all executable half-weight intersections are inactive. The
complement differences, robust counts and reversal checks are exact
finite results, with eight focused tests and a distinct Fraction
ranking audit. The strongest objection is that the four assignments
are an arbitrary stress roster out of many possible assignments; the
same cases, alternate score, and two-mark error structure are reused.
No empirical prevalence, causation, welfare or historical conclusion
follows from these synthetic counts.

[Registration](../configs/label-weight.json) ·
[Archive](../studies/archives/competition-purpose-cp289-label-weight.zip) ·
[Validation](validation.md) · [Next run](../prompts/289-next-research-step.md).
