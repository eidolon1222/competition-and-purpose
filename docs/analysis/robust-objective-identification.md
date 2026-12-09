# CP-ID02: separating a purpose from an unknown cost

**Parallel research track · 6 December 2026 · model `robust_identification_v1`.**

Choices in this model depend on a net threshold, $c-v$: delivery cost minus delivery value. Return interventions can restrict that difference while leaving the two components ambiguous. The ambiguity is conditional, however. Sufficiently narrow cost bounds allow an incentive to distinguish the two stipulated types; an observation at an extreme boundary can even identify zero value exactly.

This increment extends [CP-ID01](objective-identification.md) by treating the actor's stable cost as unknown to the analyst. It retains a joint set of cost and preference explanations before projecting onto either parameter. The [protocol and timing clarification](robust-objective-identification-protocol.md) were recorded before interpreting the new results. The separate branch also preserves the primary [costly-verification study](../updates/008-costly-verification.md); it does not replace that track's next question.

## 1. What is observed, known, and assumed

There are two actions, delivery D and restraint N. A known deterministic partner strictly renews after D and strictly declines after N. The announced renewal return $r_j\ge0$ is observed or chosen by the analyst. Delivery costs $c$, which is known to the actor but lies in an independently justified interval $[a,b]$ for the analyst, with $0<a\le b$. The same $c$ and the same nonnegative delivery value $v$ apply to every observation being combined.

The common upfront budget satisfies $B\ge b$. Thus both actions are feasible in every candidate world. A later receipt never finances an unavailable action. Fixing affordability throughout this increment isolates uncertainty about preferences and costs; it does not erase the feasibility distinction established in CP-ID01.

After cancelling the common initial wealth, utilities are

$$
U(D;r,c,v)=r-c+v,\qquad U(N;r,c,v)=0.
$$

Material utility has coefficient one, and D denotes the same output each time. This is a fixed utility normalization and a stipulated objective family. Unmodeled effort, risk, learning, social meaning, or other consequences could invalidate the interpretation of $v$ as an intrinsic delivery value.

**The dataset contains the announced return and chosen action only.** Neither actual delivery expenditure nor realized actor net cash is observed. If a delivery's net material payoff $m(D)=r-c$ were measured, its cost could be recovered as $r-m(D)$; the present confounding argument would not apply to that richer observation. In CP-ID01 the schedule was known, so an action/response signature determined cash. That information equivalence does not carry over to an unknown cost.

The actor is assumed to choose a weak best response. Both actions are allowed at equality. A stable preference does not impose a stable deterministic rule for choosing between tied actions. This model therefore permits D and N to be observed at the same return in different contexts when both are optimal. Imposing a fixed actor tie-breaking rule would change that observation model. The partner's stipulated deterministic continuation does not supply such an actor rule.

There is no action noise, probability distribution over costs, empirical dataset, or population-selection process. Candidate cost explanations describe the analyst's uncertainty about which world generated a record; they do not assign different technologies to competing objective types within one known world.

## 2. Exact joint compatibility

Define the net threshold

$$
\theta=c-v.
$$

D is weakly optimal exactly when $\theta\le r$, and N exactly when $r\le\theta$. For a finite record, define

$$
L=\max\{r_j:A_j=N\},\qquad U=\min\{r_j:A_j=D\},
$$

with $L=-\infty$ when there is no N observation, and $U=+\infty$ when there is no D observation. These are unbounded markers, not numerical parameter values.

### Proposition 1: the sharp joint set

The complete set of explanations is

$$
J=\{(v,c):v\ge0,\ a\le c\le b,\ L\le c-v\le U\}.
$$

**Proof.** Each N observation supplies a lower bound on $c-v$, and each D observation an upper bound. Satisfying their greatest lower bound and least upper bound is equivalent to satisfying them all. The remaining inequalities are the maintained cost and value domain. Each retained point supplies literal utilities making every observed action optimal, so the conditions are sufficient as well as necessary. □

