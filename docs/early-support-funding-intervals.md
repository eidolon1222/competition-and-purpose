# CP167: later waiting changes, but earlier bid choices hold

**Exact finite model, not an estimate of supplier behavior.** CP165
sampled three final funding odds. CP166 found exact waiting cutoffs after
one actual paid H3 winner. CP167 checks whether a missed interval between
those sample points changes the earlier game after restoring **every**
early bid profile and each possible paid recipient.

Hold the H3 fresh quote at 3 and test final fresh quotes 3 and 4, L charge
0 and 1, and second-seller weight 0 or 3 for actually delivered extra
work. The first seller's extra weight remains 0; both owner-payout
scores are weighted 4/5. Every funded/dry pair uses the same
no-credit wallets, menu and chronology. Sellers make their L choices
before the funding state is revealed. All results are for **0 < p < 1**;
endpoints appear in arithmetic bounds only.

## The earlier game has no hidden crossing in this slice

| Final fresh quote | L charge | f2 extra weight | Exact L equality points in the arm | Supported H3 profile throughout the open domain |
|---:|---:|---:|---|---|
| 3 | 0 | 0 | None | BB |
| 3 | 0 | 3 | 4/21, 16/33 | BA |
| 3 | 1 | 0 | None | BB |
| 3 | 1 | 3 | 4/21 | BA |
| 4 | 0 | 0 | 2/3 | BB |
| 4 | 0 | 3 | 4/51, 8/39 | BA |
| 4 | 1 | 0 | 2/3 | BB |
| 4 | 1 | 3 | 4/51 | BA |

B means bidding and delivering the base order if paid, A is the same
price with extra work if paid, and W means waiting. f1 has B/W; f2 has
B/W/A. f1 strictly bids against every f2 action, and f2's strict
preferred action is B under the material score and A under the
purpose-weighted score, against either f1 action. The bounds for staying
with BB or BA rather than deviating are at least 7/40 and 17/80 in model
score, respectively, including one-sided closure limits; the smallest
observed f1 margin on those profiles is 7/15. There are several
compatible ways to continue to H5. Unique **early** support is not
a unique full strategy.

Across eight arms, all 104 named-history instances (13 each) and 832
dry/funded H5 nodes were checked using the frozen physical bank. There
are eight local equality occurrences, five distinct numerical
probabilities, 24 local slices (including exact singleton ties) and 46
case-point checks. No compatible H3 unilateral equality appears inside
any open local slice, nor at its interior equality points. No missing
pure H5 node, rejected complete L selector or empty pure H3 support
occurred. Exactly 24 CP165 case-point projections match on both paired
scores, their multiplicities and H3 support. Huge selector counts
are counts of contingent plans, not probabilities or shares of firms.

## Worked case: an incentive shrinks without reversing

In the material, charge-zero arm against final fresh quote 4,
f2's same-price extra at H3 is `BA`; if f2 actually wins it can
retire at L or wait, with margin (-1/5 + 3p/10). The choice
switches at 2/3. But the H3 bid must be chosen before knowing who
will be paid: f2 is selected only one-third of the time on that
early bid profile, and the L payoff is discounted by 3/4. The
improvement from waiting therefore changes the f2 H3 base-versus-extra
margin only through that named receipt. The margin is 1/5 up to
and including 2/3, and (1/4 - 3p/40) above it. At p=5/6,
f2 still prefers the base by 3/16. The same setup at the lower
final quote keeps that 1/5 comparison constant. No payoff ranking
is read from a marginal envelope for just one player.

At exactly 2/3 the extra path's local retire and wait choices can
lead to the same early payoff but differ in subsequent bids and
paid extra. In one funded continuation after waiting, material
f2 is indifferent between a bid delivering the extra and one
delivering only base: both are paid, but the measured extra is 1
or 0. The archive retains both actual wallet/action variants even
when they collapse to one score. Stable early play neither implies
identical outcomes nor reveals sellers' motives.

## Why the interval check is complete here

Freeze the local H5 menu and conditional pure response sets separately
for dry and funded arms. L and H3 expected scores for a single
complete selector are affine in p (a constant plus p times a slope).
A difference cannot change sign within a slice unless it has an
interior root or is identically zero. First split at every local
root, retaining off-path arms and all exact ties. Then use only
those simultaneous L-supported paired score lines and pool actual
H3 recipient weights on each early profile. Check every unilateral
difference of compatible complete profiles; if it crosses again,
split that slice. Independently rebuild all local and early scores
from literal direct wallets and match them at the roots and between
them. The printed endpoint bounds are one-sided limits holding
those selectors fixed, not a solution of a game with p equal to
zero or one.

**Lean:** Eight small declarations prove worked fractions and integer
sign bounds conditional on the supplied coefficients. The interval
coverage and the link from wallet states to those coefficients are
reproducible calculations checked by two programs, not a Lean theorem
about the software, the governance of firms, or markets.

**Strongest objection:** The final fresh seller is still held to an
announced quote. This establishes strict inequalities in the stated
pure finite game; it does not show that an optimizing entrant would
quote either price, estimate demand, generalize to mixed or long-run
play, or settle Land's argument. The [next study](../prompts/167-next-research-step.md)
isolates that specific objection.
