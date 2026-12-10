# CP132: Planning ahead puts a price on the add-on

**H2, exact bounded own best response.** In [CP130](continuing-tender-terminal-support.md)
the neutral bidder was indifferent between the base and add-on at the
end of H1. [CP131](continuing-tender-matched-liquidity.md) showed that
one less unit could block the next funded bid. Here the firm can
reoptimize at H2 and H3. The costly H1 offer still loses material value:
expected closing capacity at H3 falls from **1 to 5/8**, and discounted
capacity from **9/4 to 261/128**. The first costly offer is optimal
among the two registered H1 offers only if the paid-add-on weight is
at least **4/5** for the terminal capacity score or **9/20** for the
discounted capacity score. At the thresholds the offers tie.

**Strongest objection.** This is one firm's best response with H1
price, demand, entrants and rivals' dated plans held fixed. Those
rivals can also respond in a strategic market. In particular, the
two fresh floor entrants may withdraw, change their bids or choose
not to execute. The calculation does not choose between responding
rival policies, establish a recurrent premium restriction, or show
survival or a general selection result.

## Registered comparison

Use the [CP126 economics](continuing-tender-design.md) and exact
[CP127 ledger](continuing-tender-ledger.md). A has cash 2 and no kit
before H1. B has one founder seed of 3, not repeated. The two H1 recipes
are identical except for B's precommitted add-on. Both quote 3 with
kits, A offers base, one uniform H1 ticket selects the executing seller.
The literal H1 outcome matches its archived CP131 row. On H2 and H3
the independent new entrants C and D hold kit/base floor offers,
execute if selected, and cannot use B's capital. Earlier other firms
wait. Every proposed B deviation checks that the held rival remains
funded.

At H2 and H3 B can wait, withdraw, invest in a kit and wait, or submit
3/4 with or without a kit purchase and with base or add-on service.
Unavailable or unfunded attempts have no decision weight. Kit-only
spending is allowed even if then unable to bid. An already bought kit
cannot be replaced while usable. Uniform ties precede B's execute or
fail choice; a failure refunds escrow, doesn't reoffer, and can affect
the subsequent liquidity. A defaulted or withdrawn B cannot re-enter.
No policy sees a ticket before submitting its current offer.

Two primary scores value, respectively, terminal H3 capacity and the
sum of H1/H2/H3 capacities discounted by 1, 3/4 and 9/16. Both add the
same weighted, discounted count of actual B paid add-ons; the scalar
weight varies over all nonnegative rationals. Owner payouts are
recorded but do not break ties. At zero weight, these are material
scores only. Capacity is the register's affordable base units, not
cash, realized global output or buyer welfare.

A fixed contingent strategy produces an affine expected value in
the weight. Backward maximization keeps all upper-envelope signatures,
including those supported at a single tied weight. Different
post-award histories can choose different continuations; pre-award
offers and the H1 comparison use expectation over all current
tickets. The reported reference-action sets retain all optimizing H2
actions and selected execution ties at weights 0 and 3. The full
legal physical tree, including off-path responses, can be rebuilt
from the archive.

## Worked case and thresholds

At material weight zero, conditional on B winning H1, both optimized
branches submit the kit-backed base floor again at H2. After H2
settlement the kit expires. If B also wins H2, H3 opening cash is
4 after H1 base and 3 after H1 add-on. Both can bid. One unit still
matters: if B then loses H3, its newly bought kit and upkeep leave it
with capacity 2 in the first case, but 1 in the second. If B loses H2,
it reaches H3 with 2 or 1 cash. Only the first can fund kit plus base;
the extra opportunity is worth an expected one unit of H3 capacity
on that branch. Conditional on the initial H1 win, optimized expected
H3 capacity is **3/2 vs 3/4**. Conditional on losing H1 the same
receipt-free commitment history applies, and optimized expected
capacity is **1/2 for both**.

| Costly H1 commitment, before its fair ticket | Base | Add-on | Weakly favor add-on |
| --- | ---: | ---: | --- |
| H3 capacity, weight 0 | 1 | 5/8 | Weight ≥ 4/5 |
| Discounted capacity, weight 0 | 9/4 | 261/128 | Weight ≥ 9/20 |

At the terminal cutoff the active ex-ante lines are
`7/8 + (33/128)w` for base and `5/8 + (73/128)w` for add-on:
the add-on is behind by 1/4 at the intercept of those lines and
ahead by 5/16 per unit of weight. Other lines are active away from
this interval. The corresponding discounted lines at the
intersection are `279/128 + (33/128)w` and
`261/128 + (73/128)w`. Checking the full envelopes, not
assuming monotonic advantage, gives the two closed intervals above.
At the registered weight 3, both criteria favor H1 add-on. The
H1-losing ticket ties at every weight. With the add-on free, H1
material value ties and the initial add-on adds exactly half a paid
point in expectation, so any positive weight favors it. Cap 8 and
the alternate history of A do not change these comparisons.

## Evidence receipt

- **Exact finite computation:** eight arms, 320 later history nodes,
  3,200 attempted actions, 1,464 legal action instances, 1,808 actual
  tickets, and 2,152 dispositions including 344 B failures. The
  separate exact arithmetic oracle does not import the replay solver
  or physical ledger.
- **Machine-checked:** eight Lean statements verify exact threshold
  and equality conditions for the finite report's score envelopes,
  cancellation on the matched H1 losing ticket, and the neutral
  capacity gaps. They do not establish that the ledger, state tree
  or whole continuing market is formalized.
- **Empirical:** no preference estimates, observed behavior, or
  claim about population-level selection.

[Archive](../studies/archives/competition-purpose-cp132-continuation-value.zip) ·
[Validation](validation.md) · [Next prompt](../prompts/132-next-research-step.md).
Reproduce with `python studies/verify.py python` and `python studies/verify.py lean`.
After extraction, `python solve132.py --out replay.json --tree-out /tmp/cp132-tree.json`
rebuilds the exact envelopes and full physical action tree.