The joint set is nonempty exactly when

$$
\boxed{L\le U\quad\text{and}\quad L\le b.}
$$

Necessity follows because a single threshold cannot exceed its own upper bound, and $c-v\le c\le b$. For sufficiency, choose a finite threshold between $L$ and $\min(U,b)$, then choose $c=\max(a,\theta)$ and $v=c-\theta$. The empty-record case can use $c=b,v=0$.

An empty set rejects the conjunction of assumptions and observations. It does not diagnose changed preferences, changing costs, deception, or irrationality.

### Proposition 2: sharp projections and retained dependence

When $J$ is nonempty, its projections are

$$
\boxed{\Theta=[L,\min(U,b)]},\qquad
\boxed{C=[\max(a,L),b]},\qquad
\boxed{V=[\max(0,a-U),b-L]}.
$$

If $J$ is empty, every projection is empty. This guard matters: the displayed formula for $V$ alone can be nonempty even when $L>U$.

**Proof for the value projection.** At a proposed $v\ge0$, admissible costs must lie in

$$
C(v)=[a,b]\cap[v+L,v+U]
=[\max(a,v+L),\min(b,v+U)].
$$

Under $L\le U$, this intersection is nonempty exactly when $v\ge a-U$ and $v\le b-L$. A constructive witness is the lower endpoint $c=\max(a,v+L)$, with the absent lower bound omitted. This proves sharpness rather than only necessary bounds. For the threshold projection, choose $c=\max(a,\theta)$; for the cost projection choose $\theta=\min(c,U)$ and $v=c-\theta$, omitting an absent upper bound. □

At a fixed admissible cost, the value section is

$$
V(c)=[\max(0,c-U),c-L]
$$

when the endpoints are ordered. These sections retain the dependence lost by reporting only marginal intervals. A value from $V$ and a cost from $C$ need not be jointly compatible when chosen independently.

With known cost $a=b=k$, these expressions reduce to CP-ID01's intersection of $v\ge k-r$ for D and $v\le k-r$ for N. This is an exact limiting case, not an approximation.

## 3. Empty records, repetition, unboundedness, and a point-identification exception

| Record or assumption | Implication |
| --- | --- |
| No observations | $V=[0,\infty)$, $C=[a,b]$, $\Theta=(-\infty,b]$ |
| Only D observations | A lower bound on value; no finite upper bound |
| At least one N observation in a compatible record | A finite upper bound $v\le b-L$ |
| Repeat a constraint | The joint set is unchanged |
| N at a return greater than some observed D return | Shared-cost inconsistency, because $L>U$ |
| D and N both observed at return $t$ | The threshold equals $t$, subject to all remaining constraints |
| N observed above $b$ | Inconsistent with every allowed cost and nonnegative value |
| N observed at $b$ | Forces $c=b$ and $v=0$ |

The last row defeats the overclaim that uncertain costs always prevent point identification. N at $b$ requires $b\le c-v$, while the model gives $c-v\le c\le b$. All inequalities are equalities, hence $c=b,v=0$.

More precisely, if $b>a$, a nonempty value projection is a singleton **only** when $L=b$ and $U\ge b$. To see why, equate its endpoints. If the upper endpoint is positive, either the lower endpoint is zero, contradicting equality, or equality would require $L-U=b-a>0$, contradicting $L\le U$. The singleton therefore has upper endpoint zero, giving $L=b$. The restriction $v\ge0$ is substantive in this argument; allowing negative values changes it.

Nor does uncertain cost make positive value impossible to infer. Observing D at $r<a$ requires

$$
v\ge a-r>0.
$$

The justified lower cost bound does the work. Whether a real analyst possesses that bound remains a separate question.

## 4. A symmetry that no return-only experiment can break

### Proposition 3: translation invariance

For any shift $h$ such that both parameter pairs remain admissible,

$$
(c,v)\mapsto(c+h,v+h)
$$

preserves every action comparison:

