# CP222 | Who receives spendable cash after the award?

**Result inside the model.** Releasing the same cash to the
actual winner rather than to a random seller triples paid-report
use in the worked material case. It does not change the
opening bids. Separately, a public random draw can change which
later settlements are attainable even when no one buys a report.

## Matched rules

For each positive report price (1/12, 17/192, 7/64), one of
three wallets gets spendable cash equal to the price and the
others each get 1/16. Total spendable cash is always price
plus 1/8; each owner still has total wealth 1/4. The operating
and exit wallets are unchanged. The allocation rule is public.

- **Fixed:** One publicly named seat receives the higher amount,
  known before the sellers make their opening bids.
- **Uniform draw:** After the actual award, a public draw names
  one of the three seats, each with probability 1/3, independently
  of the award and funding. The result is not known at bidding.
- **Winner:** After the actual award, the paid winner receives
  the higher amount. On no award the high status goes to f1,
  but nobody may pay for a report.

The two post-award rules resolve before the funding draw or
notice. Only the actual paid winner may buy the perfect report
on a blank notice. Funds stay in each owner's own wallet.
There is no borrowing, substitution or transfer. Price zero is
a separate control: all wallets have zero spendable cash, but a
paid winner can buy for zero and the public draw still has
three distinct labels.

## Worked case and the draw's separate effect

At price 1/12 and material weight, the supported opening
selects f2 with probability 1/3. A blank occurs with probability
1/4. That seller gains 1/240 conditional on the blank when
eligible. At equal total spendable cash of 5/24:

| Release rule | Supported f2 purchase mass | Expected provider receipt | Expected f2 retained cash |
|---|---:|---:|---:|
| Fixed f1 or f3 | 0 | 0 | 1/4 |
| Uniform after award | 1/36 | 1/432 | 107/432 |
| Fixed f2 or actual winner | 1/12 | 1/144 | 35/144 |

The full f2 opening-score gain versus fixed f1 is 1/11520
under the random release and 1/3840 under winner release.
At the same price the random rule has three linked later
physical outcomes, versus one for winner release. For example,
the pair (f5 paid mass, B1 fee) can be (4301/6912,157/6912)
with random release; with winner release it is
(1411/2304,17/768). These coordinates come from the same
strategy and should not be combined with separately selected ones.

At the material indifference price 17/192, random release
admits seven linked outcomes and winner release admits three.
Provider receipts can be zero or 17/6912 (random), versus
zero or 17/2304 (winner), with identical supported opening
scores. At 7/64, no material winner buys on the supported
opening, yet random release has four supported later physical
vectors versus two under winner release. This is not a purchase
effect: the observed draw lets otherwise tied continuations
depend on the public label. At price zero it expands supported
report-use vectors (4 to 16 material, 8 to 64 purpose) without
changing ordinary settlement or provider receipts.

No positive-price report is bought on the purpose-supported
opening under these rules. Total H5 award mass remains 17/24
and H5 paid extra work stays at zero.

## Validation and scope

The exact solve enumerates 40 arms and 3,864 receipt-by-release
branches. It independently computes the late game at each
public label and folds complete linked vectors before filtering
the opening support. Averaging equilibrium results is not the
solver. As a timing control, a uniform draw disclosed before
bidding instead gives three conditional opening games; their
ex-ante linked sets happen to match the separately solved
post-award uniform sets in all eight price/objective cases here.
This is not an equivalence of the timing rules in general.

No one of 14,400 directed opening deviation sign sets changes
within an objective; each arm has the same unique strict pure
opening and no positive-mass pure gap. All three still bid 3;
the middle seller offers base at material weight and extra at
purpose weight. Least supported losses against a unilateral
deviation are 529/2560 and 1883/3072 respectively. The 32
deterministic arms match [CP221](seat-confirmation-cash.md) fixed
and all-high controls, the latter by eligibility and linked
outcomes, not by their larger aggregate spendable cash.

The [registration](../configs/award-conditioned-release.json) and
[archive](../studies/archives/competition-purpose-cp222-award-conditioned-release.zip)
pin the joint-mass and independent normalized exact methods,
all 1,800 opening-profile evaluations and 96 atomic accounting
tests (30 rejected attempted posts), using 4,256 inherited native
calls and 1,663,349 counted operations. Eight scoped Lean 4.19.0
checks cover gate rules, conservation and specific rational amounts.
They do not prove the full game. The perfect report, public release,
requisite escrow control and no transfer behavior are stipulated.
There is no empirical calibration, welfare result, claim about real
funding or inference about mixed play.
[Next: hide the seat identity without changing who can pay](../prompts/222-next-research-step.md).
