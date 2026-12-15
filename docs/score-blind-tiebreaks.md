# CP283: tiebreakers without the alternate score

CP282 found that examining both clause counts can separate plans that tie on
one count. CP283 asks how much of that gain survives without seeing the
alternate clause count. This is a fixed-model comparison, not a finding about
commercial actors, institutional quality or real activation costs.

## Design

The registration fixes all five rules and every comparison before replay.
Reconstruct 640 marked-pair stock gaps over 30 scopes, 2,128 post-loss demand
fibers and four tested offsets. Compute the exact raw-live and conditioned-live
optimizer sets with the same true stocks, true activation scores, and caps as
CP282. A rule only picks within its given set. Its final numeric-mask key is
fixed, not tuned. "Cost" means the modeled number of active labels plus the
number of active marked labels. Alternate regret is the extra count of unmet
alternate-basis clauses above that basis's exact minimum, not the total missed.
The cross-aware comparator minimizes that regret within the same optimizer
set. The minimax comparator chooses over the entire feasible set instead.

## Exact outcomes

Each line has 2,128 cases at its cap and input basis. "+/−" counts strict
improvements/regressions against the numeric rule; the rest are ties. "Excess
rows" count strict losses against the directional cross-aware comparator.

| Offset and starting basis | Rule | Zero regret | Worst | Sum | +/− | Excess rows |
|---|---|---:|---:|---:|---:|---:|
| −2 raw | Numeric | 2,068 | 1 | 60 | 0/0 | 36 |
| −2 raw | Least activation | 2,068 | 1 | 60 | 0/0 | 36 |
| −2 raw | Most active | 2,104 | 1 | 24 | 36/0 | 0 |
| −2 raw | Fewest marks | 2,104 | 1 | 24 | 36/0 | 0 |
| −2 raw | Most marks | 2,060 | 1 | 68 | 0/8 | 44 |
| −2 conditioned | Numeric | 696 | 11 | 2,800 | 0/0 | 1,408 |
| −2 conditioned | Least activation | 1,428 | 9 | 1,748 | 1,012/216 | 676 |
| −2 conditioned | Most active | 756 | 11 | 2,740 | 76/16 | 1,348 |
| −2 conditioned | Fewest marks | 1,428 | 9 | 1,748 | 1,012/216 | 676 |
| −2 conditioned | Most marks | 696 | 11 | 3,024 | 16/32 | 1,408 |
| −1 conditioned | Numeric | 2,000 | 7 | 416 | 0/0 | 128 |
| −1 conditioned | Least activation | 2,060 | 7 | 140 | 112/8 | 68 |
| −1 conditioned | Most active | 2,000 | 7 | 416 | 0/0 | 128 |
| −1 conditioned | Fewest marks | 2,060 | 7 | 140 | 112/8 | 68 |
| −1 conditioned | Most marks | 2,000 | 7 | 416 | 0/0 | 128 |

All five rules have zero regret at −1 raw and at 0 and +1 in either
direction, even when they choose different masks. At −2 raw, the most-active
and fewest-marks rules match the directional cross-aware and minimax losses
in every row; the 24 positive cases are the preexisting no-common-optimum
cases. At −2 conditioned even the two best tested rules are worse than
minimax in 692 rows and worse than the within-set cross-aware comparator in
676. Their identical results on this basis do not imply that their keys are
equivalent: at −2 raw they disagree on regret in 36 rows.

### Worked counterexample

At offset −2, scope `[0,"separate",0]`, reserve `1768031`,
marks `512,2048`, removing `512` leaves 14 conditioned optima on
fiber 0 at cap 14. Both clause-count minima are one missed clause. The
conditioned numeric rule chooses `718943`, one additional raw miss;
the least-activation and fewest-marks rules choose `1765471`, three
additional raw misses. The cross-aware choice `1734751` has zero extra
misses. So a rule that helps on average can make an individual case worse,
despite holding its conditioned score optimal.

## Verification and limits

Both upstream ordered digests agree in all 30 scopes. The independent
literal selector rescans 57,400 optimizer memberships, and separately
recomputes the 40 arm tables, result hashes, and receipt-visible first
witnesses across 85,120 decisions. Eight Python tests check invariants and
counterexamples; seven Lean 4.19.0 declarations establish generic facts
about choosing from an optimum set and regret bounds, not these finite counts.
CP282's scopes are selected stock-gap cases, not a representative sample.
The two units count clauses differently and are uncalibrated. No estimate
of behavioral compliance, prices, or welfare follows, and these comparator
rules presume the activation score and marked labels they read are observed.

[Registration](../configs/score-blind-tiebreaks.json) ·
[reproducible archive](../studies/archives/competition-purpose-cp283-score-blind-tiebreaks.zip) ·
[next study](../prompts/283-next-research-step.md)
