# CP159: buying a kit before bidding can reverse the H3 decision

**Exact finite model and analytic boundary, 11 December 2026.**
When the first seller has to pay for a kit even if it loses, the
better H3 action can be to wait. Under zero low-date upkeep, the tested
actions tie at payout weight **8/3** and waiting leads by **1/12** at
weight **3**. The ordinary unit charge removes this reversal in the
registered comparison. This result is for one deviation with rivals
held, not an H3 equilibrium or an empirical observation.

## Change the buyer's actual tie, not just the seller label

[CP158](h3-bid-or-wait.md) tested the second seller, who already owned
a usable kit. This [registered comparison](../configs/h3-kit-at-risk.json)
keeps the same base-declaration history: H1 pays f1 and H2 pays f2.
At H3 f1 has 2 cash and no kit. It can buy a one-unit kit and submit
a floor/base bid, or wait without a kit purchase. The earlier incumbent
withdraws as before; f2 and f3 hold their floor/base bids. No one borrows.
The kit is paid for before the award; base inputs are paid after
selection if f1 delivers.

| f1 decision and actual H3 payee | Probability of each named receipt | f1 cash and kit at H3 close |
| --- | ---: | --- |
| Bid and f1 paid | 1/3 | 2 cash, kit on its last usable date |
| Bid and f2 or f3 paid | 1/3 each | 0 cash, kit on its last usable date |
| Wait and f2 or f3 paid | 1/2 each | 1 cash, no kit |

In both shared f2/f3-paid histories the first seller's physical
continuation bank changes. At L charge zero, waiting at H3 lets it
retire at L and distribute that remaining one unit. Losing the bid
leaves nothing to distribute. With a unit L charge, the retained
unit is used for upkeep before retirement; the seller that lost with
zero cash defaults. These are distinct statuses even if both owner
payouts are zero.

## Joint continuation, objective and coverage

Both entrants may wait or attempt retirement on L before the common
H5 funding draw. Rebuild both demand branches after every joint L
choice. H5 keeps the original one-unit charge, held fresh f5
floor/base if funded, and the original single award and refund rule.
A failed selection refunds rather than giving the order to a different
seller. Each complete pure H5 strategy assigns a **joint** best response
at every public state, including off-path and zero-probability draws.
The L responses are checked against that same strategy. Distinct,
observable H3 choices can have different downstream strategies.
Actual receipt weights are used for expectations; counts of compatible
strategies are not probabilities.

Score is feasible productive capacity, plus the seller's weight on
its own paid extra, plus `λ` times actual owner distributions. H3
discounts L by 3/4 and H5 by 9/16. The exact grid uses charges 0/1,
funding probability `p` of 0, 1/2 or 1, payout weights 0, 2/13, 1/5,
3/13, 4/5, 2, 8/3 and 3, and own extra weights 0 or 3 for f1
(f2 fixed at 0). Bidding wins across all compatible comparisons
in **84 of 96** rows, ties in **6** and loses in **6**. Four rows
retain multiple differences; they all favor bidding. The minimum
is −1/12 and maximum 17/12 across the registered grid.

The two focal purpose weights are identical here. After the L aging
step f1 has no kit and at most 2 cash whenever it can still act at
H5. A new kit, base inputs and the paid extra need at least 3. No
registered f1 path delivers a paid extra, so raising its value cannot
change either focal action score. This is a feasibility guard, not a
claim that purpose has no effect in better-funded histories.

## Worked case and high-payout boundary

At zero L charge and `p=1/2`:

| Payout weight | f1 score if bidding | f1 score if waiting | Bid minus wait |
| ---: | ---: | ---: | ---: |
| 4/5 | 16/15 | 3/5 | 7/15 |
| 8/3 | 2 | 2 | 0 |
| 3 | 13/6 | 9/4 | −1/12 |

For `λ ≥ 2` the high-payout comparison follows from the model's
wallet bounds, not interpolation. If f1 pays for the kit and wins
H3, it has H3 capacity 2. At zero L charge it can retire at L for
2 cash. Waiting through L yields zero L capacity after aging;
its H5 score is at most `λ` (it can retire for one unit after
H5 upkeep, or have at most 2 capacity with no paid extra or cap
sweep). Discounting makes the L retirement strictly better for
any funding probability. If f1 bids but loses, it has no payout
or capacity. If it waits instead at H3, it can distribute its one
remaining unit at L; waiting beyond L cannot earn a positive
payout or capacity because H5 upkeep consumes that unit.

Thus for zero L charge, bidding scores `2/3 + λ/2`, while
waiting scores `3λ/4`. Its difference is `2/3 − λ/4`: at
weight 3 the higher owner distribution from waiting outweighs the
one-in-three chance of capacity. With the ordinary unit L charge,
the waiting wallet is consumed and the paid bid distributes one
unit at L. Its high-payout difference becomes `2/3 + λ/4`; at
weight 3 this is 17/12. The high-valuation argument is conditional
on the exact same held profiles and verified wallet rules and does
not infer a continuous comparison below the stated range.

**Strongest objection.** Each comparison holds the other two H3
bidders fixed. It cannot say which of the initially matched options
f2 would make if f1 were itself allowed to skip the award. Nor is
payout weight measured, capacity equivalent to profit, or a change
in paid work evidence of a change in motive.

## Reproduction and checked scope

Run `python3 studies/verify.py manifest`, both Python archive shards,
then `python3 formal/verify.py` and `python3 studies/verify.py lean`.
The original CP158 report and 48 CP157 base bid cells replay exactly.
The new continuation banks use 1,420 bookings: 5 H3 receipts, 40 L profiles, 80 H5
cells, 460 action pairs, 592 tickets and 66 selected refunds. Across
the registered case grid, 200,760 conditional complete H5 assignments
are evaluated. An independent direct wallet reconstructs the canonical
full H5 bank and all 96 score/extra support rows. Seven Python
controls and nine Lean 4.19.0 declarations check exact scope, cases
and local arithmetic, not the solver's general correctness or any
field claim.

[Next: let both focal entrants choose at H3](../prompts/159-next-research-step.md).
