# CP152: the founder can choose costly work and still plan to exit

**Exact finite model and analytic boundary, 11 December 2026.**
When the second founder can change its entire third-tender plan, the
material objective chooses a base bid for a narrower range of owner-cash
weights than the costly-purpose objective chooses an add-on bid. But
choosing the add-on is **not the same as staying in business**. At a 50%
chance of a funded H5 tender and owner-cash weight 3/4, the material
type retires immediately. The costly-purpose type bids 3, does the
extra work if selected, then retires on the low date even if it got paid.

## The matched deviations

The [prospective registration](../configs/early-purpose-reoptimization.json)
reopens only the f2 firm at H3 after f2 actually received the H2
payment, under both original H1 declarations. It starts H3 with 3 cash
and a kit on its last usable date. The first and third entrants hold
funded floor/base bids; the original incumbent stays out. Both motives
get the same **ten** H3 actions: wait, retire, or a quote at 3 or 4
with each affordable work choice or selected failure. The floor
creates a three-way tie. A selected failure refunds the buyer and
does not pay a runner-up. The premium never wins against the two
held floor bids. No credit.

H5 funded and dry policies and admission remain those of
[CP150](next-funded-tender.md). At H3 and the low date L the firm knows
only the common H5 demand probability p, and at H5 sees whether the
order is funded. Apply the [CP151](uncertain-tender-payout.md) objective
at all three dates: closing capacity plus w times its own paid add-on
plus λ times actual owner distributions, with discount 3/4. Retained
firm cash is not payout. The two goal weights are 0 and 3. No prior
play or rival strategy is optimized here. The exact fixed base and
add-on continuations reproduce all 572 CP151 checks before we re-rank
f2's H3 actions.

| f2 objective | Unique bid below the payout cutoff | Highest λ supporting that bid |
| --- | --- | --- |
| Material, w=0 | Floor, complete base | `(56+27p)/(108+36p)` |
| Costly purpose, w=3 | Floor, complete add-on | `4/3` |

At equality, retirement and the listed bid are both supported. Above
the cutoff, retirement is uniquely optimal. The material cutoff goes
from **14/27** with no funded H5 order to **83/144** when funding is
certain. The higher cutoff for the purpose type is **not** a uniform
advantage in capacity, owner wealth or survival.

## Why these are exact boundaries

After a paid base or add-on at H3, own capacity is 1, but retained
cash is 4 or 3 after the kit expires. A nonpayment, including selected
failure, closes with 2 and zero capacity. Premature retirement pays 2
immediately. Any other plan with no chance of an H3 receipt scores
`(3/4)λ`: no current capacity or purpose and at best a unit of
liquidation cash on L. That does not make these plans physically
equivalent; the ticket ledger keeps who actually received payment.

For w=0, conditional continuation after paid base is strictly better
than after paid add-on: waiting on L has an extra unit of capacity,
retiring can distribute 3 instead of 2, and the funded H5 wallet is
no worse. Only base needs to be compared with retiring. Near the
material H3 crossing, the paid-base L continuation still waits:
the H3 crossing is always below the smallest paid-base L threshold
of 2/3. For the floor/base plan, the difference between its ex ante H3
score and quitting is
`[56+27p−(108+36p)λ]/96` in that region. The maximum possible slope
of any nonretirement H3 score is 5/4, below the retirement slope 2.
So even at a later support switch there is no return of the bid.

For w=3 and λ at most 4/3, the paid-base L score exceeds the
paid-add-on L score by at most 13/4: after add-on f2 can always
take 2λ on L, while after base the waiting branch gives at most
`1+(9/4)p+(3/2)(1−p)λ` and retirement gives 3λ. The discounted
advantage of base on any own paid ticket is therefore at most
39/16, less than the immediate goal increment 3. At λ=4/3, even
a paid add-on leads to L retirement, so the H3 add-on score
`4/3+λ` equals immediate retirement `2λ`. Both below and above
this crossing the strict slope comparison excludes another switch.
This proof uses the complete registered continuation and is not an
interpolation from the anchor cases.

**Worked example:** At p=1/2 and λ=3/4, immediate retirement scores
**3/2**. The material floor/base score is **61/48**, so it retires.
The costly-purpose floor/add-on score is **25/12**, so it bids and
adds the work when selected. On its paid ticket, waiting into H5
is worse than the L retirement payout; it withdraws rather than
reinvests. One paid act of purpose is compatible with voluntary exit.

## Evidence and limits

- **Finite model and algebra:** 520 fresh chronological replays keep
  all 48 H3 tickets (four selected refunds) and 364 H5 tickets (eight
  selected refunds) over both held declarations. The pinned earlier
  ledger and complete CP151 result replay before the new solve. The
  independent arithmetic reconstructs all ten H3 values and support
  sets at every one of 125 exact anchors, including equality and
  adjacent points. The all-domain comparison uses the proof above.
- **Formal:** six audited Lean 4.19.0 declarations check scaled
  inequalities, slope and threshold ingredients, and the worked
  score ordering. They do not prove the Python replay, an empirical
  calibration, or general market equilibrium.

The strongest objection remains the two fixed competitors. If one
withdraws or raises its quote, f2's award chance and these exact
cutoffs may change. The earlier market is held, p and λ are
unmeasured, and no new survival, observed motive, or claim about
Land follows. [Next task](../prompts/152-next-research-step.md).

Reproduce with `python3 studies/verify.py manifest`, both Python
archive shards (`python3 studies/verify.py python --archive-shard early`
and `python3 studies/verify.py python --archive-shard late`),
`python3 formal/verify.py`, and `python3 studies/verify.py lean`.
