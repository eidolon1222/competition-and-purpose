# Proportional purpose: protocol for increment 003

**Claim ID CP-A03.** A fixed number of units and a fixed budget share
are different tests of whether purpose constrains allocations. Does the
zero-cost set change when the denominator includes past savings rather
than only new net income? Equal first-round spending does not make the
criteria equivalent later.

**Strongest objection, stated before outcomes:** counting reserves
repeatedly can manufacture an expense unrelated to new output. Flow-only
can make a goal negligible in total allocation when reserves are large.
Neither denominator is intrinsically right. A fixed real deliverable
can also be an entirely reasonable representation of a purpose.

## Design locked before outcomes

Use the opening states, income, research and caps of the prior fixed
bottleneck and productive uncapped accumulation cases. The fixed
bottleneck is tested with no offer; a one-unit price/four-unit increase
(the earlier discard-absorption control); and a six-unit price/four-unit
increase (the earlier unaffordable control). The productive, uncapped
case has no upgrade offer. At horizons 2, 4 and 8, use one legacy
fixed-one arm and test 0, 1/10, 1/4, 1/2 and 1 under four rules:

- a share of cash available before optional payments;
- a share of new net income;
- a constant floor equal to the first value under the cash-share rule;
- a constant floor equal to the first value under the flow-share rule.

This is 252 labeled design cells, including intentionally repeated
controls. It is not a statistical sample. Within a physical case and
horizon all rules face the same actions, income, information, upgrade,
activation timing and unconstrained reference capability. The reference
maximizes terminal resources, then capability among ties, as before.
A physically feasible arm may fail to attain that capability. Its
capability-matched cash loss is then undefined, not a zero or positive
number.

## Accounting and the exact reduction

Let A be carried cash plus income minus maintenance. If A is negative,
maintenance fails before any optional action. Let F be the positive part
of income minus maintenance, which need not equal A. For rational
0≤a/b≤1 with positive b, the required goal spend is an integer:

    cash floor = ceil(a*A/b)
    flow floor = ceil(a*F/b).

The numerator is actual goal spending for a realized share; both
denominators are recorded before optional payments. A denominator of
zero makes its share undefined, not 0%. A rule may use F for its
floor even though a reported share of A is different. Period shares
are not added or treated as a fraction of unique lifetime resources.

For an integer A, the identity

    A − ceil(a*A/b) = floor((b−a)*A/b)

follows by subtracting from an integer and complementing the
rounding direction. Because b−a≥0, remaining resources after paying
the minimum cash floor are nondecreasing in A. Consider any feasible
research and purchase schedule meeting the floors, including a schedule
that pays more than the minimum. Replay those same actions with the
minimum permitted goal payment in each replay state. Inductively it
enters the round with weakly more cash, the same capability, and the same
purchase status. For the cash floor, its remainder after the updated
minimum has not fallen relative to the old path's remainder after its
minimum. For a flow or constant floor, the required payment is unchanged
because the action schedule preserves capability and therefore income.
All common optional payments remain affordable, and clipping at the same
active cap preserves weak cash dominance. Purchase dates still determine
activation in the next round, not in the purchase round.

The proof is about preserving an action schedule and its capability,
not pathwise equality of goal spending. Minimum spending today can leave
more cash tomorrow and *raise* tomorrow's absolute cash floor. That
is not a contradiction: the remainder can increase too.

There is also a handwritten cross-rule dominance argument under these assumptions. For any
legal round with nonnegative carried cash, F≤A. Replaying a cash-floor
path under the flow floor preserves income, so it requires no more
purpose spending than the original path and preserves affordability.
With the same cap and purchase timing, induction gives weakly more
terminal cash at the same capability. Therefore a cash-floor match
implies a flow-floor match, and the optimized cash-floor loss cannot
be smaller at the common benchmark. A strict gap or a feasibility
reversal in the other direction would indicate a bug or a different
model. This does not order fixed first-round matches against dynamic
rules beyond the specific stipulated path.

## A diagnostic example independent of the optimizer

Start with 4 carried units, earn 2, pay 1 maintenance and let the fraction
be 1/10. Cash before optional spending is 5, net flow is 1, so both floors
round up to 1. Now imagine a later round with the same net flow and
10 carried units. The floor is 2 on available cash of 11 but still 1 on
net flow of 1. First-round matching has not matched sustained burden.
This example is accounting, not an assertion that the archived optimizer
chooses that trajectory.

## Evidence boundary

[Roijers et al.](https://roijers.info/pub/roijers13a.pdf) and
[Li, Ju and Shroff](https://proceedings.iclr.cc/paper_files/paper/2025/hash/f8290ccc2905538be1a7f7914ccef629-Abstract-Conference.html)
discuss established multiobjective sequential decision methods. A
realized every-round constraint here is not a weighted average on a
frontier, and we claim no new general optimization method.
Neither absolute nor proportional spending proves the inner motivation
of a planner. There are no interacting actors, evolution, fitness
estimates, or empirical observations in this increment.

## Amendment trail

2026-12-06 10:32 UTC: initial design recorded before the full grid.
Parent ae48ff35791ae1531c51d7b83099a5ca809f44ec, design-text SHA-256
4a58b4147d49d654991bdafebc348451f24be46998dabc8ee997cca35af14884.
