# CP286: subtracting activation floors changes which plans tie

Minimizing worst activation regret removes some of the largest alternate
clause losses from CP285, but worsens more individual reports than it
improves. This separates protection against the worst case from performance
across the equally listed error scenarios.

## Fixed design

The CP285 true feasible set, tied primary-optimum roster, reports and
compatible marks do not change. Each compatible repair gives a modeled
activation cost per plan: its active count plus the number of active marked
labels. The new ranking subtracts the minimum cost within that same given
roster, separately for each repair, then minimizes the maximum difference.
The prior ranking minimizes the maximum cost level instead. Both choose
the smallest mask within the resulting ties; neither sees the alternate
clause score. The latter is evaluated separately as extra unmet clauses
above the alternate objective's exact floor.

## Exact outcomes

Each row below covers 51,072 flips at that cap and starting basis.
The prior level choice and the choice that trusts the report agree throughout,
so the better/worse columns compare equally to either baseline. A change in the
full minimizing set need not change its smallest mask.

| Cap / basis | Set changed | Pick changed | Tie-only change | Alternate better / worse | Worst level → new | Sum level → new |
|---|---:|---:|---:|---:|---:|---:|
| −2 conditioned | 17,464 | 15,424 | 2,040 | 3,744 / 10,072 | 17 → 11 | 54,904 → 56,672 |
| −2 raw | 6,212 | 4,612 | 1,600 | 0 / 116 | 1 → 1 | 1,508 → 1,624 |
| −1 conditioned | 1,672 | 1,544 | 128 | 200 / 1,168 | 9 → 7 | 4,868 → 7,252 |
| −1 raw | 408 | 304 | 104 | 0 / 0 | 0 → 0 | 0 → 0 |
| 0 and +1, either basis | 0 | 0 | 0 | 0 / 0 | 0 → 0 | 0 → 0 |

In all 25,756 set changes the optima are nested: the new set expands in
25,112 comparisons, and contracts in 644, all at −2 raw. No pair is
incomparable in this grid. Among the 644 contractions, 400 follow an
out-of-stock false addition; 72 of those change the selected plan.
An unavailable label still doesn't enter any plan, but the report alters
the repair menu. No drop changes the optimizer set. Exact reports and
all equal-floor controls match, even if the score vectors differ.
The largest observed difference among repair floors is one unit.

At −2 conditioned the new rule reduces the maximum alternate regret
over errors in 1,144 of 2,128 fibers without worsening that maximum in any
fiber. Still, across the full list, 25,968 choices remain above the fixed
cross-aware lower bound, versus 18,440 under the level rule. Numeric alone
also has worst regret 11, but its sum over the same list is 67,200; there is
still no dominance statement about individual decisions or true frequencies.

### Worked case

In CP285's prior worst case (scope `[0,"separate",0]`, reserve
`1768031`, remove `2048`, cap 14, fiber 0), falsely mark label `524288`.
The three repairs have activation minima 13, 14 and 13. Minimizing worst
activation ties two plans and chooses `1241695`, with 17 extra raw
misses. Subtraction makes all 14 original conditioned optima tie on worst
activation regret (one unit); the numeric key now chooses `717407`,
with one extra raw miss. The raw-aware bound is still zero, attained by
`1733215`. This improvement does not generalize even within the same
scope: with true marks `1,512`, remove `1` and falsely mark `2`,
the new choice's raw regret rises from zero to one.

## Verification and limits

The complete CP285 report and both ordered scope digests agree. An
independent all-pair repair enumeration and receipt audit check 1,702,400
decisions over 8,512 rows, full tied sets, aggregate tables and first
witnesses. Eight Python tests check invariants and synthetic controls,
and eight Lean 4.19.0 declarations check generic order properties, including
why subtracting an equal floor cannot change rank. Neither proves observed
frequencies or real costs. The given optimizer sets may themselves be
unavailable with real measurement errors, and the two clause-count
bases are uncalibrated. No population error rate, welfare, or utility is
estimated.

[Registration](../configs/activation-regret.json) ·
[reproducible archive](../studies/archives/competition-purpose-cp286-activation-regret.zip) ·
[next study](../prompts/286-next-research-step.md)
