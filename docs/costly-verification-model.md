# Paying for better evidence before delivery

**Claim ID CP-G05.** Better evidence about delivery can make renewal more useful, but a partner must choose and fund the verifier before seeing the type. Can the upgrade pay for itself across all credible continuations, or only some?

**Strongest objection before outcomes.** A generous continuation for Confirming and a pessimistic one for Basic can make the purchase look profitable even if nothing about the evidence makes it worthwhile. The model reports the entire set of differences under this freely paired benchmark, not a single profitable comparison or an adoption probability. An identical-technology placebo isolates this objection.

## Timing, actions and cash

1. The partner publicly chooses free Basic or Confirming at fee k. Confirming is an action only when the partner's liquid verifier budget B is at least k.
2. The actor privately learns its type and chooses whether to deliver. Physical affordances and preferences are those in [CP007](mixed-reputation-model.md).
3. The publicly chosen technology produces + or −. The joint likelihoods given actual delivery or nondelivery are fixed within that arm. The partner then freely renews or declines; purchase is not a renewal commitment.
4. Conditional payoff paths are those of CP007. The fee reduces partner cash only, at stage 1; it is sunk by stage 3. No extra actor payment, changed objective, or type-specific access is added.

Both benchmark pairs are physically ordered in the sense of [Blackwell (1953)](https://doi.org/10.1214/aoms/1177729032): independent flips with probabilities 1/2 and 7/24 respectively map the stronger pair to the weaker one. In the second pair, for example, 9/10 × 17/24 + 1/10 × 7/24 = 2/3. This is a fixed-state comparison of report channels, not a prediction in a game where the probability of delivery can change with the technology. [Matysková and Montes (2023)](https://doi.org/10.1016/j.jet.2023.105678) study costly receiver information in a Bayesian persuasion model; the game here instead prices a public verification technology before a strategic delivery decision. No novelty claim follows from the comparison.

## Projection and choice

At a sender point, let m be its unconditional delivery probability. At a receiver point, let q+ and q− be the probabilities of renewal after the reports. Expected partner continuation cash is

    u = q+ [m h − (1−m) f] + q− [m (1−h) − (1−m) (1−f)].

It is affine in either point while holding the other fixed. Writing each point as a convex combination of vertices makes its value a convex combination of vertex-pair values. The minimum and maximum are therefore attained at vertex pairs. In a single CP007 block the line between an attaining minimum pair and maximum pair stays in the polygon product; continuity gives every intermediate value. This does **not** fill gaps between blocks. Merge only intervals that overlap or touch.

For Basic support S and Confirming support T, form the exact set D = {t − s − k : t in T, s in S}, pairing continuations independently. For intervals [lT,uT] and [lS,uS] the difference image is [lT−uS−k,uT−lS−k]. Merge only after taking each interval pair's image. If the upgrade is affordable:

| Claim | Exact condition |
| --- | --- |
| Strict purchase possible / weak purchase possible | D intersects (0,∞) / [0,∞) |
| Strict refusal possible / weak refusal possible | D intersects (−∞,0) / (−∞,0] |
| Strictly robust purchase / strictly robust refusal | min D > 0 / max D < 0 |
| Explicit tie possible | 0 belongs to D, not merely its envelope |

If the upgrade is unaffordable, keep the Basic continuation as the available choice. Do not treat a hypothetical net payoff as an observed or supported purchase. The whole benchmark is set-valued: allowing independent continuations means adopting either technology when it is a stage-one best response for the chosen continuation pair. It does not impose a probability over these pairs.

When both types refrain and the partner declines both reports, both actor deviations are costly and the partner avoids taking a loss. This exact pooling continuation gives zero cash under either technology. Its contrast is −k, ruling out strictly robust purchase at positive fee (indeed also at zero fee). It does not rule out a strict purchase for some pair.

## Controls

- **Identical technology:** compare freely paired continuations versus literal pairing of the same continuation with itself. In the latter the difference is exactly −k for all costs that can be paid. This is a placebo, not a claim about a cross-technology selector.
- **Reversed labels:** swap the signs of both technologies and transport the renewal coordinate accordingly; conditional cash and feasible comparisons should be unchanged.
- **Money:** include k=0, equality of k and B, and inability to pay k. A tie is not adoption and infeasibility is not a negative realized outcome.

See the [frozen design](verification-design-lock-008.md), SHA-256 `2569b79b6d2ff262c87fb91694b82012e4631429eefaf9721452b7889613b0b4`, and the [results](updates/008-costly-verification.md). This is a one-decision synthetic game. It neither measures actual adoption nor ranks objectives by survival. The Lean package checks only specified arithmetic implications in its finite abstraction, not Python equilibrium completeness or the continuity argument.
