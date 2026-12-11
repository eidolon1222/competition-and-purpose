# CP156: the same H3 bids, a different paid recipient

**Exact finite model and analytic boundary, 11 December 2026.**
In [CP155](pre-demand-waiting.md), the first entrant received an earlier
payment. At some payout weights either entrant could then be the one
that waited. Pay the second entrant instead without changing the bid
profile: the first exhausts its cash, and the second's waiting decision
no longer depends on what the first announces. The old two-role
waiting interval disappears. The second entrant can nevertheless
choose to wait under one objective and retire under the other.

## Hold bids fixed and match actual payment histories

The [prospective registration](../configs/paid-recipient-waiting.json)
retains both incumbent declarations, H1 paid to f1, H2 paid to f2, and
H3 floor/base offers from f1, f2 and f3. Hold the original technology,
fixed f5 floor/base if funded, no credit, and all fees and kit aging.
Compare two actual tickets of the same three-way H3 tie, neither
reassigned, and do not assign two incumbents the same H3 payment.

With f1 **paid**, the [original](pre-demand-waiting.md) H3 close is
2 cash each. With f2 **paid**, f1 spends 1 for its kit and then pays
1 in upkeep, closing at 0 cash with the kit's last date. f2 begins
with 3 cash and the last usable kit date; it pays 1 for the base work,
collects 3, pays 1 in upkeep, and closes with 4 cash as its kit expires.

Both firms can choose L wait or attempt to retire before learning
whether H5 is funded. The level of the common L charge is the inherited
0/1 comparison. Under zero L charge, the cash-zero f1 can wait as an
active firm, but cannot start work. Under unit L charge it defaults,
including when it attempts retirement, because it cannot settle
upkeep. This is different from voluntarily withdrawing with a
positive payout. H5 still has its ordinary one-unit charge in all arms.

## Exact cutoff for f2 after it is paid

Let `p` be the stipulated H5 funding probability, `lambda` the weight
per unit actually distributed to the owner, `w` the weight on own
paid extra work, and `c` the L charge. After receiving H3, f2 earns
1 closing capacity on L by waiting, or distributes `4-c` by retiring.
The first entrant's own total score is zero after either L move; no
continuation can fund its base bid. Its neutrality does not imply
that default and withdrawal are physically identical.

Let `F = 2-c/2+w/2`. The table gives f2's cutoff `t` for waiting,
against either action of f1:

| L charge | Funded H5 best score excluding retirement | f2 waits iff |
| --- | ---: | --- |
| 0 | `2+w/2` | `lambda ≤ t=(4+3pF)/(7+9p)` |
| 1 | `3/2+w/2` | `lambda ≤ t=(4+3pF)/(6+6p)` |

At equality f2 can also retire. Above the cutoff it retires uniquely.
All H5 pure continuation assignments agree on the early pure
supports in these two matched histories. With f2 paid, f1's two
announcements tie but f2's strict choice does not switch with them;
both opposite wait/retire pairs occur together **only at f2's own
indifference point**. That is not the earlier coordination band.

**Worked example.** With the same `p=1/2`, `lambda=4/5`, zero L
charge and f2 paid, immediate f2 retirement scores **16/5**. With
material weight `w=0`, f2 would retire at H5 in either demand arm;
waiting scores **14/5**. With purpose weight `w=3`, it would retire
if dry and bid floor with the extra work if funded. Its waiting score
is **257/80**, exceeding retirement by **1/80**. Both motives have
exactly the same financing and choices. For contrast, if f1 had
received that same earlier order, the original CP155 comparison
has both entrants retiring on L at these parameters. A different
payment recipient can therefore change which later purpose work is
affordable, without any change in the bid that earned the H3 payment.

## Why this is more than an anchor comparison

Every nonretire H5 plan has zero actual owner payout in the
f2-paid branch of this model. A successful floor/kit/base path leaves
at most cap 4 after upkeep, and a premium cannot beat f5. In funded
H5, the L-charge-zero entrant can attain K=2 whether it wins or loses;
under L charge one it has K=1 on a loss and K=2 on a floor/base win.
A floor bid shares the award only with f5; one with extra can earn
the paid-extra indicator on half the tickets and achieve the same
capacity maximum. The terminal checks retain all available equally
valued actions, including some nonwinning kit investments. Hence the
funded H5 optimal score is `max(F,(3-c)lambda)`.

Dry H5 cannot buy another kit. Its best score is
`max(1,3lambda)` for c=0 and `2lambda` for c=1. In the relevant
middle branch, dry chooses payout and funded chooses production.
For charge zero, the proposed root is above the dry kink 1/3 and
below the funded kink F/3 for both weights; the root ranges as p
runs from zero to one are [4/7,5/8] (material) and [4/7,29/32]
(purpose). For charge one the respective ranges are [2/3,17/24]
and [2/3,13/12], below each funded kink F/2. These bounds follow
from the root's endpoint values and monotonicity in p. The L waiting
value is 1 plus 3/4 of the probability-weighted optimal terminal
values. Subtracting `(4-c)lambda` gives the displayed roots.
Even outside the middle branch, the largest slope of the waiting
value is only `3(3-c)/4 < 4-c`, the retirement slope. The margin is
strictly decreasing, so there is no second crossing. These are
conditional equalities derived from the exact complete terminal
components, not a continuous extrapolation from anchors.

## What was checked

- Reproduced the exact CP155 parent output. The new f2-paid arm used
  686 booked calls, 16 L profiles, 214 H5 action pairs, 286 named
  award/no-order tickets and 36 selected refunds. Across both arms
  there were 64 H5 cells, 410 action pairs and 546 tickets (68 refunds).
- The independent wallet and strategy program matches every complete
  observation and all 1,632 preregistered support comparisons:
  **658,884** complete pure continuation assignments, including
  strategies for off-path and zero-probability arms. The assignments
  are counts, not probability weights. None had empty early pure
  support in these tested histories.
- Seven focused tests and nine Lean 4.19.0 declarations check exact
  accounting, scaled inequalities and the narrow worked margin.
  The compiled declarations do not prove the full ledger or
  empirical motivation.

**Boundary.** This compares two actual payment histories at the same
stipulated H3 plans. The f3-paid ticket is not a new game here. It
does not rank H3 bids, solve earlier or mixed strategies, establish
real motives or forecast survival. [Next task](../prompts/156-next-research-step.md).

Reproduce with `python3 studies/verify.py manifest`, both Python
archive shards (`python3 studies/verify.py python --archive-shard early`
and `python3 studies/verify.py python --archive-shard late`),
`python3 formal/verify.py`, and `python3 studies/verify.py lean`.