$$
r-(c+h)+(v+h)=r-c+v\qquad\text{for every real }r.
$$

The exact admissible shift range is

$$
h\in[\max(a-c,-v),b-c].
$$

Thus two admissible worlds with the same $\theta$ have identical best-response correspondences at every return. This is an algebraic all-return result, not a conclusion drawn from a finite return grid.

If $b>a$, every admissible world except $(v,c)=(0,b)$ has a distinct admissible translated explanation. At $c<b$, a small positive shift is possible. At $c=b,v>0$, a small negative shift is possible. The exceptional corner matches the singleton result above.

**Adaptive experiments do not defeat this particular equivalence.** A procedure choosing its next return from the previous action history sees the same possible histories in the two worlds. At each shared history it chooses the same next query, and the same action support remains available. This argument extends to any finite sequence and to possible infinite histories. With unspecified tie selection, it is a statement about possible histories, not their probabilities. A common specified tie-selection law would be needed for a distributional claim.

The conclusion is restricted to this intervention family and observation model. Measuring expenditure, changing affordability, or introducing an intervention with a separately justified effect on one parameter can supply information absent here.

### Complete support is not the same as a selected response

Over all real returns, two finite thresholds have identical complete best-response correspondences if and only if their thresholds agree. A return between unequal thresholds distinguishes their supports.

The implementation's allowed returns are nonnegative. On that restricted domain, **all strictly negative thresholds have identical strict-D support**. They cannot be numerically separated by such probes. Threshold zero differs because N is also optimal at $r=0$.

Knowing one selected action at every return is weaker than knowing the entire support. Observing D at every nonnegative return is consistent with $\theta\le0$, including an actor who selects D at the zero-threshold tie. Complete strict-D support everywhere implies $\theta<0$. Finite noisy observations are weaker again; none of these exact sets is a confidence interval or posterior distribution.

## 5. Fixed versus context-specific costs: when does persistence matter?

If a separate $c_j\in[a,b]$ is permitted in each context, D can be explained when $v\ge a-r_j$, and N when $v\le b-r_j$. Consequently

$$
V_{\mathrm{varying}}=[\max(0,a-U),b-L]
$$

when its endpoints are ordered, and is empty otherwise. It lacks the shared-threshold requirement $L\le U$.

### Proposition 4: a conditional equality of projections

Whenever the record is return-order-consistent, $L\le U$, the shared-cost and context-specific-cost models have **identical value projections**, including cases where both are empty. They can still have different joint explanations.

They differ precisely when $L>U$ and the varying-cost interval remains nonempty. For such a reversal, compatibility under varying costs requires

$$
L\le b,\qquad 0<L-U\le b-a.
$$

**Proof.** Compare the exact formulas and their feasibility conditions. In a reversal, $U<L\le b$. If $U\ge a$, the cost-width bound follows from $L\le b$; if $U<a$, the endpoint inequality $a-U\le b-L$ is exactly $L-U\le b-a$. □

**Counterexample.** Let $[a,b]=[1/4,1]$. Observe D at $1/5$ and N at $3/10$. No single threshold can be at most $1/5$ and at least $3/10$, so the shared-cost set is empty. Varying costs give

$$
V_{\mathrm{varying}}=[1/20,7/10].
$$

Value $2/5$ explains the actions strictly using cost $1/4$ in the first context and cost one in the second. This illustrates a conditional explanation, not evidence that an actual cost changed.

The equality for consistent records is a special property of this scalar additive model and a common cost interval. The study reports it instead of manufacturing an apparent benefit from a persistence assumption.

## 6. Exactly when can one incentive distinguish the two types?

Let the two stipulated hypotheses be $v=0$ and $v=p>0$, with $p=3/4$ in the declared experiments. Each hypothesis leaves the analyst uncertain about cost in the same interval.

To guarantee N under the material hypothesis for every cost requires

$$
r<a.
$$

To guarantee D under the purpose hypothesis for every cost requires

$$
r>b-p.
$$

Therefore the exact return window is

