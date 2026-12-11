# CP154: two funded bidders cannot both take the same order

**Exact finite model and analytic boundary, 11 December 2026.** A one-unit
reduction in low-date upkeep lets both entrants finance the same later
tender. Optimized separately against the held fresh bidder, each can
score 1 in expected closing capacity. If both instead submit their
best floor bids on the same tender, each scores **2/3**, not 1.
The original CP153 separation is valid for its one-unit charge;
it does not extend to the zero-charge control in this history.

## One actual history, not two stitched wins

The [prospective registration](../configs/shared-h5-award.json) keeps
CP153's paid H1 recipient f1 and paid H2 recipient f2, including both
original incumbent declarations. At H3 the anchor is the floor/base
profile with f1 actually paid and f2 and prescribed f3 losing. The
first entrant starts H3 with 2 cash, buys the kit and pays 1 for
inputs, collects 3, then pays 1 in upkeep. It closes H3 with 2 cash
and a kit on its last usable date. The second entrant starts H3 with
3 cash and a last-date kit; it loses, does not pay for production and
pays 1 in upkeep. It closes H3 with 2 cash and no kit.

Both wait through the low-demand date L; f4 declines. Both kits are
gone by H5. With ordinary L upkeep both have **1 cash** at H5, below
the two units needed for kit plus base. With zero L upkeep both have
**2 cash** and can submit funded floor or premium offers but cannot
also fund the extra work. No one borrows. H5 upkeep remains **one**
in both arms, even if demand is dry or a seller formally retires.

In the funded H5 arm, fresh f5 joins, buys a kit, and offers and
completes base at the floor. All other surviving rivals wait.
The two focal entrants choose simultaneously from the complete
inherited feasible menus; these menus do not depend on their purpose
weights. They see whether H5 is funded before choosing. Equal lowest
offers share one award uniformly. A selected failure refunds the
buyer and never awards the order again.

## Exact support in the observed funded branch

At L charge zero an entrant can buy a kit and deliver base. If
selected, it closes H5 with 2 cash and a usable kit, giving 2 units of
closing capacity. With both focal entrants at the floor, it is selected
one time in three; with only one focal floor, that entrant ties only
f5 and is selected half the time. A rival that offers the floor but
would fail still counts in the award lottery. Each entrant can instead
retire, pay the unchanged H5 charge, and distribute **1** to its owner.
Retiring is worth `lambda` in the H5 score. All actions besides floor/base
and retirement earn zero own capacity and payout; floor/base can always
earn positive expected capacity in the funded branch. Neither can
afford a paid add-on, so weights 0 and 3 give the same support here.

| Pure pair | Exactly when it is supported |
| --- | --- |
| Both bid floor/base | `lambda ≤ 2/3` |
| Either bids floor/base, other retires | `2/3 ≤ lambda ≤ 1` |
| Both retire | `lambda ≥ 1` |

The rows overlap at endpoint ties. “Both retire” refers to the two
focal firms: the held f5 still makes the floor offer. The thresholds
follow from the two unilateral comparisons `2/3 vs lambda` and
`1 vs lambda`; the literal replay checks every underlying payoff tuple,
not only the displayed parameter probes.

**Worked example.** At payout weight **4/5**, an entrant wants to bid
if the other retires (score 1 vs 4/5), but wants to retire if the other
bids (score 2/3 vs 4/5). Either opposite pair is supported. It would
be wrong to assign both entrants the solo optimum of 1: the two solo
comparisons each assume that the other entrant is not at the floor.
When both bid, the only actual tickets pay f1, f2, or f5, each with
probability 1/3 and only one recipient.

**Controls.** At L charge one, waiting or retirement with 1 cash
yields zero terminal capacity and no owner distribution after H5
upkeep. In the funded arm, buying the kit alone is legal, but exhausts
cash and defaults; it still earns zero score. Every feasible pair is
tied. In the dry arm there are no bids or kit purchases. At L charge
zero in that dry arm, both retire for any positive payout weight; at
zero, both wait and retire remain tied. There is no payout assigned to
a retained operating balance.

## What was checked

- The entire original CP153 report was reproduced byte for byte.
  The new check retained 236 original H3 tickets, 48 selected refunds
  and 472 matched L continuations across both original declarations.
  The H3 anchor for the H5 solve is one paid history, not a combination
  of outcomes sampled from different histories.
- In the eight charge/demand/declaration cells, 132 action pairs and
  188 H5 award/no-order tickets preserve named recipients; 28 selected
  failures refund without reaward. Exact ledger replay and independently
  written wallet arithmetic agree on all entries and 320 pure-support
  comparisons. There are 1,652 booked calls in the new comparison,
  excluding the separately repeated historical CP153 verifier.
- Eight Lean 4.19.0 declarations check the isolated spending arithmetic,
  rationally scaled response conditions, one-recipient capacity and
  the worked case. They do not prove the Python replay, earlier play, or
  an empirical relationship.

**Boundary.** The arrivals, f5 bid, earlier choices and the two
entrants' waiting at L are prescribed. This is a conditional H5 game,
not an equilibrium of the earlier dates, a prediction of which pair
plays, evidence of motives, a field estimate of upkeep, or an answer
about survival. [Next task](../prompts/154-next-research-step.md).

Reproduce using `python3 studies/verify.py manifest`, both Python
archive shards (`python3 studies/verify.py python --archive-shard early`
and `python3 studies/verify.py python --archive-shard late`),
`python3 formal/verify.py`, and `python3 studies/verify.py lean`.
