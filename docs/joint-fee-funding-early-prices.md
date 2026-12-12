# CP198: Initial price 3 survives joint changes in fees and funding

**Question.** Could changing both the dry exit fee and later funding
probability destabilize early bidding even though the earlier fee edge
and funding line did not? In this registered game, no. On the entire
closed square, there is one strict pure H3 profile in each arm: all
three sellers bid price 3, with f2 offering base work under the
material objective and extra work under the purpose objective. This
holds under both service charges. It does not imply that off-equilibrium
moves are ranked identically or that the full strategy is unique.

## What was held matched

The CP188, CP190, CP192 and CP197 rules and projections are unchanged.
The two outer sellers can wait, bid 3 or bid 4; f2 can wait or offer
base or extra at either price. There are 45 early profiles, 69 named
H3 receipts and eight deviations per profile, the same offers for
both objectives. f2's extra preference weight is 0 or 3 and only
actual paid extra earns it. A tied lowest bid is resolved by the
actual named award lottery, with no second award or guessing who
gets paid. The L service charge is 0 or 1, and sellers observe the
receipt before waiting or retiring. The later funded or dry branch
is revealed before H5, not before L. Carry the original seven
fee strata at p = 1 even though the dry branch has zero score weight.

For each of 95 CP197 H5/L strata, we reconstructed a jointly attained
L value function at every public history, and compared the values of
all alternative attaining forms on every hull vertex. Then each H3
profile's payoff is its immediate capacity/owner-credit/paid-extra
score plus a single 3/4 discount of the conditional L value,
averaged over actual named award probabilities. Raw strategy
multiplicity is not a probability. Within each stratum the
payoff and unilateral gains are affine in (p, u), where
u = (1−p)·x for exit fee x and funding probability p.

## Exact support and the adverse comparison

An affine gain's extrema on the closed hull occur at vertices;
this includes line and point strata. Each supported profile was
checked against all eight moves with every gain negative. The
guaranteed minimum losses were **7/40, 1/5, 7/15 and 331/640** in
the order (material,0), (material,1), (purpose,0), (purpose,1).
Each of the other 44 profiles per arm has **one named deviation**
that improves strictly throughout the whole square, not merely
different improving moves found at sampled points. There are
176 such exclusion witnesses. Fee cells, rays, exact ties and
full-funding slots were checked separately; no inference by
continuity across differently labeled cells was needed.

The preflight identifies seven strata with an interior H3 gain
zero: three polygon interiors and four exact fee rays. All seven
involve the same comparison and its outer-seller mirror in the
purpose arm with charge 1. We kept these off-support changes
rather than claiming universal dominance. Complete H3 subdivision
was unnecessary for pure support because every relevant strict
certificate covers the whole hull. Other tied comparisons can
remain tied without rescuing an excluded profile.

**Worked example.** Suppose one outer seller bids 4 and the other
waits. Compare f2's extra at 4 with base at 3. Extra at 4 now ties
for the H3 award, while base at 3 wins it outright. In the high
funding cells containing this cutoff, the gain from switching to
extra at 4 is **19/40 − (639/1280)·p + (9/40)·u**. The base-at-3
payoff's fee coefficient in u is −9/20, twice the magnitude of
extra-at-4's −9/40, when the other comparison inputs are held
fixed. So a higher fee favors extra at 4 *relative to* base at 3,
even though it lowers both payoffs there.

At 96% funding, the gain is **−17/4000** at fee 0, **zero at 17/36**,
and **+19/4000** at fee 1. On the cutoff the funding probability
is (608+288x)/(639+288x): it rises from 608/639 at fee 0 to
896/927 at fee 1, recovering 656/687 at fee 1/6. This is a genuine
preference reversal conditional on those rival bids, not a second
pure equilibrium. At p = 1 this gain is −31/1280 regardless of fee.

## Verification and limits

The independent literal graph solver and canonical sweep agree on
all **104,220 vertex payoff coordinates**, hence on the affine
payoff restrictions that produce the **136,800 directed**
comparisons over 380 arm/stratum combinations. The independent
method matches every same-deviation certificate and both mirrored
cut records. CP194's 12 entire probe arms, CP195's 28 dry-edge
arms and CP196's 60 exact affine arm/stratum packages match.
The CP187 old price-restricted comparison agrees at all 64
applicable endpoint rows (1,536 gains); 9,120 comparisons satisfy
the older fee-slab envelopes, a weaker control than matching
every prior interior score. No new physical settlement calls;
the registered scientific run counts 1,595,045 operations.

See [registration](../configs/joint-fee-funding-early-prices.json),
[archive](../studies/archives/competition-purpose-cp198-joint-fee-funding-early-prices.zip),
[validation](validation.md), and [next prompt](../prompts/198-next-research-step.md).
Lean checks scoped affine positivity and arithmetic; it does not
prove the Python reduction or the complete game. The strongest
remaining objection is that the study varies exogenous funding
uniformly across actual early receipts. A publicly specified
response of funding to observed performance can change which
conditional continuations get averaged. No claim for such feedback,
mixed equilibrium, new menus, long-run competition, causal
observations, or Land's broad thesis.
