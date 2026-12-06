# CP-ID01: what can behavior reveal about purpose?

**Parallel research track · 6 December 2026 · model `identification_v1`.**

An observed choice can restrict a precisely defined preference parameter. It generally does not identify a unique motive. The restriction depends on the feasible choices, material consequences, rational-choice assumption, and any restrictions imposed on unobserved partner behavior. Keeping those assumptions explicit is the central result of this increment.

This note develops the inverse of the existing [voluntary renewal model](../voluntary-renewal-model.md). It does not change the primary noisy-reputation and mixed-equilibrium research track. The [analysis protocol](objective-identification-protocol.md) was committed locally before the new analysis was run, starting from revision `0878e1b033857b5954b8f9b79e78c1e3b5ec3d1a`. This is a reproducible computational design record, not an external preregistration. All observations below are constructed examples or enumerated model queries; no human or AI behavior was measured.

## 1. Question and maintained assumptions

**Question:** which nonnegative values of a stable preference for delivery could make an observed action optimal, and which extra observations reduce that set?

There are two actions: deliver a public output, **D**, or refrain, **N**. For a specified credible partner continuation, let the actor's material consequence be \(m(a)\). Define

\[
U_v(a)=m(a)+v\mathbf 1\{a=D\},\qquad v\geq0,
\]

and \(\Delta=m(D)-m(N)\).

The interpretation requires the following assumptions.

1. **Common opportunities.** Actors being compared face the same feasible menu, information, costs, and continuation opportunities. N is feasible. D requires enough cash to pay its cost upfront; a later renewal receipt cannot finance an unavailable action retroactively.
2. **Known consequences conditional on the hypothesis.** The analyst knows costs and material returns, or explicitly retains hypotheses about them. A receipt on the chosen path does not reveal the consequence of an unchosen action. Within each candidate explanation, the continuation describes what the actor anticipates when choosing. Uncertainty across those explanations belongs to the analyst; it is not automatically a probability distribution in the actor's beliefs.
3. **A specified objective family.** Material utility enters with coefficient one, and one delivery contributes \(v\). This fixes a scale. A positive affine transformation of utility does not change choices; a number called \(v\) has meaning only relative to the stipulated material normalization.
4. **Stable meaning and value.** When observations are pooled, D means the same delivered output and \(v\) stays constant in the same units. Changing stakes, quantities, recipients, or beliefs can invalidate that comparison.
5. **Optimal feasible choice.** The observed action is a weak best response. Both actions are allowed at a tie. Errors, bounded rationality, unobserved risk attitudes, and random-choice likelihoods are not added implicitly.
6. **Credible deterministic partner continuation.** This inverse renewal study retains pure policies only: each feasible history has one specified response. The partner maximizes its own material payoff, renewing after positive surplus, declining after negative surplus, and choosing either pure response at zero surplus. Randomized partner policies and inference from their realized receipts are outside this model. Its response is not inferred from the actor's objective label.
7. **Stated persistence restrictions.** If the same institution is assumed across contexts, the same labelled hypothesis must explain them all. The admissible hypothesis family must itself be justified.

These are conditions for the calculation. They are not conclusions established by seeing someone cooperate.

## 2. Exact inversion of a known material comparison

### Proposition 1: the sharp one-observation set

Suppose both actions are feasible. Then

\[
U_v(D)-U_v(N)=\Delta+v.
\]

Consequently the complete compatible sets are

\[
C_D(\Delta)=[\max(0,-\Delta),\infty),
\]

\[
C_N(\Delta)=
\begin{cases}
[0,-\Delta],&\Delta\leq0,\\
\varnothing,&\Delta>0.
\end{cases}
\]

**Proof.** With only two feasible actions, D is weakly optimal exactly when its utility is at least N's, giving \(v\geq-\Delta\). N is weakly optimal exactly when \(v\leq-\Delta\). Intersect each inequality with the maintained domain \(v\geq0\). These conditions are sufficient as well as necessary because there is no third action to check. Equality makes both actions optimal. An observed action alone does not establish a strict preference. □

