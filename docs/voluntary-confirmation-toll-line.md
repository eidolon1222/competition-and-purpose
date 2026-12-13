# CP218: confirmation thresholds do not change the supported opening

**Claim CP218-C (exact finite model):** Over the whole stipulated
score-toll interval [0,17/120], the same unique strictly supported
opening survives each objective. Purchase choices change at
17/240 and, for the purpose objective, at 7/80. No extra opening
deviation sign crosses zero inside a purchase interval. A toll can
eliminate the voluntary information purchase without changing the
opening bid or total chance of late payment.

## Scope

[CP217](voluntary-public-confirmation.md) checked three tolls.
The [CP218 registration](../configs/voluntary-confirmation-toll-line.json)
varies only that toll, holding the original cash ledger, funding,
notice and feasible actions fixed. After an independent one-in-four
blank, the actual paid opening winner can buy perfect public
confirmation without yet knowing whether funding is available.
Declining preserves the unresolved public blank. Timely or unpaid
histories offer no purchase. The charge is a utility subtraction
from that winner's blank-conditional L score, not a balance debit,
cash price, or transfer. All comparisons retain pure continuations.

## Where the outcome changes

| Toll on the blank | Material f2 base-service win | Purpose supported opening |
|---|---|---|
| 0 | Buys; the other two winners can buy or decline | Any winning seat can buy or decline |
| Between 0 and 17/240 | Buys; the other winners decline | Every winner declines |
| 17/240 | Can buy or decline | Every winner declines |
| Greater than 17/240, through 17/120 | Every winner declines | Every winner declines |

Rows describe what happens if the actual named winner observes the
blank. Only the supported opening is shown. At the purpose weight,
eight off-opening f2 receipts have gross value 7/80. They buy
below that toll, can do either at equality, and decline above it.
This changes conditional choices, not the set of supported opening
bids. The paid-service and quote menus are the same in both arms.

At every toll, all three opening sellers bid 3. Material f2 offers
base service; purpose f2 offers extra, delivered and paid with
probability 1/3 at opening. H5 total paid is 17/24 and H5 paid
extra is zero on both supported openings.

## Worked case and exact limits

Below the material threshold (but above zero), the middle seller
buys exactly on its own paid-win-and-blank branch. That has
probability (1/3)(1/4) = 1/12. Its opening score is
2065/1536 minus c/16, because the 3/4 opening discount multiplies
that probability. The unresolved continuation has opening score
10291/7680. At c = 17/240 they coincide. Approaching that toll from
below keeps the purchase and the physical pair
(f5 paid, B1 exit fee) = (1411/2304, 17/768). Exactly at the
threshold that pair remains feasible with purchase, but the
refusal options add (1411/2304, 55/2304) and
(493/768, 17/768) without purchase. Do not mix margins from
different pairs. B1 owner cash remains linked to its own fee
outcome in the certificate; the separate utility charge is not
deducted from that cash.

The closest material deviation is to offer extra at the same
opening price. Its advantage relative to that deviation decreases
from 1621/7680 at zero to 529/2560 at the threshold. On the first
open interval the lower value is an infimum, not attained there;
it is attained at the threshold itself. The analogous closest
purpose deviation is to offer base. The purpose margin increases
from 1883/3072 to 3161/5120 over the first open interval, with the
lower value attained at the zero singleton, not in the interval.
Nowhere on the tested line is either deviation profitable.

## What was checked

- **Exact finite computation:** solve all named purchase
  comparisons, then form full affine opening payoff vectors.
  Check all 180 undirected unilateral comparison pairs over each
  of five open purchase intervals; reverse signs need no new
  root search. There are five material and seven purpose faces,
  including endpoints and exact ties. No pure gap or interior H3
  root appears. A separate normalized-posterior method matches all 225 paired
  opening-profile endpoint collections under the same plans, not a fresh tie
  selection; 13 point audits include all six prior controls.
  All supported scores, physical settlements, verification rates
  and utility charges stay linked.
- **Machine-checked:** eight scoped Lean statements check the
  threshold arithmetic, worked score joins, and a positive
  integer endpoint-combination lemma. Lean does not prove the
  full equilibrium calculation.
- **Empirical:** none. Perfect truth and a separable utility
  charge are stipulated. Neither the finite bounds nor the
  threshold identify observed willingness to pay, causal effects,
  mixed solutions, welfare, or historical selection. Distinguish
  the payoff game and information structure as in
  [Bergemann and Morris (2016)](https://www.econtheory.org/ojs/index.php/te/article/viewArticle/20160487);
  their correlated equilibrium notion is not used here.

[Replay archive](../studies/archives/competition-purpose-cp218-voluntary-confirmation-toll-line.zip) ·
[Validation](validation.md#cp218-exact-confirmation-toll-line-13-december-2026) ·
[Next experiment](../prompts/218-next-research-step.md).
