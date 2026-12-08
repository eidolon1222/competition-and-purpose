# Project audit: Competition and Purpose

> **Historical source note (8 December 2026).** This is the 6 December 2026
> [audit on its original branch](https://github.com/eidolon1222/competition-and-purpose/blob/701d6c41b5660264de6f73ca5fd9f982c279972f/docs/reviews/2026-12-06-project-audit.md)
> of the three exact revisions listed below, not an audit of the
> current branch tips or subsequent studies. Its findings and proposed
> next steps are retained as a historical record. Math delimiters and
> historical link targets were adjusted for this copy.

**Date:** 6 December 2026

**Owner:** eidolon1222

**Status:** AI-assisted research and technical review of three pinned snapshots

## 1. Overall judgment

This is a worthwhile student project with unusually explicit assumptions, reproducible calculations, and careful boundaries around formal verification. Its early sequence makes useful progress on the cost of pursuing an alternative purpose. Its later sequence increasingly studies synthetic payment records and audit sampling. Those are legitimate mathematical subjects, but they no longer directly answer the project's central question about competitive selection.

The recommended action is **consolidation before another model extension**. Keep the existing results, including unfavorable ones, and write one coherent account of what they establish. Then choose one missing mechanism or one bounded empirical question. Automatically executing the next audit continuation would add detail without resolving the central gap.

The assessment differs by objective:

| Objective | Assessment |
| --- | --- |
| Learn mathematical modeling and verification | Productive, provided the student can explain and alter the models independently. |
| Produce reliable conditional calculations | Substantial evidence of success on the checked snapshots. |
| Investigate the original competitive-selection claim | Useful early groundwork; no completed dynamic test among competent optimizing agents. |
| Establish a new scientific contribution | Not established by the current literature comparisons or results. |
| Produce empirical evidence | Not yet: the project contains constructed examples and model evaluations. |
| Continue the current sequence efficiently | A research decision is needed before more synthetic audit machinery. |

Confidence is high about the mismatch between the central question and the latest continuation, and about the established nature of several mathematical methods. Confidence about the absence of any publishable novelty is necessarily lower: this review is a targeted comparison, not an exhaustive literature search or a journal referee decision.

## 2. Scope, snapshots, and verification evidence

This is an AI-assisted review, including parallel research and technical checks. It is **not human peer review**, a line-by-line examination of every source file, or an empirical validation of the models. The review examined the research protocol, agenda, roadmap, main update chain, identification analyses, selected implementations and formal statements, study summaries and archives, continuation prompts, and verification records. Focused independent calculations challenged important interpretations.

The three snapshots were kept separate:

| Snapshot | Exact revision | Relevant content |
| --- | --- | --- |
| Main | [`b83447ba007d94e6e3aaf129c17ebe61d222c54b`](https://github.com/eidolon1222/competition-and-purpose/commit/b83447ba007d94e6e3aaf129c17ebe61d222c54b) | Core development through costly verification, CP008. |
| Parallel identification | [`945c075b2615de33dd3f38788cf18d1b81554dd9`](https://github.com/eidolon1222/competition-and-purpose/commit/945c075b2615de33dd3f38788cf18d1b81554dd9) | CP-ID01 and CP-ID02, including unknown-cost identification. |
| Dot study branch | [`4fe0bd2c19283e2b202849fe2e72985ec91ec3ee`](https://github.com/eidolon1222/competition-and-purpose/commit/4fe0bd2c19283e2b202849fe2e72985ec91ec3ee) | Integrated CP009 and registered studies through CP022. |

Fresh local verification passed **102 core Python tests on the Dot snapshot**, and **102 archived Python tests across the 13 standalone CP010–CP022 studies**. All 14 archive pins and the checked archive replay gates passed. The parallel identification snapshot passed **143 Python tests**. These are separate suites over overlapping development histories; adding their counts would misrepresent the amount of independent coverage.

The review inspected successful [GitHub Actions run 47700210318](https://github.com/eidolon1222/competition-and-purpose/actions/runs/47700210318) for the exact Dot head. Its hosted checks compiled and audited **75 core and 73 standalone Lean declarations**. This audit did not freshly rebuild that Lean package locally. The source hashes in the main and identification formal reports were checked against their respective source snapshots; those reports cover 71 and 90 declarations. Matching report hashes is evidence about provenance, not a substitute for a fresh compiler run. Declaration counts across these branches must not be summed.

Independent review also reproduced the CP020 iterable defect, the CP010 actor-cash comparison, and the verification sensitivity calculation described below. It examined a CP022 exploration choice outside the published grid. These checks support specific conclusions; they do not certify every possible configuration or every scientific interpretation.

## 3. The question that needs to remain central

Land's *Against Orthogonality* states:

> Any intelligence using itself to improve itself will out-compete one that directs itself towards any other goals whatsoever.

The surrounding passage connects intelligence optimization with selection across competitive environments. The primary essay is reproduced on printed pages 54–55 of [*A Nick Land Reader*](https://endchan.org/.media/a65c7f6237d1b69dd98a0ec66e0179e5-applicationpdf.pdf). The original website URL was inaccessible during this review; the reprint was inspected. The following distinctions are our analytical reconstruction, not definitions supplied by Land.

Three questions must remain separate. First, can an intelligent agent possess a different terminal goal? Second, can agents whose different goals recurrently affect costly decisions remain competitively viable? Third, do competition or self-modification cause goals themselves to change? A result about observational ambiguity answers none of these automatically. Displacement of fixed types would not show that an individual changed its objective.

The [research protocol](https://github.com/eidolon1222/competition-and-purpose/blob/b83447ba007d94e6e3aaf129c17ebe61d222c54b/docs/research-protocol.md) already handles these distinctions well. H1 asks whether consequential alternative purposes impose an unavoidable net competitive disadvantage within a specified environment class. H2 asks whether recurrent pursuit remains viable against an optimally responding capability-growth competitor. H3 adds institutional durability, enforcement, exit, entry, and institutional competition. Preference persistence, behavioral persistence, and competitive persistence are explicitly distinguished.

A fair opponent must be able to invest, conserve resources, cooperate, maintain infrastructure, use available commitments, and copy useful behavior. Calling an agent a capability optimizer does not justify restricting it to immediate reinvestment or forbidding cooperative strategies. Conversely, observing successful cooperation does not establish that its agent values cooperation intrinsically.

The protocol's own standard is therefore demanding and appropriate. The baseline selection arithmetic establishes a conditional relationship between supplied growth rates. The allocation models establish conditional resource costs. The interaction models establish particular equilibrium possibilities and incentive constraints. None alone establishes H2 or H3.

A mathematical counterexample can defeat a genuinely universal statement without estimating how common its conditions are. That should not be dismissed. But the relevant statement must be specified first: a fixed storage ceiling can defeat a claim about unavoidable terminal resource loss while leaving a claim about adaptive competitors in expandable environments unresolved. Similarly, a theorem under positive uncompensated growth costs can explain displacement without showing that those costs are unavoidable in nature.

This is why the project needs both precision and relevance. Theoretical work need not collect data to count as serious research, and elementary mathematics need not become more complicated to become useful. It does need a question whose answer changes what the reader should believe, a justified relationship between the formal assumptions and that question, and an honest account of what existing literature already answers. Reproducibility supports that reasoning; it cannot replace it.

## 4. Coverage and research relevance

The review covered the full study sequence at the research-summary level and examined selected components more deeply. The table identifies the strongest justified interpretation, rather than treating every increment as an equally direct test of Land.

| Study or group | Main finding or purpose | Relevance and remaining gap |
| --- | --- | --- |
| Selection baseline | Relative shares follow assigned positive growth factors. | Checks selection arithmetic; the competitive advantage is an input. |
| CP001–003 | Exact investment frontiers, removable storage, fixed versus proportional goal floors. | Direct groundwork for H1; no optimizing population competition. |
| CP004–005 | Shared commitments, copying, voluntary renewal and overlapping behavioral support. | Useful for H1/H2 mechanisms; cooperation does not identify purpose. |
| CP006–007 | Noisy evidence and pure/mixed equilibrium support. | Tests information assumptions; fixed prior and value parameters constrain conclusions. |
| CP008–009 | Priced verification and comparisons at matched behavior. | Separates information effects from continuation-selection artifacts. |
| CP010–011 | Funded bonuses and exact incentive bands. | Receiver gains and actor viability must be distinguished. |
| CP012–014 | Joint quality, effort substitution and better-targeted bonuses. | Valid measurement/incentive questions; no capability-selection dynamic. |
| CP015 | Fees and comparison with both proxy and no offer. | Better service can coexist with worse receiver cash. |
| CP016–017 | Sponsor financing, dated settlement and collection. | Funding feasibility is not total value or sustainable institutional competition. |
| CP018–020 | Receipt bounds, selective repair and payment-attempt lineage. | Supporting measurement methods; policy-to-selection bridge remains absent. |
| CP021–022 | Recipient sampling, inverse inclusion and exploration. | Sampling-design exercises; no tested purpose-to-growth mechanism. |
| CP-ID01–02 | Compatible preferences, counterfactual responses and cost/value confounding. | An inference side track; no survival or goal-modification theorem. |

Several early increments deserve particular credit. CP001 explains its zero-cost purpose result as forced disposal under binding capability and storage ceilings. CP002 then gives both planners a storage-upgrade option and breaks many favorable ties. CP004 allows material agents to copy useful commitments. CP007 corrects conclusions that were too restrictive when only pure choices were considered. CP008's identical-technology placebo shows how freely pairing continuations can manufacture an apparent purchase benefit. These are meaningful adverse checks.

The later problem is strategic accumulation. Each extension is locally understandable, yet the chain has moved from investment and competition to payment flags and evidence resolution. [Continuation 022](https://github.com/eidolon1222/competition-and-purpose/blob/4fe0bd2c19283e2b202849fe2e72985ec91ec3ee/prompts/022-next-research-step.md) proposes twelve synthetic claims, procedural violations, unresolved correctness, late evidence, and appeals. It adds neither a capability production function nor an optimizing competitive population. The archived CP022 account accurately acknowledges that its policy-to-payoff bridge remains missing. Repeatedly acknowledging that gap does not close it.

The project also needs a coherent front door. The latest README points to CP022 while its final description of the next contribution still describes matched verification. The agenda and current continuation no longer identify one central next question. This is a research-management issue with practical consequences: a successor assistant can efficiently execute the wrong priority.

## 5. Mathematical findings that change interpretation

### 5.1 Shared opportunities impose a copying bound

Fix a receiver strategy, common information, and a shared feasible action menu. Let material cash from action or policy $a$ be $C(a)$. A risk-neutral material optimizer chooses an element of $\arg\max_a\mathbb E[C(a)]$. A purpose type chooses using an additional goal term. Whatever feasible policy the purpose type chooses, the material optimizer could choose that same policy. Consequently,

$$
\mathbb E[C(a_P)]\leq \max_a\mathbb E[C(a)] =\mathbb E[C(a_M)].
$$

This is an elementary optimality argument, not a new general theorem. It applies to the compared choices under the fixed response strategy and common feasible opportunities. It does not compare arbitrary different equilibria or establish an impossibility across every possible institutional game.

It nevertheless matters centrally here. Merely appending cash-proportional population dynamics to these fixed-response comparisons cannot produce a strict purpose-type cash advantage. A strict purpose-type material advantage would require identifying what changes the comparison: for example, different credible commitments, endogenous matching or responses, or state dependence. Those mechanisms need explicit assumptions. An unmodeled trust premium would simply reinstate the original exogenous benefit. Neutral persistence, or viability under a different explicitly justified criterion, remains a separate possible research outcome.

### 5.2 The robust verification obstruction depends on the value domain

CP006–008 fixes the purpose value at $3/4$, below delivery cost one. If the receiver expects no delivery and will not renew, neither type wants to deliver. This supports a no-delivery continuation even under improved evidence. A positive verification fee cannot strictly improve receiver cash in every admissible continuation pairing when that continuation remains available.

That is a real result for the benchmark, but it does not establish that better evidence can never be robustly worth buying. An independent handwritten sensitivity calculation changes the purpose value to $5/4$, keeps the material value zero and cost one, uses prior $1/2$, and sets the actor's renewal return to zero. The purpose type then strictly delivers and the material type strictly refrains.

With a basic uninformative report, hit and false-positive rates both $1/2$, either report leaves posterior delivery probability $1/2$. Receiver cash is zero for every credible renewal response. With confirmation hit rate $3/4$ and false-positive rate $1/4$, the report posteriors are $3/4$ and $1/4$. The unique credible rule renews after the positive report and declines after the negative report. Gross receiver cash is $1/4$. A fee and available verifier budget of $1/8$ produce a strict gain of $1/8$ against every basic continuation.

The review independently reproduced the event masses and cash arithmetic. This is **outside the original benchmark**, not an error in its scoped theorem or a Lean-verified extension. Its strategic implication is that assumptions about intrinsic value should receive sensitivity analysis before an impossibility interpretation is generalized.

### 5.3 Receiver gains are not actor viability

In the reviewed CP010 example, a receiver gain of $1/6$ coexists with expected actor cash of $-7/10$ for the purpose type and $1/30$ for the material type. Their difference is $-11/15$. These values were independently reproduced from the supplied model.

There is no contradiction: a partner can benefit from an actor's willingness to accept a material sacrifice. But that receiver benefit is not evidence that the sacrificing actor is competitively viable. The relevant ledger must be selected by the research claim, not by which outcome improves.

CP015 provides another useful negative result. At its highlighted point, joint service rises from 0.4 to 0.6 while receiver cash falls from 0.30 to 0.13; both actor types choose joint effort. Across the six locked settings and their feasible parameter ranges, no funded target pure continuation beats the better outside option at a nonnegative surcharge. Mixed continuations were not exhaustively analyzed. Better service, different motives, higher cash and superiority over the relevant outside option are distinct statements.

In CP016, under the same funded sponsor contract, target receiver cash is 0.58 versus 0.57 for no offer, while sponsor payments are 0.45 and 0.27 respectively. The combined incremental cash balance is therefore $0.01-0.18=-0.17$. This is not a welfare estimate: service value could matter to an explicitly modeled beneficiary. It also does not establish sustainable financing. A sponsor's willingness and capacity to keep paying require their own mechanism.

### 5.4 CP022's exploration conclusion is grid-specific

CP022 considers exploration shares $0,1/4,1/2,1$. Its claim that only full exploration meets both declared safeguards on that grid is correct. The review separately evaluated $q=9/10$, which was not a published grid point.

At that share, an outside-target claim has inclusion probability $q/3=3/10$, and the largest inverse weight is $10/3<6$. The adverse outside-target placement has variance

$$
\frac{1}{5q}-\frac19=\frac19,
$$

which meets the variance ceiling. An additional exact evaluation using the archived calculator over all 15 stipulated two-mismatch placements gives this as the worst variance. Expected discoveries in the aligned placement are $2-4q/3=4/5$, compared with $2/3$ under uniform exploration. This sensitivity evaluation uses the existing calculator; it is not an independent replacement implementation.

This does not invalidate the original four-point result. It shows why that result must not become a recommendation that full exploration is uniquely required among all possible shares. A later continuous-design exercise would be a new analysis with its own scope, not a retroactive change to the locked grid.

## 6. Novelty and the nearest literature

The current evidence supports a transparent synthesis, exact worked applications and reproducible implementations. It does not establish foundational novelty. The identification notes state this honestly; the same discipline should apply to later studies.

The most useful primary comparisons are these:

| Work | What is already established | What this project adds at present |
| --- | --- | --- |
| [Skalse et al. (2023), *Invariance in Policy Optimisation and Partial Identifiability in Reward Learning*](https://proceedings.mlr.press/v202/skalse23a.html) | Reward ambiguity can be characterized through invariances of data sources and downstream tasks. | Small exact examples with feasibility, costs, and explicitly retained explanations. |
| [Holmström and Milgrom (1991), *Multitask Principal–Agent Analyses*](https://web.stanford.edu/~milgrom/publishedarticles/Multitask%20Principal%20Agent.pdf) | Incentives on measured dimensions can redirect effort away from other valuable tasks. | A finite joint-quality game, controls, exact comparisons and scoped formal arithmetic. |
| [Horvitz and Thompson (1952), *A Generalization of Sampling Without Replacement from a Finite Universe*](https://ww2.arb.ca.gov/sites/default/files/2025-09/Horvitz-GeneralizationSamplingWithout-1952.pdf) | Unequal inclusion probabilities support unbiased finite-population estimation with appropriate weighting. | Explicit six-claim examples, duplicate attempts and exploration sensitivity. |
| [Belot and Schröder, *The Spillover Effects of Monitoring: A Field Experiment*](https://pubsonline.informs.org/doi/abs/10.1287/mnsc.2014.2089) | An actual experiment studies monitored quality and unmonitored punctuality/theft. | Motivation for the synthetic distinction; no reproduced empirical analysis yet. |

CP-ID01's binary-choice bounds are elementary revealed-preference restrictions. CP-ID02's transformation $(c,v)\mapsto(c+h,v+h)$ preserves $r-c+v$, so return-only observations cannot separate those parameter pairs. This is a precise illustrative invariance. Its assumptions differ from ambiguity caused by unknown rationality, and the project correctly notes exceptions and added-information cases. It is not a general impossibility result about discovering anyone's purposes.

CP012 uses the familiar Fréchet bound $\max(0,a+c-p)\le x\le\min(a,c)$. Nonnegativity of the four cells $x,a-x,c-x,p-a-c+x$ immediately yields it. Calling the application useful is justified; calling the bound itself a discovery is not.

CP021–022's inverse-inclusion calculation is a Horvitz–Thompson application. Positive inclusion, expectation cancellation, and the variance cost of tiny inclusion probabilities are established ideas. CP013's effort distortion belongs beside the multitask-agency literature. These closest-method comparisons should be made explicit in a consolidated report.

A particular counterexample, synthesis or verified benchmark may still have value. The necessary question is what a reader learns that is absent from the closest prior treatment, and why that difference matters. More grid cells, more theorem declarations and a novel combination of filenames cannot answer that question.

## 7. Engineering and artifact findings

The archive design has a substantial strength: immutable original bytes, manifests, deterministic replay, independent checks and pinned formal tools make the historical studies recoverable. The fresh runs support the reliability of the checked outputs. No central numerical result was overturned by this review.

One low-severity implementation defect was independently reproduced in CP020's archived `attempts.py`: `snapshot` validates an iterable and subsequently sorts that same iterable. A generator is exhausted by validation. A list containing an issue and settlement produces counts 1/1, while an iterator over the same records produces 0/0. Published fixtures use lists and are unaffected. A future focused fix should materialize the iterable once and verify equivalent list/generator behavior; it should preserve the original archive and explicitly record the correction.

The ZIP-based presentation is less convenient for scientific review than for reproduction. Readers cannot readily browse, link, search or compare most study source on GitHub. Preserve all original archives, but provide browsable extracted source or generated study pages for future consolidated presentation. This is an accessibility improvement, not a reason to rewrite checked history.

The main snapshot's formal overview is stale: it describes 58 declarations, while its source and recorded report contain 71. That is a documentation defect, not a failed proof. It is another reason to reconcile the front-page summaries during consolidation.

Proof and software claims should retain their current distinctions. Lean verifies the supplied mathematical declarations. It does not automatically verify solver completeness, serialized artifact correctness, Python refinement, choice of utility model, or empirical relevance. Passing tests reduces specific implementation risks; it does not convert an assumption into evidence.

## 8. Prioritized next milestone and decision gates

### First: consolidate and decide

Complete one bounded research report before CP023 or CP-ID03. The report should lead with one precisely quantified question and three central results. Put supporting exercises in appendices, preserving all artifacts and negative cases. This is an opportunity to complete a student research contribution, not merely prepare another continuation.

Acceptance criteria are:

1. Define the environment class, competitor policy set, horizon and competitive outcome.
2. Map each central claim to H1, H2, H3 or supporting methodology.
3. Give hand derivations and executable witnesses for the selected results.
4. Compare those results with the nearest primary work and state the actual contribution.
5. Explain the missing behavioral, payoff and selection connections.
6. State one unresolved proposition for which either answer would change the conclusion.
7. Record a deliberate choice between finishing the synthesis, empirical work, and a new dynamic model.

The student should be able to derive one boundary, explain a failed favorable case, and predict the result of changing one assumption. That is a more meaningful educational gate than the number of generated files.

**Stop criterion:** if the best contribution remains an exposition and reproducibility collection, finish and label it accordingly. That is a legitimate outcome. Do not indefinitely extend the audit sequence to manufacture an impression of novelty.

### If continuing theory: close one dynamic loop

A new model should connect an interaction's returns to investment and then to a declared competitive outcome. Reuse one existing renewal or commitment mechanism. Address the copying bound before implementing population simulation: explain which justified feature allows the desired comparison to be informative.

Both types need shared opportunities and a competent objective-matched reference. The material competitor's long-horizon objective must be explicit; a myopic cash best response cannot silently represent it. Measure preference retention, consequential goal expression and competitive persistence separately. Put enforcement and transfers on ledgers, include the relevant outside option, and report equilibrium ambiguity.

Success is a bounded displacement result, a robust survival region, or a clear boundary between them. A negative result counts. Stop or narrow the claim if an apparent advantage comes from assigned fitness, a copying restriction without justification, an unexplained sponsor, or an arbitrary terminal convention. Finite-horizon results should remain finite-horizon claims unless an asymptotic argument is actually proved.

### If continuing empirically: reproduce one mechanism

The Belot–Schröder study already motivating CP012–013 is a plausible bounded candidate. Its publisher advertises supplemental data. First establish access and reproduce one published treatment contrast. Then check whether quality and punctuality are linked at a suitable common unit before defining a joint outcome. A treatment involving monitoring and penalties must not be relabeled as the synthetic bonus intervention.

Success would be a reproducible empirical mechanism comparison with justified units and uncertainty. Stop if data access, linkage or outcome definitions cannot support the intended question. Even a successful reanalysis would concern monitoring and multidimensional performance, not terminal motives or Land's unrestricted selection claim.

## 9. Reporting commitments

Future explanations should retain six boundaries: compatibility of motives is not their survival; receiver cash is not actor viability; financing is not welfare; synthetic grid counts are not frequencies; checked declarations are not model validation; and a locally natural continuation is not automatically the best research direction.

The project has enough material to warrant a careful synthesis now. The most useful improvement is to make the central conclusion easier to state and assess, then require any next increment to resolve a named gap in that conclusion.

The detailed proposed next task is [Audit 001: consolidate the claims and decide the next research question](https://github.com/eidolon1222/competition-and-purpose/blob/701d6c41b5660264de6f73ca5fd9f982c279972f/prompts/audit-001-consolidate-research.md). This review does not change automation schedules or merge the separate research tracks.
