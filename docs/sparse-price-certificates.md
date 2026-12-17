# CP315: Two pairs already reach the global training score

**Finite synthetic result.** A larger lottery cannot beat the
CP314 two-pair training score in any of the 128 registered rows.
This holds for any probability distribution over the same 21
affordable fixed additions, not merely for portfolios with at
most two supported pairs. Sixty rows already reach the maximum
score of any individual candidate. The other 68 have a matching
certificate with one nonnegative price; two prices are needed
only in a constructed test, not in these cases.

## What was certified

[Registration](../configs/sparse-price-certificates.json) uses
all of [CP314](chance-capped-lottery.md)'s 24 allowances, the same
two held folds and six training strata, fixed positions and cap
3, five chance budgets and each distinct restoring threshold.
Training is still on the opposite structure; held outcomes
are not read by the certificate search. The verifier checks the
replayed CP314 probability masses, exact training objective,
all eight constrained means and the actual expected cost.

For candidate `i` with expected-constraint entries `x_i` and
training score `s_i`, a certificate is a table inequality
`s_i <= alpha + lambda*x_i` for *every* candidate, with every
price in `lambda` nonnegative. Taking the weighted mean and
applying the original caps `b` bounds the training score by
`alpha + lambda*b`. If this equals the score already achieved
by a feasible policy, the bound is sharp for arbitrary support.

Choose at most two nonzero prices by exact rational score-plane
intersections. At equality a nonzero price requires its cap to
be tight in the feasible lower-bound policy; the main search
prunes slack caps and an independent projection checks all axes.
If no matching sparse witness exists, retain the price-free
upper bound but do not infer a better larger-support policy.

## Which constraint supplies the matching price?

| Matching price used | Rows |
|---|---:|
| None: achievable score already equals the highest candidate score | 60 |
| Pooled incumbent loss | 20 |
| Conditioned/lower-upper subgroup incumbent loss | 21 |
| Chance that a draw breaches any limit | 27 |
| Two nonzero prices | 0 |
| Unresolved | 0 |

**Worked example.** With paired folds, surcharge 6, allowance 46
and chance cap 1/10, the incumbent scores 282 and the riskier
pair [6, 9] scores 560. A single risk price 278 and intercept
282 satisfy `score <= 282 + 278 * breach_indicator` for every
candidate. Every feasible lottery therefore scores at most
`282 + 278/10 = 1549/5`. CP314 attains it by drawing [6, 9]
on 1/10 of draws. Adding more pairs cannot raise that expected
training score under the same constraints. A price here is a
mathematical coefficient, not actual expenditure.

## Verification and limits

Validated 4,736 zero/one/two-axis feasibility comparisons and all
2,688 original candidate-price inequalities for the selected bounds.
The independent projection included axes pruned in the main search.
The [archive](../studies/archives/competition-purpose-cp315-sparse-price-certificates.zip)
contains exact rational bounds, candidate slacks, feasible witness
masses, and control cases where two prices are necessary or a sparse
certificate is absent. In particular, a failed sparse search can
occur either with or without a genuine larger-support advantage.

Lean proves weak duality for a finite scaled integer calculation,
given nonnegative masses and prices, candidate inequalities, feature
bounds, and the explicit identity equating charges by outcome and
by feature. It does not formalize the Python export, identify optimal
policies uniquely, or validate the model empirically. Equal expected
training score need not imply equal held recovery, costs, or real
welfare. The result is limited to this menu and the 128 registered
synthetic constraint rows, not unseen budgets or histories.

[Next: test uniqueness and bounds on near-optimal lotteries](../prompts/315-next-research-step.md).
