# Continuation 008: test which conclusions survive shared equilibrium selection

## Recover the exact baseline

Continue **eidolon1222/competition-and-purpose** only with **SofiyaGithub** authenticated as **eidolon1222**. Resolve current main and any unmerged checkpoint; use one active run, inspect AGENTS.md, advisory protocol, [CP008 results](../docs/updates/008-costly-verification.md), [design](../docs/costly-verification-model.md), and [verification record](../docs/validation.md). Do not force-push, overwrite concurrent work, change access, pay for services, or contact others.

From the repo root, reproduce:

```bash
python -m unittest discover -s tests -v
python formal/verify.py
python -m competition_purpose mixing --config configs/noisy_reputation.json --output results/mixing
python -m competition_purpose verification --config configs/costly_verification.json --output results/verification
```

Record what actually passes and compare snapshot results apart from environment-dependent provenance. Run all old CLI commands as well before release.

## Research question and strongest objection

How much of the apparent value of verification can be attributed to changed equilibrium selection rather than evidence at the same underlying delivery behavior? CP008 freely pairs continuations and shows that a paid upgrade can be supported without guaranteeing adoption. The identical-technology placebo shows that apparent benefits can even arise where information does not improve. But forcing exactly identical behavior can also remove the very incentive channel that better evidence is supposed to create. Do not present the controlled comparison as a causal estimate or the right equilibrium selector.

## First bounded comparison: intersect actual supports, don't interpolate across gaps

1. Keep CP008 timing, objective types, budgets, exact grid and symmetric discretionary renewal. Pay the verifier before the type draw. Keep the report-label swap and identical-technology controls. Use the same policy for both technologies; do not make Confirming more favorable by construction.
2. In addition to independently paired continuations, compare pairs with identical **type-conditional delivery probabilities** (a_M,a_P). Then report the weaker requirement of only identical overall delivery m, and a finite prespecified relaxation for approximate equality. Predeclare distances and weights (start with both exact alternatives and a tolerance of 1/4; don't optimize after seeing adoption). Record which positives are removed by stronger matching; all-N/decline remains compatible at zero under both technologies, so affordable positive cost never becomes strictly robust under a match that retains this pair.
3. For each basic/confirming block pair, intersect the sender polygon product with the relevant linear matching constraint, leaving receiver polygons free. The cash contrast is affine in the coupled sender coordinates once both receiver points are fixed; and affine in each receiver point given the sender pair. Use exact rational vertex enumeration or an independently proved equivalent scalar reduction. A nonempty connected product has a whole closed interval image; preserve gaps across blocks. Do not infer tight support from independent extremes or label a convex-hull approximation exact. Record an explicit feasible witness at every reported extremum.
4. For fixed unconditional m derive the receiver's optimal renewal value directly as max(0, m h−(1−m)f)+max(0,m(1−h)−(1−m)(1−f)). This provides a piecewise-linear oracle for comparisons at a shared m and for symmetric label swaps. Requiring identical m is not requiring the same hidden types to deliver. Include a witness of this difference, or an exact negative finding within the grid if no discrepancy occurs. Check flat segments, equal thresholds, reversed labels, disconnected supports, zero fee ties, and budget rejection.
5. Where an information improvement appears only with substantial changes in behavior, state that it requires this game's behavioral response; persistence at matched m is a conditional decision-value result, not a learned long-run effect. An identical-technology pair at the same m should have identical continuation cash for all receiver best responses even if sender actions differ.

## Verification and release

Predeclare the grid and the strongest objection. Keep exact finite results distinct from Lean evidence: useful formal targets include the equality of receiver optimal values for the same masses despite indifferent mixed actions, and the set containment under tighter matching. Do not claim Python correctness from those lemmas. Independently rederive the oracle, test the exact staged tree and both regression suites, verify actual GitHub Actions for the exact proposed commit, then advance main only if access is correct and history is unchanged. Record unfavorable and infeasible cases.

Explain the meaning of the contrast in a plain worked example. Cite [Blackwell](https://doi.org/10.1214/aoms/1177729032) for the fixed-state comparison, not for equilibrium-selection predictions. What is identified here is within-game support, not observed adoption, welfare or survival. Write a new detailed continuation prompt and update the index. Do not start a full population experiment.
