# Parallel study CP-ID01: identifying a purpose from choices

## Status and scope

Design record written before running the new identification analysis on 6 December 2026. Starting repository revision: `0878e1b033857b5954b8f9b79e78c1e3b5ec3d1a`. The renewal benchmark originates at `e22655342f675c7f8b494a979b69ecf5e3bceb43`; verify the relevant files are unchanged before describing it as the same benchmark. This is a local computational planning record, not an external preregistration.

The parallel branch is `research/objective-identification`. The primary research track's latest prompt and models remain intact. This study inverts the perfectly observed renewal fixture; it does not extend the noisy or mixed equilibrium solver, infer empirical motives, or introduce population selection.

## Question and strongest objection

Which nonnegative values of a stable delivery preference are consistent with observed feasible choices, and which extra incentive contexts narrow that set? A known payoff, feasible menu, and partner continuation are assumptions, not facts inferred from the chosen action. Unknown counterfactual responses and a persistent unknown institutional rule must be retained explicitly. An attractive small identified set can be an artifact of incorrectly treating these inputs as known.

## Mathematical specification

The material consequence is `m(a)` for `a` in `{N,D}`. The objective is `m(a) + v * 1{a=D}`, with `v >= 0` in a fixed material utility normalization. Let `delta = m(D) - m(N)`. When both actions are feasible, a weakly optimal observed D requires `v >= -delta`; N requires `v <= -delta`. Intersect with `v >= 0`, retaining equality. If D is unaffordable, N imposes no preference restriction and an observation of D contradicts that menu. No unearned later receipt pays the upfront expense.

For a fixed context and observed action/partner response, enumerate all credible partner continuations consistent with that observation. Union their compatible value sets. For unrelated unknown continuations in several contexts, intersect those per-context unions. For a common unknown institutional hypothesis, union over hypotheses of the intersection across contexts. Never swap these quantifiers silently. Every admissible joint hypothesis must be specified before using it; shared identity alone does not justify excluding another credible tie-breaking rule.

All computed sets use exact rational endpoints, closed finite boundaries, and a distinct unbounded endpoint. Keep disconnected unions disconnected. Fractions in the implementation are an exact representation of rational-input bounds on a real-valued preference; no finite grid over v establishes the mathematical identification result.

## Declared analyses and controls

1. Reconstruct the existing renewal grid: budgets `{0,1}`, delivery cost `1`, each actor renewal return in `{0,1/4,1/2,1,3/2}`, each partner surplus in `{-1,0,1}`. This gives 450 paired primitives / 900 typed games at values `0` and `3/4`. Query all four action/response signatures per primitive, including signatures ruled out by feasibility, credibility, or optimality. These are compatibility queries, not observed data.
2. Independently check the published 225 affordable pair classification: 159 identical supports, 56 overlapping but nonidentical, 10 disjoint; another 225 pairs have unaffordable delivery. Report a mismatch if found rather than forcing those counts.
3. Conditional-renewal controls with cost one and return `r` in `{0,1/4,1/2,1,3/2}`; retain both choices at the two type-specific boundaries. At `r=3/2`, repeat a D observation to show why repetition alone need not narrow preferences.
4. A stable-value incentive sequence: observe D with return `3/10`, then N with return `1/5`, under credible renewal only after D, common cost one, and affordable cash. Compute the compatible set after each observation. This is a designed synthetic intervention, not an empirical experiment or estimate.
5. Unknown off-path response: a partner indifferent after N can choose R or X; retain both when only its observed D response is known. Compare with conditioning on the complete partner policy.
6. Two explicit persistent institutional hypotheses, both credible in both contexts. Hypothesis A chooses X after an indifferent N and R after an indifferent D; B chooses R after an indifferent N and X after an indifferent D. Strictly optimal responses override either convention. Context one has budget/cost 1, returns `(r_N,r_D)=(3/4,3/4)`, surpluses `(0,1)`, and observed `(D,R)`. Context two has budget/cost 1, returns `(1/4,3/4)`, surpluses `(1,0)`, and observed `(N,R)`. Compare stable A-or-B with allowing a different hypothesis in each context. Explicitly label the restriction to these two hypotheses; permitting all four tie conventions is a separate sensitivity control.
7. Joint inconsistency control: keep context one above; in context two use budget 1, cost `3/4`, returns `(0,3/4)`, surpluses `(1,0)`, and observed `(N,R)`. Test stable versus context-specific A/B without assuming that either must be feasible.
8. Empty-set interpretation: under assumed cost one, D at return zero and N at return one-half cannot share a nonnegative stable value if the partner renews only after D. Check that the same observed choices can instead come from stable value `2/5` when the first actual cost is `1/4`. Misstated cost is one possible explanation, not a diagnosis of the observations.

## Independent checks

Use a literal direct-utility oracle: enumerate partner decisions, test their own material payoffs against decline, filter the public observation, and compare the actor's two feasible utilities. Do not call production compatibility, policy-generation, renewal solving, normalization, or combination helpers to calculate expected results. Compare membership at every rational boundary and one representative from every open interval induced by all boundaries, with a final tail representative. This check is exhaustive for the declared finite set of linear inequalities when the boundary construction is independently justified.

Check the complete legacy grid, unsupported observations, affordability, exact ties, action-only versus full public observations, interval union/intersection, persistent versus independent nuisance rules, empty sets, and unbounded sets. Record source/configuration hashes and deterministic output. Fail closed on excessive work or invalid exact inputs.

Lean targets are scoped integer-scaled action inequalities, ties, menu restrictions, and the quantifier distinction for a persistent hypothesis. Compilation and axiom audit must actually succeed. A rational/real normalization bridge and interval algorithm correctness are not automatically machine-checked by those declarations.

## Deliverables and acceptance

Publish a mathematical note with proofs and counterexamples, an exact compatibility implementation and deterministic runner, an independently checked benchmark and example tables/figure, scoped compiled formal results, primary-literature comparison, a student explanation, and a detailed parallel continuation prompt. Keep the primary prompt index's current task intact and add a separate parallel-track pointer. Record concrete checks and their limits. An unfavorable finding or a known rather than novel theorem is an acceptable result.

No result is complete merely because files exist. Inspect independent checks and exact-revision GitHub CI before reporting verified publication.

## Amendments

None at initial design recording. Add any substantive post-design change here, explaining its timing and effect on interpretation.

## Post-analysis scope clarification

After the first exact enumeration and during independent review on 6 December 2026, the report and metadata were clarified to restrict continuation enumeration to **deterministic/pure partner policies**, as in the original renewal solver. This clarification was not recorded before the computation. No grid, outcome, or target count was changed. Mixed responses by an indifferent partner are also credible in a larger model and can alter inference from a realized public receipt: with cost one, delivery return 3/4, value 3/4, decline after N, and renewal probability 1/2 after D, the actor strictly delivers with expected margin 1/8 while D/X can occur. The present pure-policy D/X set excludes value 3/4. The note records this counterexample and scopes sharpness accordingly. The generic known-consequence inequality is distinct from identifying expected consequences using one realized receipt.
