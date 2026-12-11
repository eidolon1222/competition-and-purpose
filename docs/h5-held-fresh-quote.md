# CP163: a higher fresh quote in the final tender changes receipts, not early choices

**Finite finding.** If the fresh H5 entrant holds 4 rather than 3, some
focal premium offers can actually be selected and, on declared failure,
refund 4. In all eight registered settings that late change leaves the
supported early H3 strategies unchanged. It does not leave their scores,
the chances of paid work, or all cash flows unchanged.

## Matched design

The [prospective registration](../configs/h5-held-fresh-quote.json) uses the
exact [CP162 H3 premium anchor](h3-held-fresh-quote.md): the same H1 payment
to f1, H2 payment to f2, old incumbent withdrawal, and H3 fresh f3 equipped
quote 4. All six H3 moves and eight actual award histories are retained.
At H3 f1 chooses B (buy kit, bid 3 and deliver) or W (wait). f2 chooses
B (bid 3 and deliver base), A (same price, physically spend one more input
only when paid to deliver the extra), or W. At L both wait or retire under
charge 0 or 1. Observe final tender funding only after L choices, with
stipulated probability 1/2.

Only the funded H5 fresh entrant f5's quote changes. It spends 1 for the
kit from the same seed of 3; its base costs 1. The buyer has 4 available
to escrow either admissible price; the household pays 4 for actual
completion only. Keep the same physical H5 menus: wait, retire, kit,
price 3 or 4, deliver/fail, and a paid extra when affordable. Both score
arms have the same menu. f1 has at most 2 cash/no kit when active at H5,
so it still cannot fund an extra. The score per date is capacity plus
own weight times actual paid extra plus λ times actual owner distributions
(not retained cash), with L and H5 discounted by 3/4 and 9/16. Compare
λ = 4/5 and 3, charges 0/1, and weights (0,0) or (0,3).

## The award and refund control

A funded focal price 3 excludes f5 quoting 4. If the lowest price is
4, f5 ties with every eligible focal premium, not with a bidder that
abstained or failed to fund its offer. If everyone else waits, f5 wins
alone: wholesale moves from 3 to 4, f5 closing cash moves from 3 to 4,
and the buyer's owner distribution falls from 1 to 0. The buyer
still closes with 4. No quote is itself a payment.

In one off-path premium test, after H3 paid f1 and both focal firms
waited at zero L charge, both can quote 4 at H5. f1 commits to deliver,
f2 to fail if selected, and f5 delivers. At held fresh quote 4 there are
three equal tickets. On f2's ticket the buyer's escrow is refunded by
4, with no wholesale, no retail sale and **no reassignment**. f5 still
has only its own 1/3 winning ticket. At fresh quote 3, f5 would win
certainly at 3 against those two premium bids. The complete comparison
rebooks actual selections and payments; **121 versus 230** are counts of
refund tickets over all checked action pairs including unplayed paths,
not refund probabilities or market incidence.

## What changes in supported play

Every eligible complete pure continuation supports BB in the material
arm and BA in the purpose-weighted arm at both fresh quotes. All eight
paired settings have the same support, no missing H5 pure continuation,
no rejected L assignment and no empty H3 support. Different complete
assignments and multiplicities are retained; they are not probabilities
over behavior.

The worked zero-charge, λ = 4/5 purpose-weighted case separates scores
from choices. Hold H3 at BA. f2's score rises from **1159/320 to 1249/320**,
a **9/32** gain. On the half of H3 tickets paid to f2, it can wait; with a
funded H5 order (chance 1/2), f2's kit, floor-price and extra plan ties
with f5 at 3 but wins outright against f5 at 4. The conditional H5 score
moves from 3 to 5: capacity 3/2 to 2, paid extra chance 1/2 to 1 with
weight 3. This gives (9/16) × (1/2) × (1/2) × (5 − 3). Over the whole H3
profile, paid H5 extra rises from **1/8 to 1/4**; H3 paid extra remains
1/2. f2's L and H5 owner distributions are unchanged in this comparison.
The purpose BA-over-BB margin itself rises by **9/128**, not 9/32,
because BB also benefits from the changed H5 odds. In the matched
material case at λ = 4/5, f2's supported BB score stays **23/10**; the
higher fresh quote need not improve the supported payoff.

## Verification and limitations

Full CP162 native report and ticket replay matches its frozen source
bytes. The quote-3 anchor matches all eight selected CP162 rows and
the normalized bank; the premium rebooks all H3 and L states and
matches all 64 dry H5 cells and all 128 physical action menus. Each
arm has 128 cells and 794 H5 pairs. The new arm checks 1,024 actual
tickets including 230 refunds, using 2,644 new bookings and 18,927
complete conditional products, 48 roster products and eight compact
H3 products. Baseline replay is reported separately. An independent
direct wallet and strategy solver matches all 16 rows, both raw and
dated-metric digests and the full new quote's cash settlement digest.
The [archive registry](../studies/archives.json) pins reports, both
implementations, exact traces, Lean and audit.

Seven Lean 4.19.0 declarations check local minimum quote, escrow,
conditional cash and worked score arithmetic. They do not prove the
Python implementation, the complete strategic game or field behavior.
The strongest objection is that f5 may prefer to quote 3 and win more
often, which the model deliberately does not solve. No empirical
claims, survival results, estimates of motives, welfare conclusion or
fully strategic market equilibrium follow.
