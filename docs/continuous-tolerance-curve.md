# CP318: The full near-optimal departure curve is exact from zero to five credits

**Finite synthetic result.** For all 128 modeled scenarios, we
now know the maximum probability a lottery can place outside the
exact optimum's tight roster at **every** training-score tolerance
from zero through five credits, not just at one and five. There
are 34 zero curves, 87 positive straight lines and seven curves
with one genuine interior slope change. All 391 evaluated nodes
and all 263 intervals split at the reference nodes are exact.

## How continuous certification works

[Registration](../configs/continuous-tolerance-curve.json) retains
all CP317 cases, the same menu of 21 affordable fixed additions,
the eight original caps and the signed score floor. The sole
continuous change is the allowed training-score shortfall.
Each price certificate gives an affine upper bound in the
tolerance. The pointwise minimum of these lines is still an
upper bound on the objective.

Identify true slope changes from those lines alone. Add the
reference nodes 0, 1, and 5, without counting an extra slope
change at a reference unless one actually occurs there. At each
node validate a feasible matching lottery. On an interval
where one upper line applies, interpolate the two endpoint
lotteries' probabilities in the same proportion as the
tolerance. Feasibility and the outside-mass objective both
interpolate linearly. If both endpoints meet that upper line,
the blended lottery meets it everywhere between them; no
subdivision grid assumption or support-size limit is needed.
If a knot lacks a matching witness, retain the two bounds
separately. That control occurs in tests but not these 128 cases.

## Where the slope actually changes

| Fold and surcharge | Allowance | Breach cap | Score-loss tolerance at change |
|---|---:|---:|---:|
| Paired, 6 | 46 | 1/4 | 7/2 |
| Paired, 6 | 152 | 41/42 or 1 | 421/168 |
| Paired, 9 | 52 | 1/4 | 11/10 |
| Paired, 9 | 207 | 41/42 or 1 | 29/14 |
| Separate, 6 | 146 | 1 | 73/24 |

**Worked example.** Paired surcharge 6, allowance 46, breach cap
1/4: the highest outside mass initially grows by 1/14 per score
credit surrendered. At a loss of 7/2 credits it is exactly 1/4.
Beyond that point the active certificate prices the subgroup cap
instead of the breach cap, and the slope falls to 21/1684.
At a loss of five credits, the maximum is 905/3368, or about
26.9%. This is verified across the whole interval, not inferred
from two endpoint measurements.

## Verification and limits

The [archive](../studies/archives/competition-purpose-cp318-continuous-tolerance-curve.zip)
retains exact node probability distributions, budgets, selected
interval price lines, midpoint values, and actual costs as
separate outcomes. Replay verifies 26,901 candidate-certificate
inequalities before selecting the envelope and independently
checks it by literal intersections and interval midpoints.
All CP315/317 reference scores at 0/1/5 reproduce.

Lean proves that the weighted average of endpoint quantities
preserves the affine signed cap and reaches an upper line
attained at both ends, under the stated scaled arithmetic
conditions. It does not verify the Python exporter or make any
empirical claim. The results are about a fixed model, action
menu and tolerance interval. They establish objective values,
not unique near-optimal lottery policies, equal expected
spend, held-out performance, or real-world welfare.

[Next: test which departures survive an equal expected-spend constraint](../prompts/318-next-research-step.md).
