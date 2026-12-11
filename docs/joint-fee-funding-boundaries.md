# CP179: Exact boundaries between the exit-fee experiments

**Exact finite-model result over continuous parameters.** The five
[CP178 fees](quarter-unit-dry-exit-cost.md), each with every funding
probability checked, already captured every *set of supported earlier
profiles* that occurs in the registered game. They did not capture
all the boundaries. At 75% funding the third seller's fee tie is
exactly **1/6** in the paid-f3, zero-low-charge branch; we now check
that tie against the complete game. At 25% funding two paid-f2
purpose laws tie at fee **85/288**. Dry terminal indifferences at
**11/16** and **13/16** can also multiply the labeled continuations
without changing which earlier choices are supported.

## What was closed between grid points

The [registration](../configs/joint-fee-funding-boundaries.json)
keeps the previous 24 laws: both earlier bid profiles, all three
actual paid H3 recipients, both charges, and both focal objectives.
All eight simultaneous L action profiles, funded bids, owners and
charges persist. Only the already specified dry voluntary exit
cost x and the funding probability p vary over their two closed unit
intervals. Each law uses all dry and funded continuations, including
actions after histories that its earlier choice does not reach.

The native replay recovers the 480 dry-case digests of the five
historical fee anchors, the same 96 funded case digests and 96 L
prefixes. In a dry exit wallet, cash left after the service charge
is a nonnegative integer. If zero, the exit fee is zero at every x;
if positive, there is at least one unit, so the cash-capped fee is
exactly x throughout the range. A charge default cannot pay it.
All other dry states and payments are unchanged. This gives
per-seller affine dry payoffs exactly, not numerical interpolation.
Full joint menus establish that each dry seller's payoff depends
on its own dry move only.

A dry best-reply boundary partitions the fee axis. Inside each dry
region the relevant first-three-seller funded payoff vectors coincide
across all supported funded labels at a node. Their label counts are
retained. A one-coordinate earlier deviation therefore has a margin

```text
A(x)(1-p) + Bp
```

where A is affine in fee and B is constant (the funded auction does
not change). A p-root can enter, leave, lose its slope, hit a fixed
p anchor, or cross another p-root only at a recorded fee boundary.
In particular, two candidate roots for margins indexed i and j
can exchange order only where (A_i B_j-A_j B_i=0). The quadratic
terms cancel because the funded values are constant. The verifier
keeps all candidate roots, including harmless overpartition points,
then checks exact boundaries and one representative from every open
sign cell. The boundary ties are recomputed, not given the adjacent
interval's value. This proves coverage by sign invariance for this
specific finite case bank; the program and full argument are not
formally verified in Lean.

## Worked case and an unseen dry tie

Use BA, f3 as the actual H3 payee, zero L charge, both focal
sellers retiring, and p = 3/4. The f3 waiting margin is
`1/40 - (3/20)x`. At fee 1/12 it prefers waiting by **1/80**,
at **1/6** both actions are supported, and at fee 5/24 it prefers
retiring by **1/160**. When it waits, a funded order can pay f3
or f5 with equal chance, at 3 and with one unit left for the buyer.
With early retirement f5 wins alone at 4 and the buyer keeps none.
The first two sellers' supported profiles in this case remain WR
and RR. At the fee tie, the possible funded outcomes include both
rosters; there is no selection probability between those earlier
choices in the model.

At **11/16** the dry choice between keeping one unit in the firm
and paying the fee then liquidating ties at score 1/4. In BA paid
f3/C0, the number of complete labeled continuations is **4,096**
at this fee versus **256** on both sides, with the same earlier
support at p = 3/4. At **13/16**, keeping three units while active
scores (1+3/4) because it also preserves one capacity unit.
Liquidating ties at that score. In BB paid f2/C0, the tie raises
labels from 331,776 to 5,308,416 without changing the earlier
support at p = 3/4. These counts do not measure market likelihood
and include off-path choices.

The paid-f2 purpose cases BA/C0 and BB/C1 have funding boundary
((32+96x)/(213+96x)); at fee **85/288** this equals p = 1/4.
This is a fixed-funding transition the fee grid bracketed without
landing exactly on it. It is not a new mask when funding is allowed
to range over the full interval.

## Verification and limits

- The independent direct wallet and native anchor replay agree on
  all 480 dry case receipts, 96 common funded and 96 L prefixes;
  5,866 native calls include all setup. The symbolic rule was
  checked over all 2,304 dry role slots and 11,520 anchor slots.
- Separate procedures agree on all 24 continuous laws, 328 fee
  boundary/interval samples and 2,031 full funding classifications.
  No missing final pure continuation or empty earlier support.
  No genuinely distinct interior funding roots exchange order in
  the registered law strata: each sampled slice has at most one
  distinct interior p-root. Exact comparisons reproduce all of
  CP178's historical fee slices, including their ties.
- Eight focused test cases and eight Lean arithmetic declarations
  passed. The two solvers use 435,682 counted operations; including
  the standalone physical verifier gives 635,842. Lean checks
  specified amounts, boundaries, and label counts, not the solver.

**Strongest objection.** Early H3 behavior is still held fixed.
The fee and owner valuation are modeled, not measured, and the
analysis covers pure continuation selections within the given
horizon. No claim follows about which outcome a market selects,
whether the project generalizes to other institutions, or whether
Land's broader thesis is true.
[Next: let f2 anticipate these continuation choices at H3](../prompts/179-next-research-step.md).
