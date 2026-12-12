# CP204: Opening price 3 survives the full buyer-grant probability line

**Result.** In this model, all three early sellers bid 3 at the
unique strict pure opening profile for **every** common grant
probability p from 0 to 1, including ties in later decisions.
The middle seller f2 offers base service at weight 0 and offers extra
at weight 3, at the same price. This extends [CP203](grant-upstream-support.md)
beyond its three probes. It is an exact result for the specified
game, not a measured procurement outcome or a statement about selection
over time.

The change in bidding support is zero, but competition for actual
work changes. At p=2/3, a paid material seller can wait or retire
with the same value. Which pure choice it makes changes the chance
that a fresh seller gets the final paid award, even though neither
the chance of a paid final award nor the early score vector changes.

## Same information, available actions and cash rule

Only the p domain changes. The L service charge is 1, the dry H5
retirement fee is 1/6 and f2's extra-work weight is 0 or 3. The grant
law is shared before H3; a grant authorization of 0 or 3 is realized
after L and before H5. At H3 there are 45 full bidding profiles and
69 named receipts, with uniform ties. The grant keeps both branches
at all 552 L routes, even at p=0 and p=1.

Spendable own reserve is (R=4-	ext{actual H3 wholesale payment}),
before the historic retail/sweep closes the old ledger at 4. A grant
draw is (min(G,4-R)), giving cash 1/4 after price 3, 0/3 after
price 4, and 4/4 after no payment; these are pairs of possible budget
levels, not fractions. As in CP202, the buyer opens tender iff B>0,
even though either price 3 or 4 is unaffordable at B=1. The rules,
cash and information sets are identical across the two objectives.

## Exact roots, not a finer grid

| Weight | L's interior roots | Additional H3 interior comparison root | Final strata | Smallest strict H3 loss |
| --- | --- | --- | ---: | ---: |
| 0, material | 2/3, 3/4 | none | 7 | 1/5 |
| 3, purpose | 32/213, 48/229, 3/4 | 560/591 (off path) | 11 | 331/640 |

There are 18 strata: 10 point faces (including both endpoints for
both weights) and eight open intervals. Across each weight the 828
unoriented L edges consist of 308 identically zero, 428 without a
root on the line, and 92 with an interior root. The root counts
include repetitions: material (36, 56) at its two roots; purpose
(36, 32, 24) at its three. A root of a unilateral comparison need
not change pure support. Some L histories have eight tied action
profiles exactly at a boundary. No L game lacks pure support.
Within each stratum the pure L action profiles at a given receipt
agree on the entire three-mover score vector or affine vector,
and so do all attainable H3 vectors at each profile. Both claims
are explicitly tested, including each endpoint and tie. The
H3 support is unique and strict against all eight deviations for
every compatible pure continuation selection, not just for a
convenient tie-break.

Why a finite check covers the entire line: each L action yields an
affine joint payoff under the grant mixture. Isolate all comparison
roots, so each unilateral sign is fixed on each open L interval.
Compose H3 payoff lines from the named lottery over those jointly
compatible L vectors. Split further if any compatible early
unilateral payoff lines cross. Test the signs on each resulting
open interval and every point face. Affine endpoint limits also
bound the lowest deviation loss inside the intervals. Multiple
vectors would be kept as sets, and a single source vector must pass
all its deviations together. Labels are not assigned probabilities
other than the stated chance and award laws.

The only extra H3 root is between off-path f2 base3 and extra4
when one outer seller bids 4 and the other waits (profile pairs
17/26 and 31/40). On (p>3/4) the extra4-minus-base3 score is
(7/16-(591/1280)p). It crosses at 560/591 without converting
either early profile into a pure equilibrium. The material
equilibrium's narrowest deviation is changing base3 to extra3,
which loses 1/5 through p=2/3. Under purpose scoring, f2's
extra3-to-base3 deviation loses at least 331/640, attained at p=1.

## Worked case: an indifferent wait changes who gets paid

After f2's material base3 award (receipt 1), cash 4 becomes 3
after the L charge. Hold the other sellers' L labels at retire;
f2's retirement is worth 12/5, and waiting is worth
(11/5+3p/10). The tie at 2/3 expands this receipt's L support
from four labels to eight, then back to four. At the tie, retiring
leaves the fresh seller f5 the whole paid award when grant funds
arrive. Waiting makes f2 split that final award with f5. Receipt 1
has early lottery probability 1/3, so at p=2/3 the exact overall
fresh seller payment probabilities supported by pure play are
**5/9 or 2/3**, not all the values in between. Below 2/3 it is p;
above 2/3 it is 5p/6. Under purpose scoring the paid-extra seller
retires along the supported path even when the grant is certain;
the fresh seller is paid with probability p.

Actual H5 payment is p under either weight; H5 paid extra is
zero on every supported path. H3 paid extra is zero for material
and 1/3 for purpose. The release preserves exact joint payment
sets from decoded named bids, separately from payoff values and
from the marginal ranges of active wait.

## Evidence and limits

- **Machine-checked:** eight Lean 4.19.0 declarations check
  weighted endpoint signs, exact worked roots and cash-outcome
  fractions, and count identities. The Lean file does not
  formalize the independent game enumeration or the procurement
  interpretation.
- **Exact model computation:** independent endpoint-vector and
  affine-line solvers agree on all roots, all 16 base L strata,
  and all 18 refined H3 strata, rechecking all six CP203 probes.
  A separate parser checks the actual named terminal auctions and
  joint paid outcomes. The run folds in one CP202 replay, with
  4,256 inherited native calls and 1,458,385 counted operations.
- **No new empirical evidence or novelty claim:** the strongest
  objection is that the discretionary-sized grant, buyer openness
  at unaffordable B=1, and strategic end date are all assumptions.
  The result excludes mixed equilibria, alternate notice or
  affordability institutions, population selection, and causal
  statements about real suppliers or Land's argument.

[Reproducible archive](../studies/archives/competition-purpose-cp204-grant-probability-line.zip)
and [next executable task](../prompts/204-next-research-step.md).
