# CP319: Most near-optimal departures survive the original expected-spend cap

**Finite synthetic result.** In 242 of 256 comparisons, the exact
[CP318](continuous-tolerance-curve.md) maximum outside-optimum mass
remains attainable without increasing expected spend above the
unique zero-loss policy. In the other 14, the previously selected
witness costs too much. A new upper certificate proves a strict
reduction in **one** of those 14, but its exact optimum and the
other 13 remain open. A more expensive prior witness alone does
not prove a reduction.

## Like-for-like spending control

[Registration](../configs/equal-expected-spend.json) keeps the
128 models and score tolerances 1 and 5, all 21 actions and all nine
original constraints. Add a tenth constraint: expected actual
spend cannot exceed the same row's score-optimal, zero-loss
lottery cost. The individual affordability ceiling of 3 still
applies on every draw. This is a cap on expected spend, not a
requirement that each draw or even the average cost be exactly
equal. Pair costs come from the original simulation. Neither
held outcomes nor spend preferences select a comparison.

An original witness that already fits the tenth constraint
certifies no change when its objective meets the old bound.
Otherwise clip exact mixes of the zero-loss anchor toward the
original candidates and reference witnesses, and test feasible
matches on sparse dual-tight faces. A positive spend coefficient
can tighten the upper bound. The minimum-cost-face lift is
registered only when an over-budget prior witness coincides
with a new spend cap equal to the cheapest candidate. None of
the 14 over-budget comparisons has that property; the lift is
tested in independent controls, not applied to these rows.

| Allowed score loss | Prior optimum still attainable | Prior witness exceeds spend cap | Strict loss certified | Exact optimum unresolved |
|---:|---:|---:|---:|---:|
| 1 credit | 121 | 7 | 0 | 7 |
| 5 credits | 121 | 7 | 1 | 7 |

**Worked example.** Separate folds, surcharge 6, allowance 146
and chance cap 1, with a five-credit score tolerance: with
individual affordability alone, an optimal witness spends 3
and puts outside mass 17/225 (about 7.56%). Holding expected
spend to 107/36 (about 2.97) gives a feasible outside mass
15/1217 (about 1.23%) and a certified ceiling 151/2700
(about 5.59%). Some departure is still feasible, but the
old 7.56% is ruled out. The [archive](../studies/archives/competition-purpose-cp319-equal-expected-spend.zip)
keeps the other open bounds rather than choosing an endpoint as
a result.

## Verification and limits

Replay checks all 256 bounds and feasible witnesses against the
original menu and all ten caps, including 5,376 candidate-price
inequalities and 322 exact ray clips across the over-budget rows.
Lean checks the arithmetic of spend-cap interpolation and
minimum-cost support with nonnegative masses in a scaled integer
model. It does not prove a refinement of the Python pipeline.
No held performance, real spending, welfare or causal estimate
follows from these synthetic choices. A bounded sparse search
can leave a genuine reduction unresolved even when it fails to
exhibit one.

[Next: solve the 14 remaining spend-constrained rows with dense certificates](../prompts/319-next-research-step.md).