If only N is feasible, the compatible set for observing N is the entire nonnegative half-line. Observing D is incompatible with that feasible menu. The result is a feasibility contradiction, not evidence that the observer has found an unusually large preference.

The sets are **sharp within the maintained model**: every retained value has an explicit feasible, optimal explanation, and every excluded value fails one of those conditions. This is not a statistical confidence interval or a posterior probability distribution.

### Proposition 2: several known contexts

For contexts \(j=1,\ldots,J\) sharing the same \(v\), the compatible set is

\[
C=\bigcap_{j=1}^{J}C_{a_j}(\Delta_j).
\]

**Proof.** A stable value explains the complete record exactly when it explains every component observation. This is the defining membership condition for intersection. Feasibility contradictions contribute the empty set; forced N observations contribute the entire domain. □

For feasible known comparisons the intersection is an interval, possibly empty, a singleton, or unbounded. If D observations impose lower bounds \(L_j\) and N observations impose upper bounds \(H_j\), the endpoints are the greatest lower bound and least upper bound, with zero included as the domain's lower bound. No N observations means no finite upper bound. An empty record leaves all \(v\geq0\) possible.

Adding a valid observation cannot enlarge the set. Repeating an identical constraint leaves it unchanged. An empty intersection says that the complete maintained assumptions and the record cannot all hold together; it does not identify which assumption failed.

## 3. Unknown counterfactual responses: retain every explanation

In the existing renewal model, write a partner policy as \(q=(q_N,q_D)\), where each component is renew R or decline X at a feasible history. For delivery cost \(c\) and action-specific actor returns \(r_N,r_D\),

\[
m_q(N)=r_N\mathbf1\{q_N=R\},\qquad
m_q(D)=r_D\mathbf1\{q_D=R\}-c.
\]

The partner's surplus at a history determines which responses are credible. Let \(Q(o)\) be every credible deterministic policy matching public observation \(o=(a,\text{response})\). The inverse set is

\[
C(o)=\bigcup_{q\in Q(o)}C_a(\Delta_q).
\]

**Proof of sharpness.** If \(v\) is in this union, some credible matching policy makes the observed actor action optimal; that policy is a witness. Conversely, any explanation allowed by this model supplies such a policy and places \(v\) in its compatible set. □

The union is existential: at least one credible explanation must remain. It does not say that the action would be optimal under every partner policy. Asking for that stronger robustness property would require a different calculation.

**Off-path example.** Let budget and cost be one, both actor returns be \(3/4\), and partner surpluses after N and D be zero and one. Observe D followed by R. The partner strictly renews after D, but either response after N is credible and unobserved.

| Complete partner policy | Material difference | Compatible values after observing D,R |
| --- | --- | --- |
| Decline after N, renew after D | \(-1/4\) | \([1/4,\infty)\) |
| Renew after both actions | \(-1\) | \([1,\infty)\) |
| Off-path response unknown | Either of the above | \([1/4,\infty)\) |

Conditioning on renewal after N produces the stronger lower bound one. The observed D,R record does not justify that conditioning.

When only the actor's action is observed, take the union over compatible on-path responses too. A more detailed record can reduce the compatible set; coarsening the record cannot reduce it. At a fixed known schedule, an action and response determine the actor and partner cash increments, so this signature loses no cash information relative to that schedule's public receipt. Uncertain schedules would require a larger observation model.

## 4. A persistent institution changes the order of quantifiers

Let \(C_{j,h}\) be the values compatible with context \(j\) under institutional hypothesis \(h\). Two distinct questions are:

\[
C_{\mathrm{changing}}=\bigcap_j\bigcup_h C_{j,h},
\qquad
C_{\mathrm{persistent}}=\bigcup_h\bigcap_j C_{j,h}.
\]

The first asks whether **each context has some explanation**, potentially a different one. The second asks whether **one common explanation works in every context**. Thus

\[
C_{\mathrm{persistent}}\subseteq C_{\mathrm{changing}}.
\]

**Proof.** A single hypothesis that works everywhere supplies a valid hypothesis for each separate context. The reverse implication need not hold because the hypotheses chosen separately can disagree. □

