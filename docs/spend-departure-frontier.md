# CP321: No cheaper lottery fully restores the old flexibility

**Exact finite model result.** In all fourteen comparisons where the
old expected-spend cap cut flexibility in [CP320](exact-equal-spend.md),
the cheapest lottery that restores the prior maximum costs exactly
as much as the previously selected [CP318](continuous-tolerance-curve.md)
witness. A cheaper lottery can recover part of the loss, never all
of it in these cases. The other 242 exact fixed-spend controls are
unchanged and were not selected for new budget sweeps.

| Score-loss tolerance | Fully traced curves | Cheaper full restorations | Additional expected spend needed |
|---:|---:|---:|---|
| 1 credit | 7 | 0 | 2/219 (surcharge 6), 11/2454 (surcharge 9) |
| 5 credits | 7 | 0 | 10/219 or 1/36 (surcharge 6), 55/2454 (surcharge 9) |

## What changes and what stays fixed

The [registration](../configs/spend-departure-frontier.json) varies only
the expected-spend cap. It retains all 21 individually affordable
two-offset pairs, the original nine other caps (including the signed
score floor and breach-probability cap), and the outside-tight-set
objective. Independent alternative-objective certificates establish
the minimum feasible spend and minimum spend that restores the old
exact outside mass. The latter is not inferred from the cost of the
old selected witness. At the minimum feasible spend, the outside
mass is zero in all fourteen cases.

A line from nonnegative prices is a global upper bound; mixing the
two endpoint lotteries yields a feasible chord. When the same line
meets both endpoints, these bounds coincide for every spend cap in
between. When they do not, the procedure checks the exact intersection
of the endpoint bounds. There are 57 certified budget nodes and
43 certified intervals, including splits at the reporting anchors.
After ignoring splits with equal adjacent slopes, thirteen curves have
one slope break and one has two. No untested gap is filled in by
assuming smoothness.

**Worked example.** With separate folds, surcharge 6, allowance 146,
chance cap 1 and a five-credit score-loss tolerance, the exact maximum
is 65/1462 (4.45%) at expected spend 107/36. It rises to 431/6144
(7.01%) at spend 18385/6144, where the slope changes, and reaches
17/225 (7.56%) at spend 3. The second exact optimization verifies
3 is the cheapest full restoration: an extra 1/36 of a modeled
spend unit above the zero-loss reference.

## Verification and limits

The [archive](../studies/archives/competition-purpose-cp321-spend-departure-frontier.zip)
recomputes CP320 and checks 1,785 original point inequalities
(including both kinds of auxiliary LP), original feasible masses
and caps, exact primal–dual equality, and complementary slackness.
Lean proves conditional scaled interpolation and affine matching
identities; it does not verify Python, the fitted choices, or
observed buyer behavior. A cheaper restoration could exist under
a different menu or different loss/chance caps. These selected
synthetic cases are not evidence about real spending, outcomes,
causal effects, or held-out generalization.

[Next: compare relief of individual loss caps at the old target](../prompts/321-next-research-step.md).
