# CP128: Winning every tender can still leave nothing for the add-on

**Question (H2).** Does regular demand remove the original supplier's
problem, or can it survive while costly purpose disappears? Under the
[registered market](continuing-tender-design.md), if every sale the
original supplier completes clears at 3, it can sustain base service on
a prescribed winning path, but it cannot pay for costly add-ons
indefinitely. This is a pathwise budget result, not a rival strategy
or a conclusion about Land's general argument.

## One full H,H,H,L block

Take a surviving original supplier from the first willing date after
a low date. A kit lasts the purchase date and the next date and cannot
be bought on L. In particular any kit bought on the last H has expired
at the end of L, so no kit is carried into this boundary. The original
tag receives no founder reset. Maintenance is one each date, after
receipts. Failed/no-order/losing dates pay no supplier receipt.
An exit, drip into debt, or replacement by another firm cannot count
as completing the block with the same tag.

For the three H dates let **k** be the tag's completed sales, **p** the
number of those sold at 4 rather than 3, and **q** actual costly
add-on input spend. Write **a = 1** if the sales mask has an adjacent
pair and **a = 0** otherwise. The minimum kit plus base cost before
liquidity tests is **2k − a**. One kit costs 1 and makes each covered
base unit cost 1 instead of 3. A singleton can buy a kit and produce
for 2; two adjacent sales can share one kit and cost 3. At most one
pair can share in three dates, and nonadjacent H1/H3 sales need
separate kits or a more expensive ordinary base. Superfluous kits,
failure and distributions never increase the cash available.

| Tag's completed H dates | Least kit + base cost | Cash lost at floor prices, before add-ons and sweeps |
| --- | ---: | ---: |
| None | 0 | 4 |
| Any one | 2 | 3 |
| Two adjacent | 3 | 1 |
| H1 and H3 only | 4 | 2 |
| All three | 5 | 0 |

Subtract the floor revenue 3k from input cost plus four upkeep units.
For any surviving full block, with opening and closing retained cash
B and B′:

**B′ + q + (3 − k) + (1 − a) ≤ B + p.**

This bound is not a claim that one can afford every cost-minimizing
mask up front. It can be summed across full blocks: intermediate cash
cancels, so total costly spend plus missed sales and the extra
nonadjacency deficit cannot exceed opening cash plus total premiums
minus closing cash. At all-floor receipts, only finitely many unit-cost
add-ons and missed H sales can occur on a path that survives forever.
The starting budget at the registered H1 seed is 3. After any paid L,
it is at most 3 under cap 4 or 7 under cap 8. Starting in another public
phase adds only a finite prefix. In particular base-only survival is
not ruled out, and there is no need to postulate a long losing streak
to rule out **positive-frequency costly add-ons at all-floor prices**.

## The boundary can be attained without a survival claim

Start with 3, buy a kit on H1 and H3, and complete all three sales.
At price 3 with no add-on the closing cash is **3, 4, 4, 3**.
Receiving 3 on all three sales but making a costly H1 add-on instead
closes **2, 3, 3, 2** for this one block. Receive 4 just on H1 and
spend 1 on that add-on, and the original **3, 4, 4, 3** returns.
The zero-cost add-on control can also preserve that base cash path;
it does not satisfy the costly endpoint. With opening cash 2, the
promised higher payment cannot finance H1 kit and both inputs before
settlement. An instruction to complete is not a completed sale.

The earlier [ledger](continuing-tender-ledger.md) separately has a
funded price-4 competitor tying the tag in H1 and a funded price-3
newcomer undercutting it. With simultaneous lowest-feasible-price
selection and no reoffer to a loser, a successful price-4 tag sale
requires **no other feasible price-3 offer** on that date, even if a
floor winner would have failed to produce. A premium can occur in
a genuine contest at price 4; it does not mean competition was
absent. A repeated premium witness with prescribed actions is not
evidence that it is sustainable against supported rival responses.

## Decision: no full-market solver yet

**Strongest objection.** Strategic waiting or deferred entry might let
the tag keep earning premiums; the model does not compel every fresh
founder to bid at 3. A seed of 3 can afford a kit and base work. If it
buys the kit and loses, it closes with 1 and usable equipment; buying
the same kit and not bidding has that same immediate physical
position. If a funded bid wins it can improve that position, but also
changes other firms' cash and subsequent play. Affordability and a
promising one-date deviation do not establish that all best responses
make floor bids on enough H dates to force exit or remove the premiums.

A future full state would need phase, tag identity and motive, every
open firm's spendable cash and live kit, funded entry/decline and closed
identities represented consistently, lender-free settlement and
a public tie/failed-delivery stage. The analytical population upper
bound is 12 active firms before close at cap 4 and 20 at cap 8.
A loose action box for that many **admitted firms on H** has 11
plans/person (withdrawal, or kit/no kit combined with idle or four
price/bundle options): 11^12 or 11^20 profiles before tie, completion
and entry choices. These are upper box sizes, not reachable counts
or a proof of computational impossibility. No certified small
reachability/deviation representation or budget is in hand; do not
guess a best-response distribution and fill the gap with a solver.
[Next decision](../prompts/128-next-research-step.md).

**Verification.** The [archive](../studies/archives/competition-purpose-cp128-cycle-margin.zip)
contains 64 mask pairs (40 legal), 10 minimizing purchase masks
counted across sales patterns, seven held paths, 41 dated rows
including the unfunded prefix, and ten surviving full blocks. The
independent implementation matches all of them. Seven Lean
declarations check mask cost, the surviving-cycle inequality and
its telescope at fixed identity and cash premises. They do not prove
Python refinement, uniform best responses, behavior of new firms, or
an empirical survival or adoption rate. LR01 ends after two tenders;
E01 contains payer-quarters, not linked supplier histories.
