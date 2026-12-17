# CP320: Equal expected spend reduces departures in fourteen cases

**Exact finite model result.** All fourteen comparisons left open
by [CP319](equal-expected-spend.md) have a strictly smaller, still
positive largest probability of leaving the zero-loss tight action
set under the original expected-spend cap. The previously certified
242 comparisons are unchanged. This closes all 256 comparisons
at score-loss tolerances 1 and 5, not a continuous budget frontier.

| Allowed score loss | Exact unchanged | Exact strict reductions | Unresolved |
|---:|---:|---:|---:|
| 1 credit | 121 | 7 | 0 |
| 5 credits | 121 | 7 | 0 |

## Matched comparison

[Registration](../configs/exact-equal-spend.json) freezes the fourteen
rows by exact CP319 status and keeps the same 21 eligible fixed
two-offset pairs. Each draw must still cost at most 3. The ten mean
caps include a signed score floor and expected spend no greater than
the unique zero-loss lottery's observed cost **in the simulation**.
The cap does not require each draw to have the same cost. The solver
does not compare different menus, tune on held outcomes, or apply a
minimum-cost restriction to any of these rows.

Exact two-phase simplex uses deterministic Bland pivots. It searches
for a feasible lottery and a nonnegative vector of prices for the
ten caps, plus a free intercept. A case is exact only when the
lottery obeys every original cap, every action obeys the corresponding
upper inequality, and the feasible value and price bound agree
exactly. All fourteen certificates price the same three coordinates
(a subgroup loss, the score floor, and spend), and all fourteen
witnesses use four actions and exhaust the spend cap. These are
properties of the returned certificates and witnesses, not a claim
that every possible certificate or optimum has that support.

**Worked example.** Separate folds, surcharge 6, allowance 146,
chance cap 1, and score-loss tolerance 5: before the expected-spend
cap the exact maximum was 17/225 (7.56%). At expected spend 107/36,
the exact maximum is 65/1462 (4.45%), within CP319's previous
[15/1217, 151/2700] bracket. Put mass 10/731 on pair (2,9),
24775/26316 on (6,9), 45/1462 on (6,24), and 371/26316 on
(9,24). Only the first and third pairs lie outside the tight set;
their masses add to 65/1462. The exact upper certificate has
intercept −345/731 and prices 61/2924, 13/1462 and 933/731
on coordinates 5, 8 and 9 (zero-based), respectively.

## Verification and limits

The [reproducible archive](../studies/archives/competition-purpose-cp320-exact-equal-spend.zip)
replays CP319 byte-for-byte, then checks 294 new original point
inequalities, all fourteen original ten-cap means, normalization,
exact primal–dual equality and both forms of complementarity.
Lean proves a conditional finite scaled-integer upper bound,
equality sandwich and local zero-slack implication. It does not
verify the Python solver or certify the simulation assumptions.

The cap is constructed from a synthetic zero-loss reference; neither
its level nor the fixed menu is known to represent an actual buyer.
Different caps or actions can produce a different trade-off. This
is not observed spending, a causal comparison, welfare evidence, or
held-out performance.

[Next: trace the same cases across an expected-spend budget interval](../prompts/320-next-research-step.md).
