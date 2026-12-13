# CP214: exact thresholds for informative silence

**Claim CP214-S:** At the same one-in-four delay rate, changing
which jobs are delayed produces two exact decision thresholds at
the named material receipt. The unique strict pure opening still
bids 3 throughout the admissible range.

## Matched model

The [prospective registration](../configs/informative-silence-line.json)
keeps the [CP213](missing-funding-notice.md) actual grant chance
17/24, charge 1, discount 3/4, cash-one dry fee 1/14 and all
opportunities. G is drawn after the actual opening award. At the
shared deadline, sellers choose whether to wait or retire after
seeing a negative notice, a positive notice, or a blank. Actual G
and any late notice are revealed after L. Early bidders see neither.

Write x for the joint probability of an unfunded job and a blank,
so the joint funded-and-blank probability is 1/4−x. The range is
0≤x≤1/4. The independent-delay point is x=7/96, not an endpoint.
A timely message is 75% correct conditional on each grant state and
delivery. All three public labels have positive probability throughout.
Both G labels are retained even where one has zero joint probability.
The binary no-delay model is a separate control.

## Complete partition

| Objective | Interior L roots in x | Points and intervals | Minimum supported opening deviation loss |
|---|---|---:|---:|
| Material, w=0 | 1/16, 7/96, 35/174, 13/60 | 11 | 529/2560 |
| Purpose, w=3 | 1/16, 181/916, 1267/6156, 13/60 | 11 | 21583/35840 |

These are all late unilateral deviation roots, including nonbinding
or off-path comparisons. Preserve all exact ties. There is no late
pure gap and no further H3 deviation sign root within an L interval.
The only strict pure opening bids 3 at each seat. The middle seller
offers base service under material scoring or extra service under
purpose scoring. Actual paid opening extra is 0 or 1/3 respectively.
Total H5 paid is 17/24 and paid H5 extra remains zero on the
supported openings. Purpose supported scores and cash outcomes do
not change, despite some off-path responses changing.

## Worked case: two thresholds, opposite shifts

At the named material f2 base3 win, the unnormalized differences
between waiting and retiring are:

| Notice | Joint-mass weighted difference | Decision as x rises |
|---|---:|---|
| Blank | 1/40 − (12/35)x | Wait then retire, tied at 7/96 |
| Negative | −1/24 + (29/140)x | Retire then wait, tied at 35/174 |
| Positive | 1/60 + (19/140)x | Always wait |

Each denominator for the true conditional score comparison is
positive, so normalizing does not change the sign. Silence becomes
worse news as more blanks come from unfunded jobs. Delivered negative
news becomes less bad, because timely messages are drawn from a
more funded pool. Neither selection effect changes actual G.

At each threshold, the model keeps both compatible pure physical
bundles. Values are averaged across the entire supported material
opening and actual downstream lotteries, not conditional on the
particular f2 receipt. The positive notice continues to induce waiting.

| Tied notice | Action on the tied notice | Fresh seller f5 paid | Expected H5 B1 exit fee |
|---|---|---:|---:|
| Blank at 7/96 | Wait | 1411/2304 | 55/2304 |
| Blank at 7/96 | Retire | 493/768 | 17/768 |
| Negative at 35/174 | Retire | 3485/5568 | 119/5568 |
| Negative at 35/174 | Wait | 833/1392 | 2/87 |

Thus the action reversal at the blank threshold increases fresh
seller payment and reduces fees across the threshold. The action
reversal at the negative threshold does the opposite. That is a
jump in the allocation of paid jobs and in modeled exit fees,
not a change in total payment incidence. Do not mix the figures
from different rows into an unattainable joint outcome.

## Evidence and limits

- **Exact finite computation:** affine rational enumeration over
  the whole line; independent normalized posterior and paired
  endpoint methods check all ten open intervals, all knots and
  the eight CP213 controls, including raw cash and payment bundles.
- **Machine-checked:** Lean verifies selected mass, sign, root
  and cash/payment identities, not the complete Python game.
- **Empirical:** none. A common observed deadline, exogenous
  state-dependent delay and the cash gate are assumptions. No
  causal effect, welfare ranking, private-signal game, novelty
  or broad market-selection result follows.

The comparison separates payoff and information as in
[Bergemann and Morris, 2016](https://www.econtheory.org/ojs/index.php/te/article/viewArticle/20160487),
without using their correlated solution concept.

[Replay archive](../studies/archives/competition-purpose-cp214-informative-silence-line.zip) ·
[Validation](validation.md#cp214-exact-informative-silence-line-13-december-2026) ·
[Next experiment](../prompts/214-next-research-step.md).