Persistent hypotheses need not specify an identical raw response after every history in every game. Here they specify a common rule for breaking partner indifference; strictly better responses always override that convention.

### A disconnected compatible set

Restrict the unknown convention to these two type-blind rules:

- **A:** decline after an indifferent N; renew after an indifferent D.
- **B:** renew after an indifferent N; decline after an indifferent D.

Both rules are credible in both of the following contexts. All costs and budgets are one.

| Context and observation | Actor returns \((r_N,r_D)\) | Partner surpluses \((s_N,s_D)\) | Under A | Under B |
| --- | --- | --- | --- | --- |
| 1: observe D,R | \((3/4,3/4)\) | \((0,1)\) | \(v\geq1/4\) | \(v\geq1\) |
| 2: observe N,R | \((1/4,3/4)\) | \((1,0)\) | \(v\leq1/2\) | \(v\leq5/4\) |

A common A explains \([1/4,1/2]\). A common B explains \([1,5/4]\). Therefore

\[
C_{\mathrm{persistent}}=[1/4,1/2]\cup[1,5/4].
\]

Allowing A in the first context and B in the second fills the gap:

\[
C_{\mathrm{changing}}=[1/4,5/4].
\]

At \(v=3/4\), context 1 can be explained by A and context 2 by B, but neither common A nor common B explains both. Replacing the disconnected union by its smallest enclosing interval would falsely admit this value under the restricted persistent-institution model.

**Required sensitivity check.** The gap depends on restricting the admissible institutions to A and B. If all four fixed tie conventions are allowed, the convention that declines after either indifferent action explains \([1/4,5/4]\) by itself. The convention that renews after either indifferent action contributes an empty intersection here. The union over all four is the filled interval. **Persistence alone does not imply disconnectedness or stronger identification.**

### A jointly impossible explanation that passes separate checks

Keep context 1. In context 2 set cost \(3/4\), returns \((0,3/4)\), surpluses \((1,0)\), and observe N,R. A requires \(v\leq0\); B requires \(v\leq3/4\). Common A contradicts the first context's \(v\geq1/4\), and common B contradicts \(v\geq1\). The persistent A-or-B set is empty. Allowing different A/B rules in each context produces \([1/4,3/4]\). Again this contradiction is conditional on the restricted A/B hypothesis family. Permitting all four fixed tie conventions restores \([1/4,3/4]\), as the independent tests verify.

## 5. Incentive controls you can calculate by hand

Let delivery cost one, let the partner strictly renew after D and strictly decline after N, and let renewal provide actor return \(r\). Assume upfront affordability. Then

\[
U_v(D)-U_v(N)=r-1+v.
\]

Compare the stipulated material type \(v=0\) with the stipulated purpose type \(v=3/4\).

| Renewal return | Material type, \(v=0\) | Purpose type, \(v=3/4\) | What the comparison shows |
| --- | --- | --- | --- |
| \(0\leq r<1/4\) | Strictly N | Strictly N | A purpose may exist without being expressed here. |
| \(r=1/4\) | Strictly N | N or D, tied | D distinguishes these two types; N does not. |
| \(1/4<r<1\) | Strictly N | Strictly D | The two stipulated types have disjoint action support. |
| \(r=1\) | N or D, tied | Strictly D | N distinguishes these two types; D does not. |
| \(r>1\) | Strictly D | Strictly D | Delivery need not require intrinsic value. |

If the budget is below one, both types must refrain regardless of these comparisons because D is unavailable. Their objective remains a separate variable from their ability to pay.

### A designed sequence narrows a continuum

Start with any unknown \(v\geq0\), not just the two illustrative types. Keep cost one and credible renewal only after D.

| Step | Incentive and synthetic observation | New constraint | Compatible values after the record |
| --- | --- | --- | --- |
| 0 | No observations | \(v\geq0\) | \([0,\infty)\) |
| 1 | Return \(3/10\); observe D | \(v\geq7/10\) | \([7/10,\infty)\) |
| 2 | Return \(1/5\); observe N | \(v\leq4/5\) | \([7/10,4/5]\) |

