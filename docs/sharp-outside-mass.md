# CP317: Resolve all 256 near-optimal departure bounds

**Finite synthetic result.** For each of 128 fixed model cases and
training-score loss tolerances of one and five recovery credits, the
largest possible probability of choosing outside the exact optimum's
tight roster is now known. A feasible lottery matches a certified
upper bound in all 256 cases, even when comparing against arbitrary
support on the same 21 eligible pairs. The 104 previously sharp
case-tolerance rows are unchanged.

## Design

[Registration](../configs/sharp-outside-mass.json) preserves
[CP316](optimal-lottery-stability.md)'s 128 rows, affordability cap 3,
and eight pooled, stratum and chance constraints. Add one signed
feature, negative training score, so the ninth cap enforces a
score no lower than the allowed tolerance below the original
optimum. The new objective is outside-tight-roster mass, not
training score or recovery on held data. Do not select by held data,
cost, or historical outcomes.

Rebuild both the CP316 ray witness and analytic ceiling. Where they
differ, minimize the upper bound obtainable from zero, one or two
nonnegative prices. Project and drop only dominated dual planes, never
original candidates; enumerate intersections in the signed epigraph and
validate all 21 original candidate inequalities. Seek a matching
distribution on up to three original labels, imposing every
constraint. A valid matching witness and bound, not a limitation
on the search support, certify arbitrary-support sharpness.

## What closed the gaps?

| Allowed training-score loss | Already sharp | Lower raised only | Upper lowered only | Both endpoints improved | Still open |
|---:|---:|---:|---:|---:|---:|
| 1 credit | 52 | 36 | 36 | 4 | 0 |
| 5 credits | 52 | 29 | 36 | 11 | 0 |

At each tolerance, 34 scenarios allow exactly zero outside-tight mass.
A total of 77 selected witnesses use three positive masses, 111
use two, and 68 use one. The selected certificates use two prices in
89 case-tolerance rows and one in the other 167. These are counts of
the results selected by this procedure, not claims about the minimum
feasible support or the sparsest possible matching certificate.

**Worked example.** In the paired surcharge-6 case at allowance 46
and chance cap 1/10, the prior five-credit loss interval was
[25/209, 5/14], about [12%, 36%]. It is exactly **5/14**,
achieved by using [3, 9] with probability 5/14, [6, 9] with
probability 1/10 and [9, 12] with probability 19/35. In the
paired surcharge-9 case at allowance 52 and chance cap 1/4,
the five-credit interval [10/137, 5/22] closes to **101/928**
(about 10.9%), lowering the old ceiling from about 22.7%.

## Verification and limits

The [reproducible archive](../studies/archives/competition-purpose-cp317-sharp-outside-mass.zip)
retains all 256 exact witnesses, feature means, expected costs
and original bounds. Replay checks 5,376 candidate inequalities.
Positive-price choices use original candidate labels, including
duplicate projections. Fixtures include a signed score cap,
a witness with three actions and two prices, and a loose sparse
bound despite an exact denser certificate. All 152 formerly open
rows were searched; no unmatched rows were classified as sharp.

Lean checks signed-score floor equivalence, finite scaled weak duality
with compatible aggregate-charge identity, and the conclusion when
a feasible witness meets its upper bound. It is not a proof of the
Python pipeline, a claim for other tolerances/budgets, or empirical
validation. The calculation bounds probability on model choices,
not real-world instability, held risk, or welfare.

[Next: certify the full tolerance curve between zero and five credits](../prompts/317-next-research-step.md).
