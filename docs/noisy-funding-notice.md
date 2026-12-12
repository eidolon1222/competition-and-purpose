# CP209: a noisy notice changes who gets paid, not the opening bid

**Claim CP209-N:** In this finite game, a common 75%-accurate notice
changes the joint late payment and exit-fee outcome relative to no
notice and an uninformative public coin. Opening bids stay the same.

Public information does two distinct jobs: it changes what sellers
believe, and it gives them a shared event on which to coordinate
otherwise tied decisions. An early notice is not itself a grant.

## Matched design

The [prospective registration](../configs/noisy-funding-notice.json)
fixes actual grant chance at 17/24, charge at 1, the cash-one dry
fee at 1/14, and scores both material and purpose objectives.
The actual grant G is drawn after the named first award. Either
there is no notice or all sellers see a binary notice S before
the simultaneous stay-or-retire decisions at L. The notice
matches the actual grant state with accuracy a=1/2, 3/4, or 1
in either state. Actual cash and all actions are unchanged.
H3 sellers have not seen S or G. G becomes public after L;
a=1 is equivalent to perfect early disclosure.

Solve the L game once per available public label, using its
posterior over G. A seller can use that label, but cannot separately
choose what to do for each actual G within that same label.
Every actual G label is retained at perfect accuracy even when
its joint mass with a given S is zero. Compare pure strategies with
full continuations in all public L games, not only realized play.
H3 scores and cash outcomes use the joint receipt, notice and grant
lottery. Keep entire compatible vectors rather than mixing their
coordinate extrema.

## What changes

All 966 L subgames have pure support. All 360 H3 profile evaluations
leave the same strict pure opening for each objective: all sellers
bid 3; the middle seller f2 offers base service for material scoring
and the extra for purpose scoring. Actual paid H3 extra is 0 or 1/3,
respectively. Total H5 payment probability remains 17/24 and paid H5
extra remains zero on the supported openings, not on all deviations.
The purpose opening score and physical outcomes are unchanged at
these probes; the tightest deviation loss changes only in the
perfect-notice arm (3161/5120 to 9211/15360).

With no notice, the material middle seller is indifferent at its
named receipt. A fair public coin tells it nothing about funds and
does not change any L payoff or best response *conditional on the
label*. It can nevertheless wait on one face and retire on the
other. This adds an exact third joint outcome without raising its
score. The following are the modeled opening-outcome averages across
all named payees, not actual market data.

| Notice | Fresh seller f5 paid | Expected H5 B1 exit fee | Expected H5 B1 owner payout |
|---|---:|---:|---:|
| None, wait | 85/144 | 1/36 | 3/4 |
| None, retire | 17/24 | 1/48 | 9/16 |
| Fair coin | Both above, plus 187/288 | Both above, plus 7/288 | Both above, plus 21/32 |
| 75%, retire on S=0 / wait on S=1 | 119/192 | 13/576 | 39/64 |
| Perfect, retire dry / wait funded | 85/144 | 1/48 | 9/16 |

The three added-column entries in the fair-coin row form one
joint midpoint, not independent ranges. The 75% row is not any
of the coin's three pure joint outcomes. Its material f2 opening
score is 859/640, up 17/1920 from 4/3, half the 17/960 gain under
perfect notice. The other opening scores do not change.

### Worked receipt and two notice errors

For the named material f2 win (opening chance 1/3), the 75%
notice gives grant posteriors 17/38 on S=0 and 51/58 on S=1.
The wait-minus-retire score is respectively −17/190 and +17/290.
This makes f2 retire on S=0 and wait on S=1. The expected gain at
that receipt, carried through the opening lottery and discount,
is (1/3)(3/4)(29/48)(17/290)=17/1920.

- **False positive:** (S=1,G=0) has mass 7/96 given this
  receipt (7/288 including the receipt's opening chance).
  f2 waits, H5 is dry, nobody is paid for an award, and aggregate
  H5 dry fees are 1/7 with 27/7 owner payout, versus 1/14 and
  27/14 if f2 retires before H5. These are dry H5 amounts, not
  total cash across L and H5.
- **False negative:** (S=0,G=3) has mass 17/96 given this
  receipt (17/288 including its opening chance). f2 retires;
  the funded job is still paid, but f5 gets the whole award
  instead of sharing the half-probability lottery with f2.
  That difference is about who gets paid, not lost delivery.

## Evidence and limits

- **Exact finite computation:** separate literal and solver methods
  agree on all pure L/H3 vectors; the none/perfect endpoints
  match CP208 in both objectives. The fair coin matches all
  conditional L scores with no notice, not their unconditional
  joint outcomes. The archive retains all simultaneous deviations,
  compatible physical bundles and the two worked conditional errors.
- **Machine-checked:** Lean verifies a weight conservation identity
  and exact worked posterior, score and cash arithmetic. It does
  not verify the whole solver or truthful grant administration.
- **Empirical:** none. Symmetric accuracy, common access, no notice
  cost, and hard cash eligibility are assumptions. No effect size,
  general welfare result, mixed play, novelty or claim about
  market selection follows. No interpolation between these probes.

[Bergemann and Morris, 2016](https://www.econtheory.org/ojs/index.php/te/article/viewArticle/20160487)
separate payoff mechanics from signal structure in a general
strategic framework. Their correlated concept is not the fixed
public-signal pure solution computed here.

[Replay archive](../studies/archives/competition-purpose-cp209-noisy-funding-notice.zip) ·
[Validation](validation.md#cp209-noisy-common-funding-notice-12-december-2026) ·
[Next experiment](../prompts/209-next-research-step.md).
