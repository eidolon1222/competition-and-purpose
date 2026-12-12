# CP199: Fund later work based on what was actually delivered

**Question.** Could the differences between the material and purpose
objectives in [CP198](joint-fee-funding-early-prices.md) be an artifact
of giving every receipt the same chance of a later funded order?

**Result.** No change in pure early support, even when the two odds can
differ arbitrarily. In these registered cash states and menus, both
outer sellers still bid 3. The middle seller bids base at 3 under the
material objective and extra at 3 under the purpose objective, with
either service charge. These outcomes are uniquely and strictly pure.
Five off-support comparisons do change sign. The null result is about
the early **profile**, not every incentive or late action.

## Shared rule and exact coverage

At fee 1/6 and service charge 0 or 1, the buyer announces two funding
probabilities before H3. A receipt that actually pays f2 for extra
work gets pE. A paid base job, any other seller's award, a losing extra
bid, and no award all get pN. The actual award is disclosed before L;
funding is only realized before H5. Neither objective gets a different
menu, cash, fee, discount, announcement, or preference-based award.
The old 69 named receipts cover 45 early profiles; 13 receipts trigger
pE and 56 trigger pN. These are counts, not receipt frequencies.

We recompute the weight-0 and weight-3 L subgames from the pinned
settlement bank using exact fractions. L choices remain compatible with
whole H5 selectors, including names with zero probability at the
endpoints. Shared lower-level continuation values are unique on each
local affine hull, even when selections tie. Each odds axis has seven
point strata and six open intervals, with roots 48/229, 1/3, 80/223,
40/79 and 3/4. The Cartesian product covers 169 disjoint strata, not just
a grid of probes. On each, every early score is affine in pN and pE.
Every unilateral comparison is bounded at the closure corners. The
canonical solver's half-plane intersection and the oracle's separate
intersection test retain only feasible sets meeting the relative
interior of their own stratum. In this run no clipping was needed:
strict closure inequalities already certified every candidate.

| Objective | Charge | Pure early profile (f1, f2, f3) | Minimum loss from deviating |
| --- | ---: | --- | ---: |
| Material | 0 | bid3, base3, bid3 | 7/40 |
| Material | 1 | bid3, base3, bid3 | 1/5 |
| Purpose | 0 | bid3, extra3, bid3 | 7/15 |
| Purpose | 1 | bid3, extra3, bid3 | 331/640 |

Across each arm's entire square, one and the same profitable move
excludes each of the 44 other profiles (176 exclusions total). The
independent solver reconstructs the L law and H3 award weights from
the same frozen inputs, then takes direct corner extrema rather than
coefficient endpoint bounds. It matches all 676 arm-strata, all affine
score and support digests, and all 61 strict within-stratum sign
crossing memberships. These 61 memberships are not 61 unique moves:
they come from five undirected comparisons, none incident to a pure
early profile. The 60 exact CP196 diagonal controls recover all H3
coefficients, signed gains and complete L selector digests. Both fixed
fee worked rows from CP198 match, including the off-support root
656/687. CP199 made no new physical bookings.

## Worked example: paying for observed extra work can tilt a material bid

Let both outer sellers wait and set the service charge to 1. A sole
middle bid of base at 3 and extra at 4 both leave the seller with cash
4 because providing the extra uses the extra unit of price. The
buyer's H3 dividend falls from 1 to 0; these are not identical tickets.
At pN,pE above 3/4, the seller's material score is 103/40 + (3/10)pN
for base and 103/40 + (3/10)pE for extra. Rewarding qualifying work
with pN=4/5 and pE=9/10 raises extra's relative score by 3/100.
Swapping those two odds changes the gain to −3/100. At their common
midpoint of 17/20 the bids tie. With either rule an outer seller has
an incentive to enter, so neither of these profiles is a pure early
outcome.

At the supported price-3 profile, the purpose seller is actually paid
for extra only one third of the time (the named tie lottery), not on
every extra bid. Its funding probability is (2pN+pE)/3; under the
material profile it is pN. For the charge-0 purpose seller facing two
price-3 rivals, the extra-over-base score gap is 693/640 at the most
favorable reward corner (pN,pE)=(0,1), compared with 369/640 at the
opposite corner. Different odds move incentives without flipping
the decision.

## Evidence and limits

- **Lean 4.19.0:** eight local declarations check the paid-receipt
  trigger, equal-odds control, integer positivity transfer,
  endpoint arithmetic, and enumeration counts. They do not certify
  the Python ledger or prove the market equilibrium.
- **Exact model evidence:** the pure H3 result above holds for the
  registered game, frozen fee, cash, objectives, menus, two charges,
  and public information. No conclusion about mixed behavior, other
  prices, longer-horizon entry, or equilibrium selection outside it.
- **Strongest objection:** who finances the extra chance is assumed,
  and only f2's realized paid extra triggers it. In the worked
  switch the buyer pays more without a stated financing rule. The
  change in material bidding is a direct contingent incentive, not
  evidence of f2's motive or a history of purposeful firms winning.
- **Empirical evidence:** none added. No inference about lenders,
  buyer behavior, or Land's broad selection claim. Prior administrative
  invoice records do not measure this mechanism.

The [registration](../configs/receipt-conditioned-funding.json),
[validation](validation.md), [replay archive](../studies/archives/competition-purpose-cp199-receipt-conditioned-funding.zip)
and [next experiment](../prompts/199-next-research-step.md) contain
the scope and exact arithmetic.