For step 1, delivery loses 0.70 materially, so a weakly optimal delivery requires a value of at least 0.70. For step 2, delivery loses 0.80, so weakly optimal restraint requires a value of at most 0.80. Value \(3/4\) fits both: its utility differences are \(1/20\) and \(-1/20\). The interval contains many other values as well, including both boundary values because ties are retained.

At return \(3/2\), observing D supplies no restriction beyond nonnegativity: even \(v=0\) strictly prefers D. Repeating that identical observation any finite number of times leaves \([0,\infty)\). This is a deterministic support statement. Frequency evidence in a specified stochastic-choice model would be a different study.

### An empty set can result from a wrong cost

Under the assumption that cost is one in both contexts, observing D at return zero requires \(v\geq1\), while observing N at return \(1/2\) requires \(v\leq1/2\). The intersection is empty.

Now suppose only the first actual cost is \(1/4\). The first constraint becomes \(v\geq1/4\); the second stays \(v\leq1/2\). The stable value \(v=2/5\) strictly chooses D in the first context and N in the second. Its utility differences are \(3/20\) and \(-1/10\). No changing goal is needed to generate that record. This counterexample identifies a possible misspecification, not the actual cause of an unexplained real-world record.

### Why deterministic continuation is a substantive restriction

Suppose cost is one, both actor returns are \(3/4\), and the partner is indifferent after either action. The pure-policy inverse set for observing D followed by X is \([1,\infty)\): under a fixed pure policy, delivery receives no renewal and costs one.

A randomized policy changes that interpretation. Let the partner always decline after N and renew with probability one-half after D. Both responses are best responses for that indifferent partner. A risk-neutral actor with \(v=3/4\) then has expected delivery advantage \((1/2)(3/4)-1+3/4=1/8\), so it strictly delivers; X is subsequently realized with probability one-half. That record is possible even though \(3/4\) is excluded by the pure-policy inverse set.

This counterexample does not change the stated pure-policy result. It shows why its sharpness cannot be extended to arbitrary credible mixed continuations. The basic action inequalities remain valid for known expected material consequences under an appropriate expected-utility model, but a realized receipt does not identify those expectations. Extending the observation model would require explicit randomization, information, and support or likelihood assumptions. This limitation was made explicit during post-analysis review; see the protocol amendment.

## 6. Four overclaims and their counterexamples

| Overclaim | Counterexample | What remains conditional |
| --- | --- | --- |
| Every cooperating actor values cooperation for its own sake. | At \(r=3/2\), the material type strictly delivers. | Known costs, returns, credible continuation, and this utility family. |
| Overlap in support makes every observation ambiguous. | At \(r=1/4\), both types can refrain, but only the purpose type can deliver. | Distinguishes the stipulated pair, not every possible objective. |
| Failure to deliver demonstrates lack of purpose. | A purpose type refrains at \(r=0\), and any type must refrain when D is unaffordable. | An observed absence can reflect a tradeoff or a menu constraint. |
| An empty compatibility set proves changed goals. | The wrong-cost example has stable \(v=2/5\). | At least one maintained assumption fails; the action record alone does not locate it. |

For clarity, let \(S_v\) be the set of possible public observations for a fixed schedule and value. **One shared observation** means some \(o\in S_0\cap S_{3/4}\). **Identical support** means \(S_0=S_{3/4}\). **Overlapping but nonidentical support** allows both shared observations and distinguishing observations. **Disjoint support** means every supported observation distinguishes this stipulated pair under that known schedule. None of these set relations assigns probabilities to outcomes or measures population survival.

## 7. Exact implementation and independent evidence

The implementation is in [identification.py](../../competition_purpose/identification.py); the standalone command is:

```bash
python -m competition_purpose.identification_runner --config configs/objective_identification.json --output results/identification
python -m unittest discover -s tests -v
python formal/verify.py
```

![Compatible preference values under the stated pure-policy assumptions](../../examples/identification/compatible-values.svg)

