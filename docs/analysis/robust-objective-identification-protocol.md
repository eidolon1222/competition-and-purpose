# CP-ID02 analysis protocol: uncertain costs and objective identification

## Timing, baseline, and scope

Written on 6 December 2026 before running the new CP-ID02 grid. This is a computational design record, not an external preregistration. The separate branch is research/robust-objective-identification, based on integrated commit 780ee7043ed4c6d8f866ab46ee9ab07b5a78dc91. This preserves CP-ID01 at 892e917 and the primary costly-verification model at b83447b. The existing CP-ID01 branch remains unchanged. The combined baseline passed 119 Python tests and 80 audited Lean declarations before this extension.

The question is whether return interventions distinguish intrinsic delivery value from an unknown stable cost. The strongest objection is that the analyst may not have independently justified bounds or a measurement of the relevant cost in the fixed utility normalization. This study contains synthetic choices and exact set calculations, not observed motives, estimated probabilities, or competitive survival.

## Maintained model

The known deterministic partner strictly renews after D and strictly declines after N. The actor knows its own constant cost c and stable nonnegative value v. The analyst knows 0<a<=c<=b and observes nonnegative return r and action D/N. A common budget B>=b makes both actions feasible in every candidate world. Material utility has coefficient one; D always means the same output. D has utility r-c+v relative to N=0. Both actions are allowed at a tie, without imposing a fixed actor tie-breaking rule. Analyst uncertainty is not actor uncertainty. Comparing alternative cost explanations does not grant different technologies to competing objective types in one known world.

Retain the joint set J={(v,c):v>=0,a<=c<=b,L<=c-v<=U}, where L is the greatest N return (negative infinity if none) and U the least D return (positive infinity if none). Require L<=U and L<=b for nonemptiness. Derive and independently check projections onto v,c,and theta=c-v, exact sections and executable witnesses. Do not retain a projected interval after the joint set is empty. Infinite endpoints are distinct markers.

## Primary analytical targets

1. For a nonempty joint set, theta is [L,min(U,b)], cost is [max(a,L),b], and value is [max(0,a-U),b-L], with unbounded-end conventions. Exact cost must recover CP-ID01. Repeating constraints leaves the joint set unchanged.
2. The shift(c,v)->(c+h,v+h) preserves every utility comparison at every real return when both worlds remain admissible. Explain finite/infinite/adaptive possible histories without assigning probabilities to unspecified ties.
3. Distinguish complete choice support from one selected action. Over nonnegative returns, all strictly negative thresholds have identical strict-D support. A zero threshold has a tie at return zero; an all-D selected record can still include that boundary.
4. Independent context-specific costs give value bounds[max(0,a-U),b-L] without the L<=U guard. The value projections coincide for order-consistent records; an order reversal can distinguish the models. Preserve this negative finding.
5. For values 0 and p=3/4, a probe guarantees N under the material hypothesis and D under the purpose hypothesis exactly when r>=0 and b-p<r<a. A probe exists exactly when b-a<p. Both strict endpoints matter; r=0 is included only when b<p. If b-a>=p, construct admissible all-return equivalent worlds, establishing failure of any return-only experiment to guarantee separation across the uncertainty set.
6. Unknown cost does not always prevent point identification. With b>a, N at r=b can force c=b,v=0. Establish the exact singleton condition, and retain contradictions such as N above b.

## Declared finite grid

Cost lower bounds a in{1/4,1/2,1}; widths b-a in{0,1/4,3/4,1}; common budget 2. Returns in{0,1/4,1/2,3/4,1,5/4,3/2}. Enumerate every ordered record of length zero, one, or two from the 14(return,action) observations. There are 12*(1+14+196)=2532 cases. Keep repeated observations, order duplicates, genuine ties, and impossible records. These are design cells, not population frequencies. Report the independently computed classification counts; no category count is a target to force.

For the same 12 cost bands, report exact open/closed guaranteed-separation windows for p=3/4 and the supports at all seven configured returns, plus every nonnegative mathematical boundary. Do not approximate the intervention window by the configured return grid. Universal impossibility follows from the algebraic proof, not this finite computation.

