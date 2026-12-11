# CP178: A quarter-unit dry exit fee can reverse the waiting choice

**Exact finite result.** A quarter-unit common dry-retirement fee
is already enough to reverse the third seller's earlier waiting
decision at 75% funding, in the paid-f3, zero-low-charge case.
The funding threshold moves from **2/3** with no fee to **7/9**
at a quarter unit, **5/6** at a half, **13/15** at three quarters
and **8/9** at one. This series describes the registered fee grid.
A separate local calculation places the fee tie at **1/6** at 75%
funding in the worked branch.

## Matched fee grid

[CP177](common-dry-exit-cost.md) compared a zero with a one-unit
cost. The [CP178 registration](../configs/quarter-unit-dry-exit-cost.json)
adds three intermediate costs. All sellers face the same fee only
if they retire on a dry final date and paid the service charge.
The fee is cash-capped, not debt; an unpaid service charge still
defaults without a liquidation fee. All H3 bid profiles and actual
paid receipts, earlier choices, order sizes and costs, funded final
states, objectives, nominal prices and capacity units are identical
across fee arms. Only the affected cash payments are rational;
no monetary or productive unit is rescaled.

Each arm solves both terminal pure objectives and all eight low-date
action profiles in each of the 24 registered laws. Conditional
terminal selections include every off-path funded or dry response,
and ties survive. At the earlier date no one has seen the funding
draw. The analysis uses exact roots and midpoint representatives
in funding probability for each registered fee.

| Law or conditional case | 0 | 1/4 | 1/2 | 3/4 | 1 |
| --- | ---: | ---: | ---: | ---: | ---: |
| Paid f3, C0, both profiles and weights | 2/3 | 7/9 | 5/6 | 13/15 | 8/9 |
| Paid f2, BB/C1 or BA/C0, material | 2/3 | 7/9 | 5/6 | 13/15 | 8/9 |
| Paid f2, BB/C0, purpose | 64/207 | 8/21 | 112/255 | 136/279 | 142/285 |
| Paid f2, BB/C1 or BA/C0, purpose | 32/213 | 56/237 | 80/261 | 104/285 | 128/309 |

These are nine cutoff occurrences per fee, including five affecting
the original sellers. At 75% funding, the two material paid-f2 laws
in the second row switch from waiting to early retirement at each
positive fee tested. That does not imply a switch at every
arbitrarily small positive fee. The original sellers' supported
choices stay the same in the paid-f3 C0 arm.

## Worked case and a local proof by arithmetic

Use BA, f3 as the actual H3 payee, zero L charge, both focal
sellers choosing to retire at L, and funding probability p = 3/4.
If f3 retires immediately it receives 3, worth **12/5**. If it
waits and H5 is dry, it pays service charge 1 and fee x, then
receives (2-x). Even at x = 1, the owner payout score 4/5
exceeds the score 1/2 for retaining 2 in the firm; both active
material sellers on this dry branch therefore prefer retirement
throughout x in [0,1]. Waiting at L gives capacity 1 at L and
the funded continuation score is 2. Under that explicitly fixed
branch the earlier margin is

```text
wait minus early retirement = -1/5 + (3/10)p - (3/5)x(1 - p)
at p = 3/4: 1/40 - (3/20)x
```

At x = 1/4 f3 keeps a dry owner payout of 7/4 but only scores
**191/80** for waiting at L, below immediate retirement by **1/80**.
In this named branch the continuous fee crossing at p = 3/4 is
exactly x = **1/6**; the conditional funding crossing as a function
of x equals (1-1/(3+6x)), increasing over the stipulated range.
That reasoning is local, not an interpolation of the whole game.
Once f3 exits earlier, f5 alone wins at 4 if there is an order
and the buyer keeps nothing. The off-path split at 3, with 1 to
the buyer, has not been changed.

**Negative control.** If the paid f3 instead faces charge 1 in
that branch, it retires at L throughout the grid. If it had
waited, its dry retirement payout would be 1 before this fee.
Its later dry action instead switches to keeping cash at the
3/4 and full-unit fees, without reversing early retirement.
In this conditional dry comparison (4/5)(1 - x) = 1/4 at 11/16, distinct
from the 1/6 early decision tie above. Empty wallets, zero-owner
payout and actual service-charge default remain distinct.

## Validated scope and strongest objection

- Independent reproduction matched all five sets of 96 dry case
  digests (576 dry tickets per fee), one common set of 96 funded
  digests and 96 low-date prefixes. Each arm retains 31,776
  action profiles and 43,584 named tickets. The native book made
  5,866 calls including setup and verified both historical
  endpoint receipts. Funded money, all 20,712 possible refund
  tickets, and quantities are unchanged.
- Both solvers match 120 fee-by-law comparisons and all 837 paired
  funding probes, with no missing H5 support or empty L support.
  The distinct fee arms each have 884 terminal pure memberships
  and 1,721,266,304 complete labeled selectors; score-identical
  choices are grouped for computation, not weighting by likelihood.
- Eight focused Python tests and eight Lean arithmetic checks
  passed. The Lean checks evaluate specified exact equalities
  and bounds, including the named 1/6 tie, not the full
  continuous correspondence or either Python program.

**Strongest objection.** Discrete fees and fixed owner valuation
may hide other dry switches or changes in the ordering of funding
thresholds between sampled fees. The separate branch arithmetic
does not rule those out. Nor are these fees observed liquidation
costs. H3 is fixed; this is neither market calibration, a general
equilibrium or survival claim, nor a verdict on Land.
[Next: test the full continuous fee range](../prompts/178-next-research-step.md).