The [configuration](../../configs/objective_identification.json) records the benchmark grid, designed interventions, and named institutional hypotheses. The [example directory](../../examples/identification/) contains the generated tables, figure, demonstrations, and source/configuration hashes. The [verification record](../validation.md) records actual commands and totals. No change to the primary CLI is required.

### Exact set representation

Finite interval endpoints are rational numbers and are closed; infinity is a distinct unbounded marker. The empty set is distinct from an interval with equal endpoints. Sorting and merging combine overlapping or touching intervals while preserving genuine gaps. Those endpoints describe sets of real-valued preferences; the analysis does not sample a numerical grid of values and call that identification.

Each policy witness records its credible continuation, material difference, compatible value set, and observed receipt. Impossible observations remain visible, distinguished as infeasible actions, incredible partner responses, or absence of a compatible nonnegative value. Named shared hypotheses are combined before projection onto \(v\).

### Independent verification

The independent oracle in [tests/identification_oracle.py](../../tests/identification_oracle.py) imports no production model. It explicitly enumerates feasible actor actions and partner responses, compares each partner action's own payoff against its alternative, and compares literal actor utilities. Its expected answers do not call the production renewal solver, policy generator, inverse inequalities, interval operations, or context-combination functions.

For each finite inverse query, the oracle independently collects every linear utility-comparison breakpoint, checks each boundary, one representative of every intervening open cell, and a point in the unbounded tail. The tests also require every production interval endpoint to belong to that independently derived breakpoint set, so a spurious new boundary cannot escape between probes. Feasibility and partner credibility do not depend on \(v\), and each remaining comparison has the form \(\alpha+v\geq0\) or \(\alpha+v\leq0\). Its truth cannot change within a cell without another zero. This argument uses the stipulated pure-policy family; it does not establish completeness over mixed policies. This argument explains why those finite checks cover the entire half-line for this model; arbitrary spot checking would not.

The independent check reproduces the original affordable benchmark:

| Relation between the two stipulated public supports | Affordable paired schedules |
| --- | ---: |
| Equal | 159 |
| Material support is a proper subset of purpose support | 38 |
| Purpose support is a proper subset of material support | 14 |
| Partial overlap, neither contains the other | 4 |
| Disjoint | 10 |
| **Total** | **225** |

The middle three categories total **56 overlapping but nonidentical pairs**. Another **225** paired schedules make delivery unaffordable and have equal support. Across the **900 typed games**, the oracle finds **1,456 policy/action witnesses** and **1,288 distinct typed public outcomes**. Witnesses and outcomes are different counting units.

The new tests also cover **2,700 inverse queries**: four complete action/response signatures and two action-only signatures for each of the 450 primitive schedules. The runner's four-signature benchmark contains **1,800 complete-observation queries**; these include impossible observations and are not 1,800 observed data points. The additional action-only test queries check the effect of coarsening information. Together these require 12,420 boundary/cell/tail membership checks, plus individual policy-witness checks.

The original renewal source, runner, configuration, and tests are byte-identical between reference `e22655342f675c7f8b494a979b69ecf5e3bceb43` and this study's starting revision. Thus these are checks of that benchmark, not counts fitted to a changed grid. Invalid exact inputs and declared workload limits are checked separately; artifacts retain source/configuration provenance.

### What Lean checks

[Identification.lean](../../formal/CompetitionPurpose/Identification.lean) adds nine declarations to the existing formal package. They establish inverse-choice, strict/tie, feasibility, and intersection results over integer-scaled utilities, plus the quantified persistence implication and an explicit restricted A/B witness. The two-context witness has scaled compatible integer ranges \([1,2]\cup[4,5]\), with the middle value 3 excluded under persistence and admitted when hypotheses can differ.

The handwritten ordered-arithmetic arguments in this note apply over real \(v\); the Python representation computes rational endpoints for those intervals. **The bridge from the integer formalization to arbitrary real or rational values has not itself been formalized.** Neither the Python solver nor its interval-library correctness is refined into Lean. The generic set-membership quantifier statement is separate from those arithmetic domain limits.

The actual compiler and axiom audit, rather than file presence or theorem names, determine machine-check status. See the [formal scope and recorded evidence](../../formal/README.md).

