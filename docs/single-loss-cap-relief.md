# CP322: One subgroup cap can substitute for spend in 13 of 14 cases

**Exact finite model result.** With expected spend fixed at the
original zero-loss reference, relaxing one particular subgroup
mean-loss cap restored the previous maximum flexibility in 13 of the
14 [cost-sensitive comparisons](spend-departure-frontier.md). In the
last case, removing that cap entirely still fell short. Removing
any of the other six mean-loss caps made no difference in any of
the fourteen cases. The 242 other fixed-spend comparisons are
unchanged controls, not new relief experiments.

| Relaxed mean-loss coordinate | Arms | Restored old maximum | Still below target even with cap removed |
|---|---:|---:|---:|
| Coordinates 0, 1, 2, 3, 4 and 6 | 84 | 0 | 84 |
| Subgroup coordinate 5 (zero-based) | 14 | 13 | 1 |

## Like-for-like relief

The [registration](../configs/single-loss-cap-relief.json) keeps the
21 individually affordable actions, the fixed expected-spend cap,
score floor, chance cap and objective. Only one mean constraint is
changed at a time. In particular, the indicator for a chance breach
is still calculated against the **original** loss caps; changing the
mean cap does not redefine which draws count as breaches.

Dropping a zero-priced constraint leaves the same feasible witness
and upper certificate on the reduced problem. All 84 such arms were
checked this way. For the other 14, an exact program first tests
whether the previous target is reachable at all with the cap
removed. If it is, a second program minimizes the original loss
coordinate while attaining at least that outside mass. In all 13
restorations the exact relief also equals the target gap divided by
the original positive price. No guarded or ambiguous cases remain.

**Worked example.** With surcharge 6, allowance 40 and score
tolerance 1, the matched-spend value is 13/1462 and the old target
is 3/146. Raising coordinate 5's mean cap from 10 by exactly
2488/4453 (about 0.559 loss units) restores the target at spend
41/18. The required relief is exactly `(3/146 − 13/1462) /
(61/2924)`. With surcharge 6 and allowance 146 at tolerance 5
instead, dropping coordinate 5 raises the maximum from 65/1462 to
151/2700 (5.59%), still below 17/225 (7.56%). That shortfall is
53/2700, not a zero relief estimate.

## Verification and limits

The [archive](../studies/archives/competition-purpose-cp322-single-loss-cap-relief.zip)
recomputes CP321 and verifies 4,389 original-coordinate point
inequalities (including reused certificates), normalized witnesses,
all retained caps, exact primal–dual equality and complementarity.
Lean proves conditional substitution and gap bounds in scaled
integer arithmetic, not that Python implements them or that these
caps describe actual losses. Loss and spend units are not directly
comparable without a conversion rule. This is a fixed-menu synthetic
counterfactual, not held validation, measured welfare, or evidence
about a real buyer's choices.

[Next: trace how loss-cap relief changes the minimum restoring spend](../prompts/322-next-research-step.md).
