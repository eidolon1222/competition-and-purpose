# CP284: a mistaken mark can change the best-looking tie

An activation tiebreaker can still beat the numeric baseline on the equal
list of one-bit errors, even though its worst regret exceeds the numeric
baseline's. That difference matters when there is no evidence about which
errors are common.

## Fixed experiment

On the exact CP283 cases and cap offsets, freeze true stocks, true activation
costs, feasible sets, primary optimum sets, alternate scores and directional
cross-aware bounds. Only change the reported marked-label mask used to
order tied plans. The exact report and each of 24 single-bit flips are
considered: drop either true mark, or add any of the other 22 labels. One
true mark has already been removed from stock. Flipping a label outside
surviving stock is a negative control. The selector never observes alternate
scores, even when comparing mistake cases. Regret is extra unmet clauses
on the alternate basis versus that basis's exact minimum, not a payoff.

## Exact outcomes

Each line compares the 51,072 flipped reports in one direction at one
cap (2,128 demand fibers × 24 flips). Better/worse are relative to that
same rule with exact marks on the same row. The last column counts rows
that admit at least one worsening flip, not the number of flip events.

| Offset and starting basis | Rule | Changed plan | Better / worse | Sum regret | Worst regret | Rows vulnerable |
|---|---|---:|---:|---:|---:|---:|
| −2 conditioned | Numeric mask | 0 | 0 / 0 | 67,200 | 11 | 0 |
| −2 conditioned | Most active | 0 | 0 / 0 | 65,760 | 11 | 0 |
| −2 conditioned | Least activation | 11,392 | 2,092 / 5,264 | 54,904 | 17 | 1,264 |
| −2 conditioned | Fewest marks | 11,392 | 2,092 / 5,264 | 54,904 | 17 | 1,264 |
| −2 conditioned | Most marks | 1,864 | 480 / 792 | 77,072 | 17 | 776 |
| −2 raw | Least activation | 8,792 | 0 / 68 | 1,508 | 1 | 8 |
| −2 raw | Fewest marks | 8,832 | 0 / 300 | 876 | 1 | 36 |
| −2 raw | Most marks | 2,008 | 8 / 0 | 1,624 | 1 | 0 |
| −1 conditioned | Least activation | 1,824 | 152 / 600 | 4,868 | 9 | 120 |
| −1 conditioned | Fewest marks | 1,824 | 152 / 600 | 4,868 | 9 | 120 |
| −1 conditioned | Most marks | 640 | 120 / 8 | 9,744 | 7 | 8 |

At −2 conditioned the least-activation rule has max regret 9 with
correct labels, but 17 when one bit can be wrong. The equal-list sum
54,904 remains lower than numeric 67,200; there is no uniform dominance.
Under the same unchanged cross-aware benchmark it misses the directional
bound on 18,440 flipped scenarios. Among its 11,392 plan changes, 4,036 do not
change regret. Of the 5,264 worsened cases, 1,012 drop the surviving mark
and 4,252 add a false mark in surviving stock. Every one of the 88,640
outside-stock flip scenarios across all offsets and rows leaves all ten
direction-policy choices unchanged. Both mark-blind rules are invariant in
all arms. At −1 raw and at 0 and +1 in either direction, choices can change
with no change in regret; at 0 and +1 the maximum remains zero.

### Worked case

At −2 conditioned, scope `[0,"separate",0]`, reserve `1768031`,
true marks `512,2048`, removing `2048` leaves 14 conditioned optima
on fiber 0 at cap 14. With true marks, the least-activation rule picks
`1765471` with three excess raw misses. Falsely marking available label
`524288` changes the pick to `1241695` with 17 excess raw misses.
Both plans are still in the original conditioned optimum set; the
cross-aware choice `1733215` still incurs zero excess misses. This is a
priority-input failure, not a newly infeasible allocation.

## Verification and limits

All CP283 ordered digests and complete report bytes reproduce. The primary
and independent literal selectors agree across 2,128,000 decisions on
8,512 rows; the independent receipt audit also compares the aggregate
counts, worst-case quantities, result hashes, and first/max witnesses.
Eight Python tests and seven Lean 4.19.0 declarations check the finite
replay and generic invariance/bounds separately. The one-bit list is
not an error model fitted to observations; the aggregate and extrema
are descriptive of this finite inventory. True feasibility and tied
optimizer sets are given to the selector even with incorrect reports,
so this cannot measure errors that also affect eligibility or learning
of costs. The two uncalibrated clause counts are not welfare.

[Registration](../configs/mistaken-marks.json) ·
[reproducible archive](../studies/archives/competition-purpose-cp284-mistaken-marks.zip) ·
[next study](../prompts/284-next-research-step.md)
