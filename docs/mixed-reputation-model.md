# Exact partial pooling in the noisy reputation game

**Claim ID CP-G04.** The [pure-policy test](noisy-reputation-model.md)
found parameter regions where neither objective type delivers in any
pure discretionary outcome. Does that conclusion survive when types can
randomize delivery and the partner can randomize renewal?

**Strongest objection before outcomes.** A continuous support set is
not an equilibrium selection rule. Prices and accuracy remain
stipulated. Mixed strategies are internally consistent plans in this
particular game, not observed probabilities, a recommendation to
randomize, or evidence that agents learn to play these plans.
The binding benchmark is still an option supplied by the experiment.

## Complete support as rational regions

Use the prior game unchanged. Let a_M and a_P denote probabilities
of delivery given the private type; q_+ and q_− are renewal
probabilities given the public signal. Define delivery prevalence
m=(1−π)a_M+πa_P. Positive and negative received reports have positive
masses since h and f are interior. The sign of the partner's
conditional renewal gain after + is the sign of
m·h−(1−m)·f; after − it is the sign of
m·(1−h)−(1−m)·(1−f). Consequently the two thresholds are

    m_+ = f/(h+f)
    m_− = (1−f)/(2−h−f).

They coincide when h=f and switch order when evidence is reversed.
For a contemplated delivery the actor's utility gain is

    r·(h−f)·(q_+−q_−) − 1 + v.

To test a coordinate, use three **closed** cases. At probability 0,
the gain must be nonpositive; at probability 1 it must be
nonnegative; when indifferent, any probability in [0,1] is admissible.
An indifferent boundary can belong to more than one case. A positive
probability of an action is supported only if that action maximizes
utility. Since the two actor gains differ by 3/4, the two types cannot
both mix strictly inside (0,1) under the same receiver rule.

For each choice of coordinate cases, the probability restrictions
and payoff signs split into one closed sender region in
(a_M,a_P) and one closed receiver region in (q_+,q_−).
Each is a compact convex rational polygon, possibly a point or line.
For instance, a condition on the receiver's payoff is a bound on
m in the sender plane; an actor indifference condition gives a line
of equal renewal differential in the receiver plane. There is no
remaining product constraint across the two regions once their cases
are fixed. Enumerating all case choices and taking the union of their
products therefore covers all and only best-response/consistent-belief
solutions for these primitives. The binding arm fixes (q_+,q_−)=(1,0)
instead of enforcing receiver optimality.

Enumerate the intersections of the rational boundaries, including
the unit-box boundaries, and keep the feasible vertices. Closed
compact nonempty polygons, lines and points always have such vertices.
Project sender vertices onto m to get each interval; merge intervals
only if they touch or overlap. Report disconnected sets as such,
rather than treating their extreme endpoints as evidence for every
intermediate prevalence. The shapes have no probability weights.

## Prespecified witness

At π=1/2, h=3/4, f=1/4 and r=4 take

    (a_M,a_P)=(1/2,1)       (q_+,q_−)=(1,1/2).

Then m=3/4. The partner's probability of actual delivery is 9/10
after + and 1/2 after −. Renewing after + is strict; mixing after −
is optimal by indifference. The material actor's action gap is
4·(1/2)·(1/2)−1=0, whereas the purpose actor's gap is +3/4.
This is one mixed outcome, not the only credible outcome: both
types can still refrain when the partner declines after both reports.

## Design and evidence boundary

All 135 physical cells from the prior experiment were fixed before
this calculation and used under both institutions, including equal
and reversed report likelihoods. Signal probabilities at 0 or 1
remain outside this design; no off-path belief convention is added.
Computed probability regions and Lean statements answer a question
about the stipulated game. They provide no empirical frequency,
actual commitment adoption, welfare or survival result.

See [Spence](https://doi.org/10.2307/1882010) for informational
feedback in signaling and [Dekel–Ely–Yilankaya](https://cet.econ.northwestern.edu/dekel/pdf/evolution%20of-preferences.pdf)
for observability in an evolutionary model. We do not claim a new
general equilibrium or signaling theorem.

Design locked 2026-12-06 at 12:14 UTC, parent
3f4711b089be675eeaf048ff958d3ffbfa9db4c9, exact design-text SHA-256
2de6993cf42791cd93db55a33c6ab994bac85c18f8da50e574853fb1b7814f3b.
