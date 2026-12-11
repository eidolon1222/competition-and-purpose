# CP157: all three receipts of the same bid profile

**Exact finite model and analytic boundary, 11 December 2026.**
Closing the third actual H3 receipt gives a fixed-profile, pre-award
calculation without changing any bid. At a 50% chance of a later
order and a payout weight of 4/5, a costly-purpose second entrant
performs its paid extra work with probability **1/12** across the
three original award tickets. The comparable material entrant never
does the extra work in this example. The costly-purpose entrant
receives a smaller expected early owner distribution instead. This
is a conditional allocation and payout comparison, not a payoff
ranking of possible H3 bids or evidence about actual motivation.

## The third named recipient

The [prospective registration](../configs/three-paid-tickets.json)
retains H1 paid to f1, H2 paid to f2, the two original H1 incumbent
declarations, and the same three H3 floor/base offers. The H3 tie has
three uniform actual named paid recipients. The [CP156](paid-recipient-waiting.md)
f1-paid and f2-paid controls are replayed exactly. Add the ticket on
which fresh f3 is paid, with no second payment to either focal entrant.

On this ticket, f1 starts with 2 cash, buys the kit, loses the order
and pays upkeep, closing at 0 cash with the last kit date. f2 starts
with 3 cash, loses without paying any base input, and pays upkeep,
closing at 2 cash with its previous kit expired. At zero L charge,
f1 can stay active with zero cash but cannot fund H5; if it attempts
early retirement, it can withdraw with zero payout. At unit L charge
it defaults even if it announces retirement. The ledger records these
as distinct states. If it waits on L, f2 opens H5 with 2 cash and no
kit at zero L charge, or 1 cash after ordinary L upkeep.

The only focal firm that can buy a kit and finance a base bid after
the charge-zero f3 receipt is f2. It cannot also cover the extra.
When H5 is funded its floor bid ties the prescribed fresh f5, rather
than sharing a three-way tie. It has expected closing capacity 1
with that plan and earns `lambda` by retiring with the remaining
unit after ordinary H5 upkeep. In the dry branch retirement likewise
scores `lambda`. The held f5 still completes base if its funded
floor ticket is selected. If f2 is selected but fails, its
refund does not become an order for f5.

For zero L charge and this f3-paid ticket, the second entrant
strictly waits on L below `3p/(5+3p)`, strictly retires above it
and keeps both moves at exact equality. Its waiting score is
`(3/4)((1-p)lambda+p)` while `lambda≤1`, versus `2lambda` from
early retirement. Above `lambda=1`, terminal scores are bounded
by `lambda` and waiting cannot catch up. f1's two early announcements
are neutral in the stated scores and still retained. With unit L
charge, H5 focal scores are zero after waiting, so f2 retires at
any positive `lambda` and is indifferent at zero. These cutoffs
follow from all checked components, not interpolation of the probe
grid.

## Pool the receipts without pooling incompatible actions

Take zero L charge, `p=1/2` and `lambda=4/5`. For each revealed H3
recipient, select a complete joint H5 pure continuation at all public
L/demand states and an L pair supported by that same selection.
The probabilities of f1/f2/f3 at H3 are each 1/3. They are **not**
probabilities over continuation selections. A recorded witness
assigns both actions at every terminal public state, including
off-path states. The bid and payment on a given ticket are inseparable.

| Actual H3 recipient | Material f2 | Purpose f2 (weight 3) |
| --- | --- | --- |
| f1 | f2 retires early | f2 retires early |
| f2 | f2 retires early | f2 waits, retires if dry, bids with extra if funded |
| f3 | f2 retires early | f2 retires early |

In the purpose arm, the extra work needs three separate events:
`f2 paid at H3 (1/3) × funded H5 (1/2) × f2 selected against f5 (1/2)`.
That gives 1/12. At H5 the unconditional payment probabilities are
`f2=1/12, f5=5/12, no paid order=1/2`. Material has
`f5=1/2, no paid order=1/2`. There are no realized refunds in this
particular illustration; they remain in the full terminal comparison.

At the H3 decision date, keep actual closing K, then discount L
by 3/4 and H5 by 9/16. The paired expected scores in the material
arm are `(16/15,29/15)`; in the purpose arm they are
`(16/15,1859/960)`. Each purpose-weighted score uses its own
stipulated preferences, so the difference of 1/320 is **not**
a cash or common welfare advantage. Expected undiscounted L
owner payouts are `(2/3,8/3)` and `(2/3,4/3)`,
respectively; H5 owner payouts are `(0,0)` and `(0,1/2)`.

There are 2,048 complete compatible strategy selections per worked
arm and prior declaration (2 × 32 × 32 across H3 recipients). The
paired score and payment projections are identical across them.
Four distinct detailed realized laws per arm retain different neutral
early announcements and physical states. Their strategy counts do
not forecast which firm chooses any announcement.

## Evidence and limits

- The whole CP156 report and both original H3 recipient banks were
  reproduced exactly. All three raw receipt banks used 1,570 new
  booked calls (excluding the separately rerun parent). The new
  f3 branch has 16 L profiles, 94 H5 action pairs, 106 named tickets,
  and six selected refunds. Across all receipts there are 96 H5
  cells, 504 action pairs, 652 tickets and 74 refunds.
- Independent wallet/strategy replay agrees on every raw component,
  1,728 conditional comparisons covering 508,072 complete pure H5
  assignments, and all four matched pre-award projections. The
  separate detailed witnesses retain actual transfer amounts,
  named payouts and observable statuses. The tested pure support
  never depended on selecting different joint H5 equilibria within
  any conditional anchor.
- Seven focused tests and nine Lean 4.19.0 declarations verify local
  arithmetic, named probability weights and paired score sums. The
  Lean checks do not formalize the Python simulation or a field
  claim.

**Boundary.** This is one held H3 bid profile, not the result of a
strategic choice of price, participation or work at H3. The other
bidders' policies, demand odds and objective weights are stipulated.
It does not estimate welfare, real preferences or survival. The
[next task](../prompts/157-next-research-step.md) distinguishes a
bounded main intake from a future earliest-bid comparison.

Reproduce with `python3 studies/verify.py manifest`, both Python
archive shards (`python3 studies/verify.py python --archive-shard early`
and `python3 studies/verify.py python --archive-shard late`),
`python3 formal/verify.py`, and `python3 studies/verify.py lean`.