## 8. Comparison with primary literature

This is a focused synthesis, exact implementation, and scoped formalization. No priority claim is made for elementary inequalities, inverse optimization, set intersection, or the order of quantifiers. The selected references do not constitute an exhaustive novelty search.

| Primary work consulted | Relevant established idea | Relation to this increment |
| --- | --- | --- |
| [Varian (1982), *The Nonparametric Approach to Demand Analysis*](https://cpb-us-e1.wpmucdn.com/sites.psu.edu/dist/c/13885/files/2014/07/Varian1982_Nonparametric-Approach-to-Demand-Analysis.pdf) | Tests consistency of demand observations with utility maximization and recovers preference restrictions. | Our model is a much smaller parametric two-action inverse-choice problem, not an extension of Afriat-style nonparametric demand analysis. |
| [Ng and Russell (2000), *Algorithms for Inverse Reinforcement Learning*](https://ai.stanford.edu/~ang/papers/icml00-irl.pdf), with [author-hosted abstract](https://wordpress.andrewng.org/index.php/publication/algorithms-for-inverse-reinforcement-learning/) | Characterizes rewards compatible with an optimal policy and confronts nonuniqueness. | We retain all compatible values instead of selecting a preferred reward, and study a single terminal binary choice rather than a general MDP. |
| [Kim, Garg, Shiragur, and Ermon (2021), *Reward Identification in Inverse Reinforcement Learning*](https://proceedings.mlr.press/v139/kim21c.html) | Gives identification conditions for specified deterministic MDP models with a maximum-entropy objective. | Their results depend on that observation and optimization model. They do not automatically identify our delivery preference or validate an inference about real motives. |
| [Skalse et al. (2023), *Invariance in Policy Optimisation and Partial Identifiability in Reward Learning*](https://proceedings.mlr.press/v202/skalse23a.html) | Characterizes reward ambiguity for several data sources and its implications for downstream tasks. | This closely matches our caution that behavior can leave objectives underdetermined. Our added value is a transparent worked application with affordability, credible off-path responses, and persistent nuisance hypotheses. |

The bibliographic records, versions consulted, and access date are in [objective-identification.bib](../../bibliography/objective-identification.bib). We checked the substantive comparisons against the linked primary papers or their author/publisher abstracts. We do not claim to have reproduced their theorems.

## 9. Connection to the Land-inspired research question

The [research protocol](../research-protocol.md) asks whether competitive pressure necessarily makes other purposes behaviorally irrelevant. This increment isolates a missing inference: convergence of observed behavior does not uniquely determine the objective generating it.

Moving from matching actions to a claim that alternative goals have been eliminated would require additional arguments about:

- which counterfactual incentive contexts matter and whether they are accessible;
- whether objectives remain different when tested in those contexts;
- how actions translate into resources, survival, entry, and reproduction;
- whether purpose has a persistent competitive cost after institutions and rivals adapt;
- whether observed convergence reflects selection among types, changes within agents, common constraints, or incentives that make different types act alike.

Our model contains no population dynamic, mutation, competitive entry, long-run replacement, or goal-modification process. It therefore supplies neither a survival theorem for purpose nor a refutation of a claim about unrestricted competition. It establishes a conditional limit on one route from visible behavior to a conclusion about goals.

## 10. Strongest objection and next research step

**Strongest objection:** the analyst may not know the counterfactual material consequences well enough to interpret the compatible interval as information about purpose. A precise interval can be manufactured by fixing unknown costs, feasible menus, or institutional responses too aggressively. The all-four-conventions sensitivity check and wrong-cost counterexample show that this concern changes actual results.

The most useful next task is to admit bounded uncertainty about a cost that is shared across contexts, retain the joint set of cost and preference, and ask which interventions distinguish them. Varying a renewal payment may reveal only a net threshold, leaving cost and intrinsic value confounded. An independent cost measurement may be more informative than another choice observation.

That task is specified in the separate [parallel continuation prompt](../../prompts/parallel-objective-identification-next.md). It leaves the primary research track's current continuation prompt intact.
