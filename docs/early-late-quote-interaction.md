# CP164: an early and a late price can change different decisions

**Exact finite model, not empirical evidence.** CP164 completes the
requested [early-by-late comparison](../prompts/163-next-research-step.md).
H3 is the early funded tender, L its following low-demand date, and H5
the final date. The quotes are the prices asked by the new, equipped
seller at each tender. Each may be 3 (floor) or 4 (premium), while the
two focal sellers have the same opportunities within each stored
history. A buyer accepts the cheapest available offers and if tied,
one is selected uniformly. A chosen failure is refunded, not passed
on to another supplier.

At H3, B means bid for base work at 3, A means bid at that same price
and actually add work if paid, and W means wait. Only f2 has the
eligible A action on this prefix; it inherits a last-use kit. The same
H1 f1 and H2 f2 base receipts and the H3 incumbent's withdrawal are
fixed across the arms. Low-date charge is 0 or 1, high final demand is
a stipulated 1/2, payout weight λ is 4/5 or 3, and own extra-work
weight is zero for f1 and zero or 3 for f2. The score is capability
plus weighted actual paid extra plus weighted actual owner payouts,
discounted by 1, 3/4 and 9/16 at H3, L and H5. Retained cash is not a
payout. There is no credit.

## The later price did not move the early choice in these cases

All complete pure contingent selections agree on the supported
early profile in every registered cell. With f2's material objective
the profile is BB, with its purpose objective it is BA, except
with charge zero and λ=3 at H3 price 3: f1 waits (WB or WA).
At that boundary f1's score for bidding minus waiting is −1/12
under either final quote; if the H3 quote is 4, the same comparison
is +1 under either final quote. This holds against f2's base and
its extra, not just against the selected reply. Waiting at H3 is
not next-date retirement or firm exit. No λ=8/3 cell is asserted here.

## The incentive for extra work still changes

For λ=4/5 and f2 extra-work weight 3, the numbers below are f2's
early extra-bid score minus its early base-bid score, holding f1 at
its bid. Both choices have the same early price. The contrast is
within a complete selection, not a probability on selections.

| Low-date charge | H3=3, H5=3 | H3=3, H5=4 | H3=4, H5=3 | H3=4, H5=4 | Difference of late effects |
|---|---:|---:|---:|---:|---:|
| 0 | 281/320 | 37/40 | 843/640 | 111/80 | +3/128 |
| 1 | 23/32 | 17/32 | 69/64 | 51/64 | −3/32 |

**Worked zero-charge case.** At H3=3, f2's extra-bid score goes
from 1351/480 to 1441/480 when the H5 quote rises, a gain of 3/16.
Its base-bid score goes from 1859/960 to 997/480, a gain of 9/64.
Thus the *extra-bid advantage*, not the extra-bid score, rises by
3/64. For either early action, f2's final paid-extra mass rises
from 1/12 to 1/6 and its expected L/H5 owner payouts are unchanged
within the matched price comparison. The discounted extra-work
term rises by 9/64 for both. The extra-bid path also gains 3/64
in discounted capability; the base-bid path does not. At H3=4
the extra-bid advantage rises by 9/128; subtracting 3/64 gives
the interaction +3/128. With charge 1, the later premium instead
helps the base comparison more: the advantages fall by 3/16
and 9/32, so the interaction is −3/32. All four margins in that row
remain positive. The corresponding material comparisons do not
acquire a late-price interaction.

**Adverse off-path control.** With both sellers offering a price-4
final contract, f1 delivering and f2 failing if selected, the
held final price-4 entrant shares the tie with both. On f2's
one-third ticket it is selected but receives no wholesale payment;
all four units return to the buyer, no retail is recorded, and
the bidder is not replaced on that ticket. The fresh bidder's
payment on its *separate* ticket is not a rescue. Dry controls
match exactly. When the fresh seller alone takes the order, raising
its price from 3 to 4 moves one unit from the buyer-owner payout
to the fresh firm's retained cash, with buyer closing cash still 4.

## Verification and boundaries

The three old arms are reproduced by full recursive CP163→CP162→CP161
native replay plus a direct independent wallet and strategy solver.
History keys include H3 profile and its actual paid recipient; no
cross-H3 copy based on payee name. The new arm visits all 13 H3 paid
histories, 208 H5 cells (104 dry identical) and 1,059 H5 focal action
pairs. It retains 1,323 named tickets, 264 refunds (138 floor and
126 premium), 3,395 new bookings, and 24,447 conditional, 48 roster,
8 compressed H3 and 168 interval-operation counts. Counts describe
enumeration, not event likelihood. There were no missing pure H5
children, no rejected L selectors, and no empty H3 support in the new
arm. Those are different failure classes and are not silently dropped.
Each selected H5 tender records minimum price, selected and paid
names, actual wholesale or refund, retail, and buyer/fresh balances.
No f1 final paid extra is available in these checked opening states.

Within an arm the reported extrema come from compatible complete
contingent choices; across arms the interval uses uncoupled extrema,
not a shared choice-selection mechanism. All 24 reported interaction
intervals collapse to points here. Lean checks the stated subtraction
bounds and conditional arithmetic, **not** ledger code, enumeration,
behavior or field validity. The strongest objection remains:
the fresh bidders do not optimize, the original orders, liquidity and
probability are held and there is no evidence these objectives are
people's motives. This result is neither a market equilibrium with
optimizing entrants, a long-run survival/welfare result, an empirical
calibration, nor a verdict on Land's general claim.

[Prospective registration](../configs/early-late-quote-interaction.json) ·
[reproduction package](../studies/archives/competition-purpose-cp164-early-late-quote-interaction.zip) ·
[next research step](../prompts/164-next-research-step.md)
