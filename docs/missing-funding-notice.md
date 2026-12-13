# CP213: a missing notice can mean different things

**Claim CP213-B:** With the same one-in-four delay rate and 75%
accuracy among timely messages, silence can make the modeled
middle seller wait, retire, or be indifferent. The unique strict
opening remains price 3 in each tested law.

## What was held fixed

The [prospective registration](../configs/missing-funding-notice.json)
keeps grant chance 17/24, charge 1, discount 3/4, cash-one dry fee
1/14 and all cash and bid opportunities. G is drawn after the
actual H3 award. At the shared deadline, all sellers simultaneously
see a negative notice, a positive notice, or no notice yet. They
then choose whether to wait or retire. Actual G and any late
notice become public after L. Earlier bids see neither. Actual
G, never a message, determines spendable buyer cash.

Three arms hold the deadline-miss rate at 1/4. The conditional
delay pairs for unfunded/funded jobs are (1/4,1/4), (6/7,0),
and (0,6/17). Timely notices are 75% correct within each actual
state, so all three have unconditional correct-on-time mass
9/16 and incorrect-on-time mass 3/16. Which jobs appear among
timely messages differs. The CP211 no-delay control has only two
applicable public L games. All delayed arms have three, and both
actual G labels are retained even when a joint outcome has zero mass.

## Worked case: silence and negative news are different

For the material seller f2 when it wins the opening base-service
award, here is the funding belief and its optimal action under
each public outcome. The named receipt has opening probability
1/3; the entries are probabilities for that receipt conditional
on the displayed message, not grant probabilities assigned to
a different seller or cash paid.

| Delay rule | Negative notice | Positive notice | No notice yet |
|---|---|---|---|
| Independent of funding | 17/38, retire | 51/58, wait | 17/24, tie |
| Only unfunded jobs can be delayed | 17/20, wait | 51/52, wait | 0, retire |
| Only funded jobs can be delayed | 11/32, retire | 33/40, wait | 1, wait |

For dry-only delay, the negative notice has G=0 mass 3/96 and
G=3 mass 17/96. Its posterior funding chance is therefore
17/20, above f2's waiting threshold of 17/24. That is why
even a *negative* message can induce waiting, without any change
to notice quality conditional on each grant state and delivery.
Silence itself has no information in the independent arm; the
seller can choose either tied action. Those are two admissible
pure continuations, not a probability that the seller randomizes.

## Joint material settlement outcomes

| Delay rule | Fresh seller f5 paid | Expected H5 B1 exit fee | Expected H5 B1 owner payout |
|---|---:|---:|---:|
| None (separate control) | 119/192 | 13/576 | 39/64 |
| Independent; wait on silence | 1411/2304 | 55/2304 | 165/256 |
| Independent; retire on silence | 493/768 | 17/768 | 153/256 |
| Only unfunded jobs can be delayed | 85/144 | 11/504 | 33/56 |
| Only funded jobs can be delayed | 39/64 | 13/576 | 39/64 |

Each row is a compatible outcome jointly averaged over actual
named payees, notice deliveries, grants and H5 awards. Neither
extremum from a row should be combined with a different
strategy's fee or payout. Total H5 paid is still 17/24 everywhere
on the supported openings and paid H5 extra is zero. Only
payment allocation and cash differ, not delivery incidence.

All 1,518 late subgames have some pure support, and 360 opening
profile evaluations preserve the same strict pure outcome by
objective: all sellers bid 3, with f2 selling base service under
material scoring or extra service under purpose scoring. Paid H3
extra is respectively 0 or 1/3. Purpose supported scores and
settlement are unchanged, though the dry-only rule reduces the
minimum deviation loss from 3161/5120 to 21583/35840.

## Evidence and limits

- **Exact finite computation:** independent joint-mass and literal
  normalized-posterior solvers agree on every pure L support and
  H3 score vector. Separate raw H5 settlement checks match each
  supported joint bundle. Both CP211 no-delay controls match.
- **Machine-checked:** Lean verifies the worked masses, beliefs
  and cash/payment arithmetic, not the full strategic model.
- **Empirical:** none. The causes of delay, deadline, common
  observability and cash gate were stipulated. A missing
  administrative notice is not itself proof of a missed grant.
  No interpolation, hidden signal correlation, mixed strategies,
  welfare or market-selection inference follows.

[Bergemann and Morris, 2016](https://www.econtheory.org/ojs/index.php/te/article/viewArticle/20160487)
distinguish the payoff game from the information structure. Their
correlated concept is not the fixed public-notice pure criterion here.

[Replay archive](../studies/archives/competition-purpose-cp213-missing-funding-notice.zip) ·
[Validation](validation.md#cp213-missing-funding-notice-at-matched-delay-13-december-2026) ·
[Next experiment](../prompts/213-next-research-step.md).
