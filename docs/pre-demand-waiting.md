# CP155: who waits before knowing whether another order will arrive?

**Exact finite model and analytic boundary, 11 December 2026.** In
[CP154](shared-h5-award.md), both entrants had already waited. If a
funded H5 order arrived, there was a range of payout weights at which
either could take the only focal bidding role. Reopen the earlier
waiting decision and that later multiplicity is off path in the same
case: both entrants instead retire before seeing demand. At a lower
payout weight, the choice of which entrant waits can itself have two
pure outcomes. The distinction is between alternative early actions
under one continuation plan and a choice between different later
continuation plans.

## Matched public game

The [prospective registration](../configs/pre-demand-waiting.json)
keeps the same named H3 ticket under both inherited H1 declarations:
f1 was actually paid; f2 and f3 lost. At the end of H3 each has 2
cash; f1 has one kit date left, f2 has no kit. Both now choose wait
or retire on L before observing whether H5 is funded. They know its
stipulated common probability `p`. The two inherited L charges are
one unit or zero, with the same kit aging. All other terms, including
H5 upkeep of one, age/cap rules, and held f5 floor bid when funded, are
unchanged. No one borrows.

L retirement pays the cash actually left after the charge. H5
retirement pays after its own one-unit charge. Measure closing capacity
and actual paid add-ons separately from owner distributions. Each date
scores capacity plus `w` times own paid extra plus `lambda` times
owner distribution; L discounts H5 by 3/4. The retained physical menus
do not depend on these weights. At H5 an already retired seller has
only the inactive outcome and no new payout. Minimum-price tickets
still identify at most one paid firm. Selected failure means refund,
not reassignment.

## Supported decisions, before the draw

For H5, keep every pure mutual best response in each of the four
public L action pairs and each of the two demand outcomes. A complete
continuation assignment picks a **joint** pair at every such state,
including off-path states and hypothetical zero-probability draws.
The latter have zero weight in expected payoffs. Evaluate each L
deviation against the continuation prescribed for the resulting
history. An assignment can support several L pairs. Its count is not
a probability of a particular outcome.

For **zero L charge**, let `b=2p/(5+3p)` and `a=3p/(5+3p)`.
The pure L support is the same under every complete pure H5
assignment:

| L pair | Exactly when supported |
| --- | --- |
| Both wait | `lambda ≤ b` |
| Either waits, the other retires | `b ≤ lambda ≤ a` |
| Both retire | `lambda ≥ a` |

Bounds are inclusive and can overlap. At `p=lambda=0` all four L
pairs remain supported. Under **unit L charge**, each waiter has one
cash and no kit for H5. Its H5 capacity and actual owner payout are
zero regardless of the legal continuation. Thus at any positive
payout weight both retire on L, collecting one unit each; at zero
all four early pairs tie.

**Worked example.** With a 1/2 chance of funding and payout weight
1/5, retirement now scores **2/5**. Waiting when the other retires
scores **9/20**: if funded, the lone waiter ties f5 and expects one
capacity unit; if dry, retiring at H5 pays one unit. Waiting when the
other waits scores only **13/40**: a funded order has three equal
named tickets, so own expected capacity is 2/3. Either entrant can
wait while the other retires, in the *same* complete continuation
assignment. The exact early tie points are **2/13** and **3/13**.

At payout weight **4/5**, the funded both-waiting H5 game from CP154
still has its two opposite bidding pairs. Both complete H5 assignments
instead support **both entrants retiring at L**. Retirement pays
2 before seeing demand (score **8/5**); even the strongest waiting
continuation can score only **27/40** at `p=1/2`. H5 multiplicity
does not determine the earlier decision.

## Why the boundaries hold beyond the probe grid

With zero L charge and `lambda ≤ a ≤ 3/8 < 2/3`, the funded
both-active H5 continuation uniquely bids floor/base on both sides.
If only one entrant waits, its funded best response achieves
capacity 1 against f5. In the dry arm, optimal active continuation is
worth `lambda` (ties at zero). The L wait scores against wait and
against retire are consequently
`(3/4)((1-p)lambda + 2p/3)` and
`(3/4)((1-p)lambda + p)`, compared with early retirement `2lambda`.
Both margins are weak at precisely the displayed cutoffs. The whole
payoff matrix, including feasible nonwinning and failed quotes, is
checked against these terminal score ingredients.

For `a < lambda ≤ 1`, every supported funded continuation gives
each active entrant at most 1, including the opposite H5 pairs. Dry
gives at most `lambda`. The solo-wait bound is therefore already
strictly below early retirement. For `lambda > 1`, all terminal
payoffs are at most `lambda`, so discounted waiting cannot match
`2lambda`. This reasoning is about a funded/dry pair of public
subgames under this fixed prefix, not an extrapolation from anchors
or a claim about a market-wide equilibrium.

## What was checked

- Reproduced the exact CP154 report and all eight of its both-waiting
  cells. The new comparison used 618 booked calls excluding that
  separately rerun parent; it replayed 16 low-date profiles, 32 H5
  cells, 196 H5 action pairs, 260 named award/no-order tickets and 32
  selected refunds. No refund pays a runner-up.
- Exact grouped payoff enumeration retains joint action-assignment
  multiplicities. An independent wallet solver visited all **706,728**
  complete assignments across **1,088** registered comparisons;
  every raw H5 payoff, support count and assignment histogram agrees.
  No registered comparison had different union and intersection of
  supported L pairs. A synthetic negative control confirms the solver
  can detect such a difference when one is present.
- Seven focused tests and nine Lean 4.19.0 declarations check the
  published examples, scaled arithmetic and upper bounds. Lean does
  not prove the Python replay or the broader economic model.

**Boundary.** The CP155 prefix is still one actual H3 receipt. The
third bidder's rule, the p distribution and payout weights are
stipulated. We do not rank earlier bids, identify motives, select
between supported equilibria, solve mixed strategies or estimate
real persistence, market welfare or survival. [Next task](../prompts/155-next-research-step.md).

Reproduce with `python3 studies/verify.py manifest`, both Python
archive shards (`python3 studies/verify.py python --archive-shard early`
and `python3 studies/verify.py python --archive-shard late`),
`python3 formal/verify.py`, and `python3 studies/verify.py lean`.
