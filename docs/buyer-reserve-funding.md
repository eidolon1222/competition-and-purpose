# CP200: Do not promise later funding after spending the whole budget

**Question.** Does the CP199 result depend on funding remaining
available after the buyer has spent all four units on its early
order?

**Result.** Requiring the buyer to keep at least one unit changes
off-equilibrium incentives but not the pure early outcome. All sellers
still bid 3. The middle seller offers base under the material objective
and extra under the purpose objective, under either service charge.
The funding law and payoff for those supported profiles are identical
under both rules; the changed paths are alternatives to them.

## What changes and what stays fixed

The buyer announces the rule before the H3 bids. With reserve floor 0,
H5 funding follows [CP199](receipt-conditioned-funding.md): pE after
f2 is paid for extra, pN otherwise. With floor 1, every actual price-4
award instead gives zero funding probability. The buyer's H3 retained
cash is starting cash 4 minus money actually paid, not its scored
dividend: no award leaves cash 4 and still uses pN. A losing bid of 4
is not itself excluded; an actual award of 3 leaves cash 1. Observe the
receipt before L and realize funding only before H5. Menus, seller
cash, earlier awards and late settlements are frozen. No money changes
hands because of the gate.

Of the 69 distinct named receipts, 20 are ineligible under floor 1
(16 ordinary and 4 paid f2 extra), across 11 of the 45 early profiles.
The other 49, including no award, retain their prior odds. These are
counts of possible tickets, not probabilities.

Each probability axis has 13 strata, split at the same five L roots
as CP199, with endpoints and open intervals. The two axes and four
weight/charge arms give 676 arm-strata per rule. The floor-0 control
recovers every prior H3 coefficient and weak-support closure digest.
For floor 1, exact extrema over each stratum's closure establish both
strictness and a single profitable move excluding each non-pure
profile, even at boundaries. Every L selector is kept on its proper
local odds, including zero-weight terminal labels.

| Objective | Service charge | Sole pure early profile | Smallest early deviation loss, floor 0 or 1 |
| --- | ---: | --- | ---: |
| Material | 0 | bid3, base3, bid3 | 7/40 |
| Material | 1 | bid3, base3, bid3 | 1/5 |
| Purpose | 0 | bid3, extra3, bid3 | 7/15 |
| Purpose | 1 | bid3, extra3, bid3 | 331/640 |

There are 176 exact uniform exclusion witnesses at floor 1. The
gated law has six off-path comparisons which switch sign within some
strata (78 memberships, not 78 distinct comparisons), versus five
(61) under CP199. The material worked comparison below loses its
strict reversal; two purpose comparisons gain one. None of these
edges touches the supported early profiles.

## Worked example: an incentive goes away without lowering funding on the reference path

Suppose both outer sellers wait and the service charge is 1. The
middle seller compares base at 3 with extra at 4. In either case it
wins for sure and has cash 4 after H3. The buyer keeps 1 or 0
respectively. Let pN=4/5 and pE=9/10. The ungated score edge for extra
is 569/200 minus 563/200, or **+3/100**. With the gate, base still
gets odds 4/5 and the score 563/200. Extra gets odds zero and scores
14/5, so the edge is **−3/200**. Across the entire square the gated
edge is a tie for pN≤3/4 and strictly negative above it:
−max(0,(3/10)(pN−3/4)). The ungated incentive disappears; this does not
promote either worked profile to pure support.

At the same announced odds, both floors give the supported material
profile expected funding 4/5 and the supported purpose profile 5/6.
The latter involves a one-third chance of actually being paid for
extra, not a certainty. Both profiles leave the buyer cash 1. Matching
funding on these reference paths does not match it on every possible
deviation: when the middle seller's extra at 4 ties an outer price-4
bid, funding probability falls from 17/20 to zero and the probability
of *early* paid extra stays 1/2.

## Evidence and limits

- **Exact model result:** both pure H3 support digests agree over the
  full closed square, with independently reproduced gated score
  coefficients and exact exclusion witnesses. A difference in early
  choice, actual receipt, or funding odds is not a change in intrinsic
  purpose or a measure of fitness.
- **Lean 4.19.0:** eight audited local declarations check the cash
  gate, no-award and floor-zero controls, and arithmetic. Lean does
  not prove the reconstructed game or any reported equilibrium.
- **Strongest objection:** one unit retained is an eligibility rule,
  not a source of funds, a sufficient budget for a final order, or a
  buyer choice based on investigated preferences. It changes which
  receipts fund, even when funding on a favored path is unaltered.
- **Empirical evidence:** none added. No inference about buyers or
  lenders, broader market outcomes, mixed equilibria, or Land's
  general claim.

[Registration](../configs/buyer-reserve-funding.json) ·
[Validation](validation.md) ·
[Replay archive](../studies/archives/competition-purpose-cp200-buyer-reserve-funding.zip) ·
[Next experiment](../prompts/200-next-research-step.md)