$$
\boxed{r\in(b-p,a)\cap[0,\infty)}.
$$

Since $a>0$, such a return exists exactly when

$$
\boxed{b-a<p.}
$$

**Sufficiency over real or rational returns.** If the lower cutoff is negative, return zero works. Otherwise any return strictly between the two cutoffs works; rational inputs permit a rational midpoint. **Necessity** follows by combining the strict inequalities. This density argument is not an existence proof over integer returns: $(0,1)$ has no integer member.

Both cutoff endpoints are excluded. At $r=b-p$, the purpose hypothesis can tie at $c=b$, leaving N shared. At $r=a$, the material hypothesis can tie at $c=a$, leaving D shared. A diagnostic possible outcome is weaker than guaranteed separation.

| Cost band | Exact guaranteed-separation returns for $p=3/4$ | Interpretation |
| --- | --- | --- |
| $[1/4,1/2]$ | $[0,1/4)$ | Zero is included because the purpose type strictly delivers even at the highest cost. |
| $[1/2,3/4]$ | $(0,1/2)$ | Zero is excluded because the purpose type can tie there. |
| $[1,5/4]$ | $(1/2,1)$ | Both strictly positive endpoints are excluded. |
| $[1/4,1]$ | Empty | Width equals the value difference; a tie defeats the guarantee. |
| $[1/4,5/4]$ | Empty | Cost uncertainty is wider than the value difference. |

### A stronger impossibility at and above the boundary

If $b-a\ge p$, choose any $\theta\in[a,b-p]$. The admissible worlds

$$
(v,c)=(0,\theta),\qquad(v,c)=(p,\theta+p)
$$

have the same threshold. Thus **no return-only action experiment, even adaptive or infinite, guarantees distinguishing these two hypotheses across all admissible worlds**. This follows from the invariant pair, not from failure to find a good return in the configured grid.

The uncertainty sets can still contain worlds distinguishable by some observations. Failure of a uniform guarantee is not a claim that every possible record remains ambiguous.

## 7. Worked comparison: another reward versus an independent cost reading

Start with $[a,b]=[1/4,1]$, observe D at $3/10$, and N at $1/5$. The joint constraints are

$$
1/5\le c-v\le3/10,\qquad1/4\le c\le1,\qquad v\ge0.
$$

They imply

$$
\Theta=[1/5,3/10],\qquad V=[0,4/5].
$$

Known cost one would instead give CP-ID01's $[7/10,4/5]$. The difference comes entirely from justified information about cost.

Two explanations survive the uncertain-cost record:

- Material explanation: $(v,c)=(0,1/4)$.
- Purpose explanation: $(v,c)=(3/4,1)$.

Both have threshold $1/4$. Their delivery advantages at the two observed returns are $1/20$ and $-1/20$. They remain equivalent at every return.

An extra probe at return $1/4$ makes both worlds indifferent. If D is observed, value remains in $[0,4/5]$; if N is observed, it narrows to $[0,3/4]$. Both particular worlds survive either action.

Now suppose an independent cost reading is $m=1$ with a declared absolute error bound $\varepsilon=1/20$. This additional information restricts cost to

$$
[a,b]\cap[m-\varepsilon,m+\varepsilon]=[19/20,1].
$$

Updating the joint set before projection gives

$$
\boxed{V_{\mathrm{measured}}=[13/20,4/5]}.
$$

For the lower endpoint, compute $19/20-3/10=13/20$. For the upper endpoint, compute $1-1/5=4/5$. This reading excludes the material explanation and retains value $3/4$.

The measurement does not predetermine a favorable conclusion. As a handwritten contrasting calculation, a reading $m=1/4$ with the same error bound would give cost $[1/4,3/10]$ and value $[0,1/10]$, retaining the material explanation and excluding $3/4$.

Even exact threshold knowledge $\theta=1/4$ without a cost reading leaves value in $[0,3/4]$. With the declared high-cost reading it leaves $[7/10,3/4]$.

