# CP202: Price competition with an actual buyer budget

**Question.** Once everybody sees how much cash the buyer can spend,
what is actually a best response in the final auction?

**Result.** With cash 1 there is no affordable bid and the fresh
seller retires in every pure outcome. With cash 3 every pure
outcome delivers at price 3. Comparing the same seller states at
cash 4, the lower budget changes prices or seller scores in **14
of 35 states** under either objective. It does not change the
ranges of paid-extra, refund, or fresh-seller award probabilities
across pure outcomes in those matched states. This is a result
about the final auction, not the earlier game.

## Same information, same menus

The public cash and willingness branch are from
[CP201](buyer-cash-carry.md). Cash 1 and 3 open tenders, cash 0
uses the dry rules with fee 1/6, and cash 4 is fully funded.
Opening cash and any grant are observed before making final bids.
Seller capability, four fifths of current owner payouts and one
quarter of retained cash count toward payoff; w=3 adds only actual
paid extra by f2, while w=0 does not. Both weights use the same
menu and physical ledger. Prices above cash are still distinct
attempted actions, but they never enter the cleared tie, post
escrow or earn wholesale payment. An affordable failing bid still
enters that tie and, if selected, returns escrow.

The canonical solver groups rival bids by their lowest **affordable**
quote and its multiplicity. A separate literal solver computes
every joint move and compares each seller against all alternatives
with the other moves fixed. Both enumerate the full named pure
support at cash 1 and 3. At cash 4 the same literal solver
reproduces the CP192 ledger projections for 57 classes: the 45
reachable at cash 4 and 12 more used as matched controls.
At zero or one cash, exact matched dry ledger replays confirm
the buyer's opening balance does not enter seller scores when
no tender opens. No fitted inputs or new observations enter.

| Cash | Reached seller states | Pure profiles per weight, summed | All pure awards |
| --- | ---: | ---: | --- |
| 0 | 35 | 83 | No tender |
| 1 | 44 | 187 | No award |
| 3 | 35 | 115 | Paid at 3, no refunds |
| 4 | 45 | 205 | Paid at 3 or 4, no refunds |

All 318 state/weight arms have pure support and exactly one
complete score vector per arm; different named actions can share
it. None of their supported profiles submits a blocked bid.
At cash 3 the purpose arm has 24 named profiles in which f2 has
probability 1/2 of paid extra, in nine states; the other 91
profiles have zero chance. The material arm never gives f2 paid
extra here. These are counts of possible pure profiles and
conditional tie probabilities, not behavioral frequencies.
An affordable failed bid is legal even though no supported
profile here yields a refund.

## Worked comparison

When the three older sellers have retired, the fresh seller is
alone with 3. At buyer cash 4 it buys a kit, offers base at 4 and
scores 3. At buyer cash 3 it still buys the kit and delivers, but
at price 3; its score drops to 11/4 (capacity 2 plus cash 3/4).
At buyer cash 1 the offer can't be paid. Retiring yields 8/5,
more than buying the kit without being paid (5/4), or waiting
(1/2). At another matched state, older f2 and fresh f5 share a
price-3 tie. The purpose objective makes f2 deliver extra if
selected, so paid extra occurs with probability 1/2, not with
every submitted offer.

A dry tender at the same cash 1 helps separate two effects.
With **zero** dry exit fee, the open and dry cases attain identical
seller score vectors across all 44 states, though 23 states gain
tied named actions under open rules. With the **1/6** dry exit
fee, every state has a different score vector: the fresh seller's
retirement pays less (22/15 instead of 8/5). An open tender can
still incur verification and some tied kit purchases even
when no sale is possible. Equal seller scores do not mean equal
receipts or cash flows.

## Evidence and limits

- **Exact model:** closed pure H5 support and literal best-response
  agreement over the registered terminal states. No score was
  propagated to L or H3, and no mixed support was computed.
- **Lean 4.19.0:** eight audited local claims about affordability,
  accounting and exact score arithmetic, not a proof of the game.
- **Strongest objection:** the tender-open rule at cash 1 and
  the purpose weight are assumptions. This is neither a calibration
  of how buyers behave nor evidence that goal-driven sellers
  survive longer. No new empirical observations.

[Registration](../configs/buyer-budget-pure-support.json) ·
[Validation](validation.md) ·
[Replay archive](../studies/archives/competition-purpose-cp202-buyer-budget-pure-support.zip) ·
[Next experiment](../prompts/202-next-research-step.md)
