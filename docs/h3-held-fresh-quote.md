# CP162: the third seller's held quote can change who bids

**Finite finding.** Under the same early receipts, menus and H5 entrant,
raising the fixed fresh H3 quote from 3 to 4 eliminates the first seller's
high-payout incentive to wait in this grid. All 16 premium-arm settings support
both focal sellers bidding, under every checked complete contingent selection.
The second seller still offers base under its material score and the paid
extra under its purpose-weighted score. This is a fixed-behavior price
counterfactual, not a prediction of which quote the third seller would choose.

## What was held constant

The exact [CP161 bank](h3-paid-extra.md) uses actual H1 paid f1, H2 paid f2,
the old incumbent withdrawing at H3, and no credit. At H3 f1 opens with 2
units and no kit; buying a kit costs 1 even if it loses. f2 opens with 3
units and an owned last-use kit. f1 chooses B (buy kit, bid 3, deliver) or
W (wait). f2 chooses B (bid 3 and deliver base), A (bid 3, spend one more
input and deliver one extra only when actually paid), or W. f3 buys the
same kit and base-delivers under either held quote. Both score arms have
exactly the same physical options. At H5 the funded fresh entrant f5 still
holds the floor 3; no charge or demand response was altered.

Each date's focal score is capacity plus own weight times actual paid
extra plus λ times actual owner distributions. Retained cash is not
automatically distributed. L and H5 are discounted by 3/4 and 9/16;
funded-H5 chance 1/2 is stipulated. The prospective grid crosses L charge
0 or 1, λ in {1/5, 4/5, 8/3, 3}, and weights (0,0) or (0,3).
For every H3 profile and named receipt, the computation keeps all H5
pure mutual responses at every on/off-path node, each compatible L
response, and complete contingent choices across all six H3 alternatives.
It matches paired scores and counts ties and empty pure support. Counts
are not weights over those choices.

## Award odds and the adverse control

| H3 profile | Actual minimum-price tickets at fresh quote 3 | At fresh quote 4 |
|---|---|---|
| BB or BA | f1, f2, f3 each 1/3 | f1 and f2 each 1/2 |
| BW | f1 and f3 each 1/2 | f1 certain |
| WB or WA | f2 and f3 each 1/2 | f2 certain |
| WW | f3 certain, wholesale 3 | f3 certain, wholesale 4 |

In both arms the fresh quote is admissible and f3 actually funds its kit
and base when paid. A quoted 4 is **not** a 4-unit wholesale transfer if
a focal bidder wins at 3. In WW the premium does settle: f3 closes H3 with
4 rather than 3 cash, the buyer's owner distribution falls from 1 to 0,
and buyer closing cash stays at 4 after the sweep. The household's
payment and the focal cash vector are unchanged. The two H3 closing
books differ only by +1 in f3's bank and −1 in its buyer counterpart's
cumulative owner account for WW. For the other seven shared
profile-recipient histories the H3 postings and balances are identical
(though the offered roster is different). All 128 common premium H5
focal physical cells, including choices, dated outputs, named tickets
and refunds, match the corresponding floor cells. f1's H5 opening had at
most 2 cash and no kit in every active case; no omitted f1 paid-extra
option was made feasible by the quote change.

## Worked comparison and exact support

With charge 0 and λ = 3 under the material score, compare f1's
**bid** BB to **wait** WB while f2 bids. When f3 holds 3, f1's score is
13/6 if it bids versus 9/4 if it waits, a disadvantage of **1/12**.
When f3 holds 4, those scores are 13/4 and 9/4, an advantage of **1**:
f1 no longer risks losing to f3 after sinking the kit cost. In this
example f1's bid value rises by removing the third minimum-price ticket
with zero f1 score, not by inserting new feasible H5 actions. At
λ = 8/3 with charge 0, the base study's bid/wait tie likewise becomes
bid-only in both score arms. The other 12 settings have unchanged
supported H3 profiles. No covered setting has an empty pure solution.

For a separate unchanged-choice control at charge 0 and λ = 4/5, when
f1 bids, the purpose score advantage of f2 offering the paid extra over
base rises from **281/320** to **843/640**. The extra at H3 becomes
actually payable on half rather than a third of tickets. At the premium
f2's expected paid H5 extra is still 1/8 in both profiles; its expected
H5 owner distribution falls from 3/4 to 1/2 when it chooses A, with the
same L distribution. Its expected capacity also falls on a later
funded-but-lost path after it spends the extra, so this is not a
material advantage or merely the value of the H3 extra. The material
score still favors B, despite both choices using the same bid price.

Across the premium grid the smallest f1 bid-over-wait margins against
B, W and A are 1, 43/20 and 1, respectively. For f2, under the material
score the smallest B-minus-A margins conditional on f1 bidding or
waiting are 87/640 and 99/320; under the purpose score the corresponding
A-minus-B margins are 3/8 and 3/4. The preferred f2 move strictly beats
waiting in both cases as well. These are exact differences among
eligible finite selections, not estimated magnitudes.

## Verification and limits

The [frozen protocol](../configs/h3-held-fresh-quote.json) pins the full
CP161 ZIP, reports and trace. The native solver fully replays its
13 H3 and 208 H5 baseline histories, then rebooks 21 complete H3
wallets across the two prices and 128 new-arm H5 cells. The premium
retains 8 H3 receipts, 794 H5 action pairs, 1,036 actual ticket
occurrences and 121 refunds. It visits 41,501 conditional continuation
products, 116 roster products and 30 compact H3 products. It makes
2,499 new deterministic bookings including 37 floor audit bookings;
baseline replay separately accounts for 3,214. Imported historical
source checks are kept intact. The literal independent direct-wallet
solver matches both arms' H3 and fresh wallet projections, all 32 rows
and both raw and dated-metric digests. Source, exact trace, independent
oracle, witnesses and checks are in the [archive registry](../studies/archives.json).

Lean 4.19.0 proves local minimum-price roster facts, stipulated cash
identities and exact worked arithmetic. Those declarations do not
prove the full Python game, endogenous f3 behavior, theory of
competitive selection or an empirical effect. The strongest objection
is that f3 may unilaterally prefer the floor because it wins more often;
the design never allows it to respond. Focal sellers omit other H3
prices, credit, failure strategies and longer horizons. Neither
λ nor demand timing is calibrated. The purpose score is an explicit
model assumption, not a measure of vendors' motives or welfare.