![Joint cost-value explanations and the additional restriction from measured cost](../../examples/robust-identification/joint-cost-value.svg)

**What the comparison does not price.** Measurement availability, calibration, monetary expense, and the value of making a correct classification are not modeled. Therefore this is an information comparison conditional on a supplied reading and error bound, not an optimal-purchase or welfare result. An inconsistent reading makes the joint set empty; it is not silently discarded or repaired.

The serialized measured examples also include a context-specific-cost comparison. That field assumes the measurement-narrowed interval bounds the cost in **every** context. A reading of only one context would not justify transferring its bound to other contexts when costs are allowed to vary. The measured-cost conclusion above uses the declared stable-cost model.

## 8. Exact finite evidence and reproducibility

The protocol declares 12 cost bands from

$$
a\in\{1/4,1/2,1\},\qquad b-a\in\{0,1/4,3/4,1\},
$$

and a common budget of two. Returns are $0,1/4,1/2,3/4,1,5/4,3/2$. Every ordered record of length zero, one, or two is enumerated over the 14 return/action observations. Hence there are

$$
12(1+14+14^2)=2532
$$

design cells, including duplicates, ties, and contradictions. They are not empirical frequencies or probability weights.

The independent literal-utility reconstruction gives:

| Classification | Cells |
| --- | ---: |
| Shared-cost set nonempty | 1,660 |
| Shared-cost set empty | 872 |
| Varying-cost value set nonempty | 1,852 |
| Varying-cost value set empty | 680 |
| Shared and varying value projections equal | 2,340 |
| Projections differ, with only varying costs compatible | 192 |
| Nonempty shared value set unbounded | 684 |
| Nonempty shared value set bounded | 976 |
| Shared value projection a singleton | 174 |
| Shared cost projection a singleton | 443 |
| Shared threshold projection a singleton | 262 |

Singleton value sets are included among bounded sets; the rows are not all mutually exclusive. In the 12 bands, six permit a guaranteed separating return for $p=3/4$ and six do not. The return window is computed continuously, not restricted to the configured probe grid.

### Independent verification, not a preference grid

The independent [oracle](../../tests/robust_identification_oracle.py) imports no production inversion, projection, or interval routines. At a proposed value it creates cost boundaries $a,b,r_j+v$, checks each relevant boundary and open cell, and directly compares $r_j-c+v$ with zero. Shared membership requires one cost satisfying every observation; varying-cost membership allows a separate witness per context.

To cover the value half-line, it uses independent boundaries $0,a-r_j,b-r_j$ when nonnegative, every intervening open cell, and the unbounded tail. The moving cost boundaries are parallel: their relative order never changes, so only crossings of $a,b$ can change feasibility. Every returned production endpoint must belong to the independently derived set. This checks whole-domain agreement for each declared finite instance instead of sampling arbitrary preference values.

Cost projections are checked by fixing cost and enumerating independent value breakpoints. Threshold projections use $v=c-\theta$ and cost breakpoints $a,b,\theta$, including both outer threshold tails. Joint membership, section boundaries, and witnesses are checked separately. The complete grid contains 633 zero-width cost cases that recover CP-ID01.

Reproduce from the repository root:

```bash
python -m competition_purpose.robust_identification_runner --config configs/robust_objective_identification.json --output results/robust-identification
python -m unittest discover -s tests -v
python formal/verify.py
```

Use a fresh output directory. The [artifact manifest](../../examples/robust-identification/artifact-manifest.json) lists the exact artifacts and their hashes; the [summary](../../examples/robust-identification/summary.json) records results and provenance. The runner distinguishes a failed internal consistency check from an input error. It does not impose fixed count targets. See the [verification record](../validation.md) for actual integrated test/compiler counts and the [formal package](../../formal/README.md) for declaration-level scope.

### Evidence boundary

