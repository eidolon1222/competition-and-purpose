# CP226 | Exactly when the missing settlement returns

**Result inside the model.** At the material report price 1/12,
the missing middle settlement is attainable at exactly two
public disclosure rates: **one-half and always**. It is not
attainable slightly above or below one-half. Anonymous labels
with the same probabilities have exactly the same attainable
settlements as naming the cash recipient. No opening bid,
score vector or deviation ordering changes anywhere in the
modeled disclosure-rate interval.

## The full range, not a grid

Keep the same cash, actual award, optional verification
decision and public switch as in
[CP225](occasional-verification-disclosure.md). Rho is the
probability of a more detailed public announcement. The switch
is observed after the award but before the grant, independently
of both and of the physical high-cash slot. The off branch
reveals eligibility only; the on branch names the recipient
or issues a probability-matched anonymous token. A zero-mass
branch creates no decision. The owner endowments, actual
grant law, report price and no-private-cue assumptions are fixed.

| Public disclosure probability | Distinct linked supported settlements |
|---|---:|
| 0 | 2 |
| strictly between 0 and 1/2 | 6 |
| 1/2 | 5 |
| strictly between 1/2 and 2/3 | 6 |
| 2/3 | 4 |
| strictly between 2/3 and 1 | 6 |
| 1 | 3 |

The exact calculation finds one pair of coincident lines at
1/2 and two pairs at 2/3. There are no other interior
coincidences among those supported linked vectors. Separately,
all 45 complete opening payoff sets are constant and their
360 directed deviation sign sets are unchanged. The unique
strict pure opening is all three bidding 3, with base work
from the middle seller. The worst unilateral loss of
4763/23040 is attained, and there is no positive-mass pure gap.

## Why the middle returns only twice

Conditional on an actual paid f2 award, two underlying
ineligible slots each had mass 1/3 before the switch.
The closed ineligible label has mass 2(1−rho)/3 and the two
open ineligible labels each have mass rho/3. Each label can
choose either of the same two tied continuations. If a
denotes how many of the two open labels use the second
continuation and b whether the closed label does, the mass on it
is (rho·a + 2(1−rho)·b)/3, with a in {0,1,2}, b in {0,1}.
The six full linked affine vectors match that decomposition
exactly. The middle requires mass 1/3. At rho=1/2,
the closed label alone or both open labels can supply it.
At rho=1, either open label supplies it. Here the exact
middle pair (f5 paid mass, B1 fee) is
**(4301/6912, 157/6912)**.

Regardless of the switch rate, f2 purchases after a paid win
and blank only when the high slot matches f2. From opening,
the report-use probability is 1/36, expected provider receipt
1/432 and expected retained f2 cash 107/432. The other
two retained balances each remain 1/4. The f5/fee pairs are
linked coordinates, not separate ranges that can be combined.

## Closure and verification

For each paid and no-award receipt, independently reconstruct
the raw closed and open sets **before** filtering opening
support. A pure plan has independent actions for the observed
closed and open labels, so each Cartesian pair of complete
endpoint outcomes contributes one affine vector. This is not
a mixture of separately selected endpoint equilibria. At 0 and
1, rebuild using only the actual positive-mass side. Named and
anonymous public labels match by eligibility, mass and conditional
continuation kernel; relabeling preserves both endpoint sets
and every assembled affine vector. Keep off-opening receipt
menus, physical vectors, wallet posts and affine score sets as
checks, not a separate partition of off-opening settlements.

The [registration](../configs/strict-material-switch-line.json)
and [archive](../studies/archives/competition-purpose-cp226-strict-material-switch-line.zip)
pin the exact calculation. The independent normalized audit
matches 276 endpoint-by-rule receipts with 330 full raw outcome
vectors, 24 literal payment/skip attempts, and 16 separately
calculated rate/policy witnesses including all eight matching
CP225 cases. It compares all 19 linked coordinates. One
inherited bank uses 4,256 native calls and 1,503,099 counted
operations.

Lean 4.19.0 proves the scaled-integer collision and midpoint
conditions for the six weights and checks specific arithmetic.
The exact game model is a separate calculation, with results
only for the stipulated material price 1/12 and public
signal structure. No claim follows about tied prices, purpose
weights, actual credit, welfare, empirical behavior or mixed play.
[Next: build a real public-record timing fixture without calibrating the game](../prompts/226-next-research-step.md).
