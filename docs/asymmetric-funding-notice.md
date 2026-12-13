# CP211: equally accurate funding notices can have unequal consequences

**Claim CP211-E:** At the same 75% overall notice accuracy, trading
missed grants for false funding alerts changes material sellers'
payment chances, exit fees and scores. The strict pure opening
remains unchanged at all three tested error mixes.

## What was held fixed

The [prospective registration](../configs/asymmetric-funding-notice.json)
uses CP210's grant chance p=17/24, charge 1, discount 3/4, explicit
dry cash-one fee 1/14, and all existing cash and bid opportunities.
The grant is drawn after the actual opening award. Every seller
sees the same public notice S before the simultaneous L decisions.
The actual grant G is shown after L and controls spendable buyer
cash. The opening bidders see neither S nor G.

Let t be the chance of a positive notice when funded, and u the
chance of a negative notice when unfunded. For the three notice
arms, pt+(1−p)u=3/4. The overall error chances are 1/4 in every
arm, not the unweighted average of the two error rates. The
no-notice arm is a separate comparison. We keep both named G labels
at zero joint mass and require pure support in off-path as well
as on-path public L games. A seller can act on its current notice,
not choose independently for each as-yet-hidden actual grant.

## Results

All 966 L subgames have some pure support; across the 360 H3 profile
evaluations the only pure opening is strict and bids 3 at each
seat. The middle seller offers base service for material scoring
and the extra for purpose scoring. Paid H3 extra is 0 or 1/3
respectively. Total H5 payment is 17/24 and paid H5 extra zero
on every supported opening, not on all deviations.

In the material case, the results below average jointly over
the opening's named payees, actual funding, notices and H5 awards.
The error columns are joint probabilities under the notice law,
not individual seller frequencies.

| (t,u) | False positive | False negative | Fresh seller f5 paid | Expected H5 B1 exit fee | Expected H5 B1 owner payout |
|---|---:|---:|---:|---:|---:|
| (11/17,1) | 0 | 1/4 | 91/144 | 1/48 | 9/16 |
| (3/4,3/4) | 7/96 | 17/96 | 119/192 | 13/576 | 39/64 |
| (1,1/7) | 1/4 | 0 | 85/144 | 3/112 | 81/112 |

Shifting the entire error mass from false negatives to false
positives reduces f5's payment chance by 1/24 and raises modeled
expected dry exit fees by 1/168, without changing total paid jobs.
Relative to no notice, the material f2 opening score gains are
11/960, 17/1920 and 17/6720 in the table order. Its score is
not the same thing as its paid H5 probability: the latter rises
from 11/144 to 17/144 between endpoints. The other opening
scores do not move. In the purpose case, the opening scores
and physical outcomes stay fixed while off-path options can change.

### Worked receipt

When f2 wins the first base-service job, with probability 1/3 in
the material opening, it retires after a negative notice and
waits after a positive notice in all three arms. At the endpoint
with no false positives, a positive notice guarantees funding;
a negative notice still leaves a 6/13 funding chance. With no
false negatives, a negative notice instead guarantees no funding;
a positive notice leaves a 17/23 chance.

A missed grant at this receipt makes f2 retire and gives f5 the
entire paid H5 award rather than half. A false funding alert
makes f2 wait, but the job cannot pay; aggregate dry H5 exit fees
are 1/7 instead of 1/14. At the two extremes the relevant error
has probability 1/4 *conditional on this named opening receipt*,
or 1/12 after weighting by the chance of that particular receipt.
These are modeled coincidences of notice, grant and award, not
promises, spending authorization, or empirical observations.

## What the checks establish

- **Exact finite computation:** separate joint-mass and literal
  normalized-posterior solvers agree on every L support and H3
  payoff vector. Independent raw settlement checks agree on every
  supported realized bundle. The four CP209 no-notice and symmetric
  control arms match. No inference between the three error mixes.
- **Machine-checked:** Lean checks conservation at equal correctness
  and exact worked probabilities, scores and fees. It does not
  certify the full strategic model or Python enumeration.
- **Empirical:** none. The cash boundary, accuracy and universal
  access to costless notice are assumptions. Changing who gets
  paid is not a welfare result, historical forecast, or evidence
  of market selection.

[Bergemann and Morris, 2016](https://www.econtheory.org/ojs/index.php/te/article/viewArticle/20160487)
distinguish the payoff game from the information structure; their
correlated concept is not the fixed public-notice pure criterion here.

[Replay archive](../studies/archives/competition-purpose-cp211-asymmetric-funding-notice.zip) ·
[Validation](validation.md#cp211-asymmetric-notice-at-equal-accuracy-13-december-2026) ·
[Next experiment](../prompts/211-next-research-step.md).