The general real-valued claims above are handwritten affine-inequality arguments. The Python engine represents their exact rational endpoints, and the independent oracle verifies the declared finite cases over their continuous parameter domains. Lean checks the supplied integer-scaled statements and witnesses with the actual pinned compiler and axiom audit. It does not establish a general Python refinement or silently supply the density of real or rational returns.

## 9. Primary-literature comparison and novelty assessment

Our contribution is a scoped synthesis, exact implementation, and formalized examples. The threshold algebra, projection of nuisance parameters, and preservation of behavior under parameter transformations should not be advertised as new foundational methods.

| Primary source | Relevant contribution | Difference from CP-ID02 |
| --- | --- | --- |
| [Ahuja and Orlin (2001), *Inverse Optimization*](https://doi.org/10.1287/opre.49.5.771.10607) | Studies cost perturbations that make a supplied feasible solution optimal, including norm-minimizing inverse problems. | We retain the full admissible set rather than selecting the cost closest to a reference. A regularizer can select an explanation without making it identified by data. |
| [Manski and Tamer (2002), *Inference on Regressions with Interval Data on a Regressor or Outcome*](https://doi.org/10.1111/1468-0262.00294) | Derives identification regions under explicit interval-information and regression assumptions. | Our calculation is deterministic binary choice with one shared cost, not their population regression model or statistical estimator. |
| [Armstrong and Mindermann (2018), *Occam's Razor Is Insufficient to Infer the Preferences of Irrational Agents*](https://papers.nips.cc/paper_files/paper/2018/hash/d89a66c7c80a29b1bdbab0f2a1a94af8-Abstract.html) | Studies ambiguity in decomposing a policy into a planner and reward under unknown rationality. | We fix perfect optimization and obtain a different ambiguity from unknown cost. Their impossibility theorem is not a proof of our model-specific result. |
| [Skalse et al. (2023), *Invariance in Policy Optimisation and Partial Identifiability in Reward Learning*](https://proceedings.mlr.press/v202/skalse23a.html) | Characterizes partial reward identifiability through invariances of data sources and downstream tasks. | Our explicit cost/value shift is a small illustrative invariance with a known feasible menu and a restricted intervention family. |

The revealed-preference and inverse-reinforcement-learning sources compared in [CP-ID01](objective-identification.md#8-comparison-with-primary-literature) remain relevant. The [new BibTeX file](../../bibliography/robust-objective-identification.bib) records consulted versions and access. These comparisons use verified publisher/author abstracts and available primary text; we do not claim to reproduce those papers' theorems or to have conducted an exhaustive novelty search.

## 10. Strongest remaining objection and connection to the project

The strongest objection is that the analyst may not have independent bounds or a calibrated measurement of the relevant cost in the fixed utility normalization. Expenditure may be measurable while subjective effort, risk, opportunity cost, or other consequences remain omitted. A successful mathematical inversion of the stipulated model does not validate that model of a real person's motives.

The study also relies on known continuation behavior and noiseless optimal choice. It does not extend CP-ID01's pure-policy conclusions to randomized partner continuations, infer frequencies from support, or convert an empty set into a psychological diagnosis.

For the Land-inspired question, this result concerns a step from actions to objectives. It shows when that step is underdetermined and when additional information can strengthen it. It contains no population replacement, competitive entry, goal mutation, or long-run survival mechanism. Thus neither the invariant pair nor the measured-cost example establishes the survival or elimination of alternative purposes under unrestricted competition.

## 11. Most useful next question

Can an intervention on **upfront affordability**, combined with a known sufficiently favorable return, reveal the monetary cost separately from purpose? That would change a maintained assumption of this increment: budgets would no longer make D feasible in every candidate world. A high return could make delivery strictly desirable whenever feasible, so its availability could become informative about cost. The crucial criticism is that this would identify an upfront cash requirement, not automatically every subjective cost entering utility.

The [next parallel prompt](../../prompts/parallel-affordability-identification-next.md) specifies that research task and its failure controls. It preserves the primary continuation sequence and asks whether the proposed intervention actually breaks the equivalence under a precisely stated observation model.