## Named controls and measurement comparison

- Main record: [a,b]=[1/4,1], D at 3/10, N at 1/5; theta=[1/5,3/10], value=[0,4/5]. Compare known cost 1, yielding[7/10,4/5].
- Equivalent worlds: (v,c)=(0,1/4) and(3/4,1), common theta 1/4, same feasible budget.
- New return probe 1/4: D leaves value[0,4/5]; N leaves[0,3/4]. Both equivalent worlds survive either action at their tie.
- Independent bounded cost reading m=1, absolute error 1/20: intersect with the prior to obtain[19/20,1]; the original action record then gives value[13/20,4/5]. The measurement is an assumed additional information source with stated precision; no measurement availability, monetary price, optimal purchase decision, or net economic benefit is established.
- Exact theta 1/4 without the cost measurement leaves value[0,3/4]; with measured cost it leaves[7/10,3/4].
- Return-order reversal: D at 1/5, N at 3/10, same[1/4,1] cost range. Shared cost is empty; varying costs give value[1/20,7/10].
- Singleton: [a,b]=[1/4,1], N at 1 forces value 0,cost 1. N above 1 is inconsistent.
- Separation boundary controls: width less than,equal to,and greater than 3/4; zero return with b less than,equal to,and greater than 3/4; all exact ties retained.
- A cost reading inconsistent with the prior returns an explicit empty joint set, not a coerced interval or silently repaired assumption.

Bounded context-specific cost perturbations are deferred. The core model, measurement update, and exact intervention window are this increment's implementation scope.

## Independent verification and formal scope

Use a literal-utility oracle with no production inversion, projection, or interval routines. At a proposed v, enumerate cost boundaries a,b,r_j+v and their open-cell representatives; shared compatibility requires one cost satisfying every observed action, while varying-cost compatibility can use a separate witness per context. Verify value membership at 0 and all nonnegative a-r_j,b-r_j boundaries, every intervening cell, and a tail; require every returned endpoint to be independently justified. All moving cost boundaries are parallel, so there are no omitted mutual crossings.

Check cost projections independently by fixing cost and enumerating value breakpoints 0,c-r_j. Check threshold projections with v=c-theta and cost breakpoints a,b,theta. Include both threshold tails. State why each finite partition covers a continuum for these finite inputs. Test joint membership and returned witness sections as well as projections.

Use exact rational input and a standard-library implementation, validate resource limits before writes, shard tables below 90000bytes, and record source/configuration/artifact hashes. Compare a fresh replay; disclose environment/Git metadata differences. A primary figure must show the joint dependence and the effect of measured costs, with no arbitrary truncation presented as a bound.

Lean targets should strengthen the argument: common-cost inversion, shift invariance, shared versus varying feasibility, strict cutoff implications, and an equivalent-world witness. Use the actual pinned 4.19.0 compiler and axiom audit. Without a justified algebra library, integer-scaled statements remain explicitly distinct from handwritten real-valued results; do not claim a Python refinement.

## Interpretation and release

Compare primary literature on revealed preference, inverse optimization, partial identification, and reward ambiguity. Do not claim elementary projection or invariance results are new. Explain one hand-calculable example, strongest objection, and what the result does and does not establish about the Land-inspired question. Preserve the primary continuation 008 and CP-ID01 files; add a separate CP-ID02 continuation. Publish only the new research branch, with a reviewable PR and exact-revision checks. Record any later substantive changes below with their timing.

## Observation-scope clarification during implementation

Before the first production sweep, the observation schema was explicitly clarified as announced return plus chosen action only. Actual delivery expenditure and realized actor net cash are not observed in CP-ID02. If delivery net cash r-c were also known, c could be recovered directly; the cost-confounding claim does not apply to that richer observation. This makes the original action/return schema explicit and changes no configured grid or analytical target. The independent oracle had begun its separate enumeration by this clarification; no counts were used to select or change the model.
