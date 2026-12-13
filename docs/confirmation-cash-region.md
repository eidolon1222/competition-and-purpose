# CP220 | Cash can block a beneficial report

**Result inside the modeled game.** Across the full rectangle of
spendable owner cash l ∈ [0,1/4] and report price x ∈ [0,17/96],
a report may be worth buying but physically unaffordable. The
restriction changes which later settlements are attainable. It does
not change any of the 360 directed opening deviation sign sets per
objective, or the unique strict pure opening. All three still bid 3;
the middle seller offers base at weight 0 and extra at weight 3.
No positive-mass pure continuation gap was found in the covered game.

## Matched treatment and result

All three owners start with 1/4 each at every history. Only the
actual paid winner, after a blank funding notice, can buy the
perfect public report. Spending the price is only possible if
l ≥ x before the restriction is released. The boundary is inclusive:
a zero-price report needs no positive cash, even at l = 0.
The opening lottery, grant and signal law, escrow timing, ordinary
seller accounts and business settlement are held at CP219 values.
The separate provider receipt is not a firm cost or exit fee paid
from the operating wallet.

Below l = x, the branch with a blank continues without the report.
The 69 named receipts include one no-award case. Among receipts
with a paid winner, the following counts classify the *counterfactual*
gain from being allowed to buy, not purchases or frequencies:

| Price when cash is below the diagonal (l < x) | Material strictly beneficial / tied | Purpose strictly beneficial / tied |
|---|---:|---:|
| 0 < x < 17/192 | 23 / 0 | 23 / 0 |
| x = 17/192 | 0 / 23 | 8 / 15 |
| 17/192 < x < 7/64 | 0 / 0 | 8 / 0 |
| x = 7/64 | 0 / 0 | 0 / 8 |
| 7/64 < x ≤ 17/96 | 0 / 0 | 0 / 0 |

At x = 0 no point lies below the diagonal. Zero-gain cases at
that price are eligible only for actually paid winners. At positive
prices with purpose weight 3, none of the supported opening
winners buys. The purchase changes above are then off-opening.

**Worked material example.** At price 1/12 and available cash 1/16,
the middle seller's supported paid-win blank offers a net score
gain 17/240 − (4/5)(1/12) = **1/240** if the report could be bought.
The payment is rejected nevertheless. Set available cash to exactly
1/12 instead, leaving total wealth 1/4 unchanged: the seller buys
on that branch. At opening, its report-use probability is 1/12,
expected provider receipt is 1/144, and its expected retained
owner cash is 35/144. The full opening score rises from
11443/7680 to 763/512, a distinct gain of 1/3840 after event
weight and discount. There is one linked physical pair
(f5 paid mass, B1 fee) = (1411/2304,17/768) with purchase;
without purchase there are two pairs (1411/2304,55/2304) and
(493/768,17/768). These coordinates cannot be recombined
independently. Total H5 award mass is still 17/24 and paid H5
extra work still has zero mass.

At the material indifference price x = 17/192, equality l = x
admits all three linked continuations; just below it only the
two no-purchase continuations remain, with the same full opening
score. The purpose off-opening price x = 7/64 screens eight
tied receipts just below the diagonal. The least worst-case
supported unilateral loss is attained and stays positive:
529/2560 (material) and 1883/3072 (purpose).

## Why a finite certificate closes the rectangle

Start from the pinned [CP218 affine certificate](voluntary-confirmation-toll-line.md)
and [CP219 literal account controls](owner-verification-wallet.md).
If the gate admits a purchase, the buyer's retained owner balance
after release is 1/4 − x. In the next decision's score this
subtracts (4/5)x from the buyer only. All three seats share the
same opening endowment shift of (3/4)(4/5)(1/4) = 3/20.
Thus the normalized scores and all strategic branches recover
the CP218 price coordinate c = (4/5)x, not an extra additive
charge on top of the cash debit. Each vector also retains its
physical coordinates and purchase rates u_i. Expected retained
wallets are 1/4 − x·u_i; expected separate provider receipt is
x·Σ u_i. The total is always 3/4.

If the gate rejects the purchase, none of the conditional choices
includes revelation and all owner accounts return to 1/4.
This is the CP218 no-buy limiting branch, represented by the
upper toll 17/120 only because it is strictly above every gross
gain (largest 7/80). No upper price is charged in the screened
case. The certificate checks zero use/price slope in that branch.

Cut the price axis at 0, 17/192, 7/64 and 17/96. Within each
point or open price interval, split the cash axis at empty,
diagonal and full cash, with the two intervening open regions.
There are three feasible pieces at x = 0 and five on each of
the other six price strata: 33 regions, each tested at both weights.
The exact rational program checks every paired affine deviation
limb for a root strictly inside each open price interval, enumerates
the payoff signs on each singleton, and preserves tied continuations.
No sign set changes between regions at either fixed weight.
These arguments depend only on affine signs and the spendability
gate, not on treating the finite witness grid as continuous evidence.

## Reproduction and limits

The [registration](../configs/confirmation-cash-region.json) and
[archive](../studies/archives/competition-purpose-cp220-confirmation-cash-region.zip)
pin the program, certificate, exact linked outcomes, proof audit and
next prompt. Independently normalized probability and atomic cash
checks agree on 92 witness arms (4,140 opening-profile evaluations),
including all 20 CP219 arms and their 80 ledger rows. There are 368
atomic check rows, including 100 rejected posting attempts. These
are cases, not failure-rate estimates. The replay uses one inherited
bank (4,256 native calls; 1,602,122 counted operations).

Eight scoped Lean 4.19.0 declarations check scaled integer cash
algebra and the gate partition, and particular rational conversion,
screening and settlement identities. They do not prove the entire
game, its data, or political or market claims. The rectangle result
is an exact model computation under a perfect report, linear
retained-cash valuation, common liquid balance and no budget
substitution or borrowing. In particular, similar opening bids
do not establish similar welfare. There is no empirical calibration
of report prices, liquidity or behavior, and no claim about mixed
play, markets in general, or historical purpose competition.
[Next: rotate liquidity across seats](../prompts/220-next-research-step.md).
