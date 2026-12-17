# CP314: Bound the chance of crossing a training loss limit

**Finite synthetic result.** A cap on draw-level breach probability
reduces the modeled subgroup cost but does not erase the tradeoff.
At a zero cap, the selected lottery is the deterministic local
policy in all 24 cases. At a 10% cap, eight cases regain total
held-out joint recoveries and all eight lose some in the subgroup
that limited the original lottery. The other 16 are unchanged.
The chance-capped simple incumbent-plus-unrestricted lottery matches
the selected best two-point lottery at all 128 tested case-cap rows.

## Design

[Registration](../configs/chance-capped-lottery.json) retains
[CP313](two-pair-loss-lottery.md)'s 24 cell-allowances, 21 eligible
two-offset pairs per price/fold, cap 3, six training strata and
opposite held structures. Fit one distribution per case from
training only. The draw is independent of every history. Keep
the pooled and subgroup constraints on expected loss.

For each pair count one breach if its deterministic training loss
exceeds *any* of the seven existing caps; equality does not breach.
The probability is the total mass on such pairs, not the sum
of separate subgroup probabilities. Add this one affine constraint
at 0, 1/10, 1/4, 1/2 or 1. Use CP313's tie rules. At 1, all original
CP313 policy, risk, expenditure and held-view values reproduce.

For each case also minimize breach probability among all
mean-feasible policies that attain the unconstrained training
score. On a given two-point support, either a unique endpoint
maximizes score or the objective is flat, in which case an endpoint
also minimizes the affine risk. This considers all optimal
supports, not just the previously selected lottery.

## Eight cases with a positive restoring threshold

The other 16 attain the unconstrained training score with zero
risk. The thresholds below are properties of the constructed
training caps. Each row's held differences are relative to the
deterministic local guard at a 10% chance budget.

| Fold and surcharge | Allowance | Minimum breach probability restoring uncapped training score | Held joint delta at 10% | Binding held subgroup delta at 10% |
|---|---:|---:|---:|---:|
| Paired, 6 | 46 | 13/42 | +116/5 | -8/5 |
| Paired, 6 | 152 | 41/42 | +116/5 | -8/5 |
| Paired, 9 | 52 | 11/42 | +78/5 | -1 |
| Paired, 9 | 207 | 41/42 | +78/5 | -1 |
| Separate, 6 | 40 | 5/18 | +129/5 | -3 |
| Separate, 6 | 146 | 35/36 | +129/5 | -3 |
| Separate, 9 | 42 | 7/36 | +17 | -11/5 |
| Separate, 9 | 218 | 35/36 | +17 | -11/5 |

**Worked example.** Paired surcharge 6 at allowance 46: [6, 9]
loses 42 training matches in the binding subgroup, with a cutoff
of 13; incumbent [9, 12] loses zero. With the new budget, [6, 9]
is chosen on 1/10 of draws, from 13/42 without that restriction.
Both choices preserve the pooled allowance on every draw. At
10%, mean subgroup loss is 21/5, while 1/10 of draws still breach.
On the held fold, expected joint recoveries rise by 116/5 overall
and fall by 8/5 in that subgroup. Spend averages 21/10 rather
than 2 for deterministic local, or 97/42 in the uncapped lottery.

## Verification and limits

The independent literal oracle checked 36,960 interval/support
comparisons, including the mean-only, registered chance, restoring
and below-threshold cases. The synthetic held replay evaluates all
four views in six subgroups, and checks 8,064 held pair views and
8,064 opposite fit bits on 384 preselected histories. The
[archive](../studies/archives/competition-purpose-cp314-chance-capped-lottery.zip)
contains exact rationals, every outcome arm, and null/endpoint
controls. No historical archive was changed.

Lean proves that zero modeled breach probability with positive
mass implies a safe support and that a safe positive-mass
support can match or exceed the zero-risk lottery score. This
uses a scaled integer mean; it is not a Python refinement proof.
The strongest objection is that the optimizer uses modeled losses
relative to a fixed incumbent and a threshold exceedance says
nothing about the severity of a breach. These are training-vector
risks and expected synthetic held counts, not real-world risk,
welfare, empirical evidence, or guaranteed held subgroup protection.
Optimization covers at most two supports; cheaper or larger-support
alternatives are not proven equivalent.

[Next: look for exact upper bounds for arbitrary support](../prompts/314-next-research-step.md).
