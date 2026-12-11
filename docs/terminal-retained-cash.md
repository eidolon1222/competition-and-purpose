# CP170: What changes when retained cash counts?

**Question.** CP169 counted the owner's actual payout but did not separately value cash that stayed in a seller's wallet after the final tender. Does the earlier decision to wait depend on that asymmetry? Yes, within this model. Adding even a small value to retained cash removes the split over material waiting at high funding odds, but in three purpose cases it initially makes waiting harder to justify. No transaction or funding probability changes.

## Registered comparison

Apply the same terminal asset coefficient eta to f1, f2 and fresh f5: 0 (the exact CP169 control), 1/4, or 4/5 per unit of recorded closing cash. The 4/5 arm values one unit of retained cash at the same rate as a unit actually paid to the owner, but both are still recorded separately. Capability and paid work stay in the objective; zero recorded cash after retirement or default earns zero terminal asset score. L capacity and actual L owner payouts are unchanged; there is no bonus for holding cash at L. Discount the expected final score by 3/4 as before.

Two focal sellers choose before learning final funding. The earlier BB/BA decisions and actual f2 receipt are fixed. H5 funded sellers can respond from the same complete menus; the fresh control holds an exact base bid of 3 or 4. In the dry arm fresh f5 remains held at wait, with all focal dry options. The [frozen registration](../configs/terminal-retained-cash.json) pins the old literal named tickets. All four L profiles and their off-path funded/dry choices remain; no distribution is imposed across compatible continuations.

| Fixed H3 history and L charge | f2 objective | Responding, eta 0 | Responding, eta 1/4 | Responding, eta 4/5 |
| --- | --- | --- | --- | --- |
| BB, 0 | Material | Retire | Retire | Wait |
| BB, 0 | Purpose | 8/39 | 64/207 | Wait |
| BB, 1 | Material | Retire or cutoff 2/3 | 2/3 | 8/45 |
| BB, 1 | Purpose | 4/51 | 32/213 | 4/39 |
| BA, 0 | Material | Retire or cutoff 2/3 | 2/3 | 8/45 |
| BA, 0 | Purpose | 4/51 | 32/213 | 4/39 |
| BA, 1 | Material | Retire | Retire | Retire |
| BA, 1 | Purpose | Retire | Retire | Retire |

A cutoff means f2 retires below it and waits above it, with a weak tie at equality; “retire” or “wait” means throughout the open funding domain. The eta-zero material cases with two possibilities retain the complete choices that depend on what f1 does. Nothing follows about f1 surviving from its zero-score ties.

## Worked case: more value for cash, less incentive to wait for paid extra

Take BA, charge 0, purpose f2, with f1 retired at L. At eta 0 and funded H5, fresh f5 prefers retiring for owner score 8/5 over competing in a price-3 tie with expected capacity 3/2. f2 then serves alone and pays for extra work; its score is 5. At eta 1/4 the same rival would score 2 in a tie (capacity 3/2 plus 1/4 of expected closing cash 2), beating retirement. The supported funded continuation now has both bidding 3. f2 still promises extra, but each seller wins half the genuine award tickets. The expected paid extra of f2 drops from 1 to 1/2 conditional on funding, and the fresh owner's actual closing payout falls from 2 to 0. No work or cash is created by the repricing itself.

With p=1/10, the wait-minus-retire margin moves from +11/200 (eta 0) to -107/1600 (eta 1/4). The threshold moves from 4/51 to 32/213 even though f2 now values retained cash too. At that probability the held-4 purpose comparison still favors waiting at eta 1/4 (threshold 8/117); held-3 reproduces the responding threshold.

The response can also be nonmonotone. In BB, charge 0, purpose f2, with funding probability 1/4, the seller waits at eta 0, retires at 1/4, and waits again at 4/5. In the last arm a seller in the dry arm can value retaining the cash without a payout; this is a change in score, not a new return or demand shift.

The neighboring material case is different: at eta 0, f2 base and extra tie conditional on its serving solo. At eta 1/4 with both bidding, paid extra would cost f2 1/8 in expected cash score with no capacity gain. The supported material response is base only. Its local threshold remains 2/3 at eta 1/4, but above it f2 now waits in every complete continuation, rather than only some. At eta 4/5 the threshold drops to 8/45. BA charge 1 provides an unchanged control: a purpose extra is unaffordable, and under endogenous response f2 still retires at every eta and probability. The held quote 4 can predict a wait in that control at eta 4/5 above 10/21; its stationary rival is not an adequate stand-in there.

## What was checked

The exact physical replay retains 32 H5 funding/date cells, 2,370 joint H5 profiles and 3,066 underlying tickets. There are 72 registered scenario/eta/law settings and 9,975 labeled complete L selectors in 78 affine groups, with 351 own-law probes and 90 scenario-wide shared funding points. All 24 zero-weight controls exactly preserve CP169's affine reports, dated choice variants and original common grids. There is no missing pure H5 arm or empty L best-response set in this grid. Dated states are retained by reference to all pinned physical tickets. Native replay and the separate direct wallet agree on exact terminal and L support; [reproduction and scope](validation.md#cp170-symmetric-terminal-value-of-retained-cash). Eight Lean 4.19.0 declarations check local identities and signs, not the solver.

**Strongest objection.** Eta is a terminal scoring convention, not the observed price of capital or a claim that cash is spendable next period. Pure play, exogenous fresh arrival, the dry hold and the selected two H3 histories remain constraints. This is not a mixed/game-wide or H3 result, empirical calibration, a survival estimate, or a verdict on Land. [Next registered question](../prompts/170-next-research-step.md).
