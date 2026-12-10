# CP151: when uncertain demand is worth more than retiring now

**Exact finite model and analytic boundary, 11 December 2026.**
After the second founder was paid for the H3 add-on, waiting is weakly
optimal at the low-date decision precisely when

**λ ≤ 3p/(5+3p).**

Here `p` is the assumed chance of a funded H5 order, and `λ`
is the assumed score value of one unit of actual owner payout. Neither
is measured. A strict inequality favors waiting; equality keeps both
actions. A known order supports waiting up to 3/8; even a 50%
chance supports it only up to 3/13. This differs from CP150's
capacity-first objective, at which any positive probability has
positive continuation value on this path and cash only breaks an
explicit tie if the optional rule is used.

## What was held constant

The [prospective registration](../configs/uncertain-tender-payout.json)
holds the exact [CP150](next-funded-tender.md) books: both inherited
incumbent declarations on H1, H2 paid to the second founder f2, both
H3 fixed work choices, every H3 paid recipient, L wait or formal
retirement, and both H5 arms with the same seeded fresh rival. No
credit. H3 is not re-solved. On L the seller knows the probability `p`
and has to choose before the draw. At H5 it observes whether the order
is funded and chooses among all legal actions in that arm. Its date
score is capacity plus `w` times own paid add-on plus `λ`
times own payout, for `w=0` or `w=3`. L discounts H5 at 3/4.
Retained firm cash is not payout. `λ=0` is the primary
capacity-and-purpose score alone; the previous lexicographic payout
refinement is checked separately, not silently imposed.

## The exact comparison

After the H3 add-on receipt, waiting leaves f2 with 2 cash at the H5
opening. A funded order supports kit + base but not another add-on.
The best H5 score is `max(1, λ)` when funded: either obtain expected
capacity 1 or retire for 1 cash after the charge. On a dry H5, the
best score is `λ`. Primary ties without an order at `λ=0` and ties at the funded
switch are preserved. Retiring at L
instead pays 2 and precludes bidding. Therefore L waiting has score
`3/4[p max(1,λ)+(1−p)λ]` and immediate retirement has score
`2λ`. For `λ ≤ 1` the difference is
`[3p−(5+3p)λ]/4`; for `λ ≥ 1` it is `−5λ/4`.
This establishes the entire boundary, not just a grid result.

| H3 history | Purpose weight | Highest `λ` supporting L wait | Funded H5 switch after waiting |
| --- | ---: | --- | ---: |
| f2 paid for add-on | 0 or 3 | `3p/(5+3p)` | 1 |
| f2 paid for base | 0 | `(8+9p)/(12+12p)` | 3/4 |
| f2 paid for base | 3 | `(4+9p)/(6+6p)` | 3/2 |
| f1 or f3 paid, either H3 work declaration | 0 or 3 | 0 | No positive switch |

After f2 was paid for base, waiting retains capacity 1 at L and
3 cash at the H5 opening. Its dry optimal payout is 2. On funded
H5, the two floor/kit work options share expected capacity 3/2
at weight zero; weight three makes the add-on strictly better than
base at low cash weights, for a goal-inclusive funded score 3.
In each case the L threshold is strictly below the H5 switch
throughout `p ∈ [0,1]`. Above the H5 switch both H5 arms reach the
same payout slope and cannot make L waiting attractive again. The
two losing-ticket controls can have cash but no funded H5 bid;
retirement gives 1 at L and wins strictly for any `λ>0`.

**Worked example:** After the add-on receipt, take `p=1/2` and
`λ=1/4`. Waiting scores **15/32**; retiring scores **1/2**
and is better. If the firm were incorrectly allowed to wait on L
only when it already knew H5 would be funded, one would calculate
5/8 by averaging the separate optimal choices after the draw.
That is an unavailable policy, not the value of waiting.

## Evidence and limits

- **Finite and analytic:** the production replay exactly regenerates
  CP150's 184 chronological books and all ticket projections. It
  enumerates all 116 affine action lines and 288 line-pair
  comparisons, retaining breakpoint-only and coincident ties.
  The independent calculation agrees on all 12 threshold loci
  and all 572 exact, boundary-inclusive regression cases. Those
  cases check the derived formulae; they do not prove the intervals.
- **Formal:** six audited Lean 4.19.0 declarations check positive
  denominators, integer comparisons that place the thresholds below
  the funded switches, and local score-order consequences. The
  continuous comparison relies on the stated affine algebra and
  checked action sets, not on a Lean proof of the simulation or
  an empirical relationship.

The strongest objection is that the cash price of retiring and the
probability of an order are not identified by any data here.
Demand is visible before H5 bidding, rivals are held, and the window
stops at H5. A decline to wait is a conditional choice, not a
long-run exit hazard or a verdict on Land. Claims about future
purpose selection would require reoptimizing prior play and checking
further rivals and dates. [Next task](../prompts/151-next-research-step.md).

Reproduce with `python3 studies/verify.py manifest`, both Python
archive shards (`python3 studies/verify.py python --archive-shard early`
and `python3 studies/verify.py python --archive-shard late`),
`python3 formal/verify.py`, and `python3 studies/verify.py lean`.
