# CP150: zero measured capacity is not exit before the next order

**Exact finite result, December 11, 2026 (Amsterdam).** After a paid
costly add-on, the second entrant can close the low-demand date with
**zero measured capacity and 2 cash**, then finance a fresh kit and
deliver base work at the next funded tender. A known funded order
makes waiting strictly better than retiring on the model's primary
score. If that order is absent, waiting and retirement tie on the
primary score and the optional owner-cash tiebreak selects retirement.
A losing H3 ticket instead leaves only 1 cash after waiting, which
cannot fund even base work at the next tender.

## Matched comparison

The [prospective registration](../configs/next-funded-tender.json)
keeps [CP149](h3-mutual-response.md)'s two original H1 incumbent
declarations, with f1 actually paid at H1 and f2 paid at H2. It
holds the actual mutually supported H3 profile: f1 and fresh f3 both
buy a kit and post the base floor; f2's existing kit has one date
left and it posts the same 3 floor, with base under the capacity
objective and a costly add-on under weight 3. All three H3 payment
tickets are kept. Tag is held out. These H3 policies are **not**
reoptimized with H5.

At the low-demand date L (date 4), keep both f2 wait and formal retire
for each history, other survivors wait, fresh f4 declines. On the
extra date, f5 enters with the same seed in both arms. In the funded
arm, f5 buys a kit, offers 3 and completes base if selected; it just
waits in the dry arm. All old non-f2 survivors wait. A still-active
f2 can choose any valid kit investment, quote, funded work, failure
if selected, or withdrawal in the appropriate arm. A withdrawn f2
has no H5 bid. Refunds do not trigger reassignment. No credit; cash
cap 4, kit purchase 1, common charge 1, base work costs 1 with a
kit and 3 without it, add-on costs 1. We cross-score both histories
using both weights, without changing their feasible menus.

The terminal H5 score is capacity plus weight 0 or 3 for f2's own
paid add-on. From L, add L capacity to 3/4 of optimized H5 score.
Payouts, actual payment and active status are recorded separately.
For the optional cash criterion, break a primary tie using own
L payout plus discounted own H5 payout, never retained cash.

## What changes and what does not

| H3 event for f2 | If it waits at L: cash / capacity | Funded H5 best response | L primary with known H5 |
| --- | ---: | --- | --- |
| Paid base | 3 / 1 | Floor with kit; at w=0 base and add-on tie, at w=3 only add-on | Wait under both weights |
| Paid add-on | 2 / 0 | Floor with kit and base only, under both weights | Wait under both weights |
| Not paid (f1 or f3 paid) | 1 / 0 | No funded bid; primary ties include waiting and retirement | Wait/retire tie; optional cash selects retire |

**Worked case:** On the H3 add-on receipt, the kit expires and f2
has 3 cash after the transaction and charge. Waiting on L leaves 2,
below the ordinary 3-unit task-capacity threshold. On funded H5 it
spends 1 on a new kit, can afford the 1-unit base, but cannot also
fund a 1-unit add-on. It ties f5 and is paid with probability **1/2**.
Its H5 close capacity is 2 on its payment ticket and 0 otherwise,
so expected capacity is 1. It is still formally active on both
tickets because it pays the charge, although the losing ticket leaves
zero cash and no capacity. In the registered two-date objective this
gives waiting score **3/4** versus retirement score 0. Retirement
pays 2 immediately; that payout is not a primary score.

Without the H5 order, f2's primary score after that H3 add-on is 0
under either L action. Waiting and then withdrawing can pay 1 on H5,
worth 3/4 at L; immediate retirement pays 2. Thus the optional cash
criterion picks retirement in the dry arm, but cannot overturn the
strict primary preference for waiting in the funded arm. In the
losing-H3 controls, waiting gives only 1 at the H5 opening: buying
the kit alone can leave the charge unpaid and cause actual default,
even though simply waiting can pay the charge without doing work.

On the base-paid path the 3-unit H5 opening supports a kit **and**
the extra work. Both floor/kit variants yield expected H5 capacity
3/2 because retained cash above the kit's capacity cap is not extra
capacity. A capacity-only planner can therefore choose the add-on
too in this terminal comparison. The weight-3 planner strictly
chooses it at that same cash level, with own add-on payment probability
1/2. This tie is not proof of an observed motive. It is also not a
claim that extra spending would remain free after another date.

## Verification and limits

- **Finite model:** exact CP149 H3 and both L state projections
  reproduce for all 12 inherited tickets. Pinned CP127 chronology
  reaches 132 H5 tickets (eight selected refunds) via 184 literal
  book calls; the import-free wallet oracle agrees on all values
  and response sets. Both fixed L dispositions are retained before
  reoptimizing, including the inactive no-bid controls.
- **Formal:** six audited Lean 4.19.0 declarations check local kit
  financing, charge/expiry and exact scaled scores. They do not prove
  the simulation correct or establish a real-world claim.

The strongest objection is that the H5 order and rival quote are
held, whether it will be funded is known at L in each arm, and K5 is
terminal. This is not a whole-market equilibrium, H3 re-ranking,
prediction of behavior under uncertain orders, long-run exit estimate,
or empirical support for or against Land.
[Next task](../prompts/150-next-research-step.md).

Reproduce with `python3 studies/verify.py manifest`, both Python
archive shards (`python3 studies/verify.py python --archive-shard early`
and `python3 studies/verify.py python --archive-shard late`),
`python3 formal/verify.py`, and `python3 studies/verify.py lean`.
