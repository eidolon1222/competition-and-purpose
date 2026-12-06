# Does better verification pay at the same delivery rate?

**Claim ID CP-G06.** The previous experiment let each report technology
have a different continuation. Here we retain the same Bayesian
continuations but constrain which ones are compared. We distinguish a
report's value **given the same delivery behavior** from the value a
company could get **if the better report changes what people do**.

**Strongest objection.** Holding behavior fixed can remove the very
mechanism a better report is meant to create. Exact matching is a
controlled diagnostic, not a normative equilibrium selection rule or
a causal estimate of what buyers would actually do. The [CP008
configuration](../configs/costly_verification.json) and the earlier
[continuation protocol](../prompts/008-next-research-step.md) fix the
priors, returns, costs, budget and four technology pairs used here. The
first read-only projection used the frozen grid before implementation;
the new code does not pick parameters for a desired outcome.

## Payoff and matching rules

Let m be the probability of delivery, h the positive-report chance on
delivery and f the positive-report chance without delivery. For a
discretionary, optimal renewal policy, partner cash is

    g(h,f,m) = max(0, mh − (1−m)f) + max(0, m(1−h) − (1−m)(1−f)).

Each term is the extra unconditional cash from renewing after one sign
when it is positive, otherwise zero. Randomizing on an indifferent
sign adds zero, not a range of partner cash. At a fixed m the partner
is solving an ordinary report-based decision problem; see
[Blackwell's comparison of experiments](https://doi.org/10.1214/aoms/1177729032).
The comparison is not by itself a ranking of games with different
behavior, or a novelty claim.

Compare Basic and Confirming continuation blocks under four rules:

1. **Independent:** all continuation pairs, as in CP008.
2. **Within 1/4:** the underlying delivery probabilities differ by no
   more than 25 percentage points.
3. **Exact prevalence:** both arms have identical m.
4. **Exact type behavior:** both arms have identical delivery
   probabilities for each private type.

These are nested restrictions at the same technologies and prices.
Subtract the upfront fee from Confirming partner cash only. If the
partner cannot pay that fee before the type draw, comparison flags are
unavailable, not fictitious losses.

### Why the last two rules coincide here

Delivery changes the purpose type's utility by exactly 3/4 more than
the material type's gain, at the same renewal rule. Both have the same
feasible actions. If the material type delivers with any positive
probability, its gain is nonnegative, so the purpose type's gain is
strictly positive and it delivers with probability one. Similarly if
the purpose type sometimes refrains, the material type has negative
gain and never delivers. This holds under both technologies and
includes indifferent mixed boundaries.

Thus supported sender points are on the two segments
(0,0) → (0,1) → (1,1) in (a_M,a_P) coordinates. With the common
prior 0 < π < 1 and m = (1−π)a_M + π a_P, the point is uniquely
(0,m/π) for m ≤ π, and ((m−π)/(1−π),1) otherwise. Equality of m
therefore identifies the same underlying sender point **in this
model**. This equivalence need not survive hidden types with different
feasible menus, a changed prior, or technologies that change the
ordering of delivery gains.

### Sharp finite support and endpoint witnesses

A sender polygon is convex and projects onto a compact m interval.
Any m within it can be obtained by interpolating between attaining
sender vertices. Partner best response cash is then g at that m.
For each block pair the scalar product is a rectangle; the slack or
exact restriction cuts it by two half planes or a diagonal. The
feasible part is compact and connected. The difference in g values
is affine between report-payoff kinks. Its extrema occur at the
vertices of the resulting partition, including intersections of
the slack boundary with these kinks. All intermediate values occur
**within that block pair** by continuity. Between distinct block
pairs there need not be any interpolation. The report retains union
components and attaining continuations for their endpoints.

The exact same all-N/decline pair is always feasible in every
rule and has contrast minus the fee. So stricter matching does not
turn a paid upgrade into a guaranteed best choice. None of the
model comparisons is estimation of behavior or observed gains.

See the [worked result](updates/009-matched-verification.md) and
the [next research prompt](../prompts/009-next-research-step.md).

## Candidate verification

Run from the root of a checkout containing these additive files:

```sh
python -m unittest discover -s tests -v
python formal/verify.py
bash formal/candidates/matched-verification/check.sh
python -m competition_purpose.matched_verification --config configs/costly_verification.json --output results/matched-verification
```

[Standalone proofs](../formal/candidates/matched-verification/CompetitionPurpose/MatchedVerification.lean)
remain outside the base audit registry until incorporation. The
standalone gate checks their exact names and axiom dependencies with
Lean 4.19.0. The Python command executes the candidate independently
of the base CLI. The checked-in report directory records
results and provenance. Runtime/Git provenance can vary on replay;
numeric tables and indexed model artifacts should not.

At incorporation, register the new module and declarations in the
integrated audit and add the CLI step to the existing research workflow,
preserving both other research tracks. No hosted CI or main publication
is implied by these instructions.
