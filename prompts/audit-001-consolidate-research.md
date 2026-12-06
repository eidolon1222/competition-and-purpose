# Audit 001 continuation: consolidate the claims before extending the model

## Status and purpose

This is the advisor's recommended continuation after the whole-project review on **6 December 2026**. Read [the review](../docs/reviews/2026-12-06-project-audit.md) first. It is a recommendation on a separate review branch, not evidence that a running schedule has been changed. The existing CP022-to-CP023 prompt remains preserved as part of the research history.

**One next task:** produce a focused synthesis and a decision about the next research question. Do not automatically implement CP023, CP-ID03, a new simulation, or another formal theorem package as part of this task. First establish which unresolved claim another model would actually decide.

The project has real exact mathematics and reproducibility infrastructure. Its main weakness is that the later receipt and audit studies no longer directly address whether consequential alternative purposes can remain competitively viable. The synthesis should preserve the useful results and the failed favorable cases, while making that missing connection explicit.

## Ownership, remote state, and publication

- Repository: **https://github.com/eidolon1222/competition-and-purpose**.
- Use only the **SofiyaGithub** connection. Verify authenticated username **eidolon1222**, numeric account ID **266383255**, before remote writes. Never substitute another connected account. Do not include account emails, credentials, or private correspondence.
- Read `AGENTS.md`, `docs/advisory-protocol.md`, `docs/research-protocol.md`, this review, and current remote branches before editing. A saved prompt does not establish that the current head remains unchanged.
- Preserve concurrent work. Use a new review/research branch and non-forced updates. Do not merge unrelated branches merely to simplify the synthesis. Do not modify the old CP-ID01 branch or PR as part of this new increment.
- No changes to automation schedules, external outreach, account settings, or publication outside this repository are part of this task.
- Keep immutable study archives and their manifests intact. If a repair is later implemented, publish a versioned successor with explicit provenance.

## Audited evidence and exact snapshots

| Track | Audited source commit | What is present |
| --- | --- | --- |
| Main | `b83447ba007d94e6e3aaf129c17ebe61d222c54b` | Baselines and CP001–CP008 |
| Identification | `945c075b2615de33dd3f38788cf18d1b81554dd9` | CP-ID01 and CP-ID02 on the CP008 baseline |
| Later studies | `4fe0bd2c19283e2b202849fe2e72985ec91ec3ee` | Integrated CP009 and registered CP010–CP022 archives |

Resolve the actual review commit containing this prompt from Git history; its own identifier cannot be written into its contents without a circular reference. These source pins define the audit, rather than a claim about future commits.

Observed in this review:

- Later-study core Python suite: **102 tests passed**.
- Archive verifier: all **14 registered archive pins** passed manifest checks; **102 standalone tests** across CP010–CP022 passed, including independent arithmetic checks and exact output replays. CP009 is integrated and its registered patch is checked against the tree.
- Identification branch Python suite: **143 tests passed**.
- Later-study hosted run [47700210318](https://github.com/eidolon1222/competition-and-purpose/actions/runs/47700210318), on exact commit `4fe0bd2`, succeeded. Its logs show the core Lean build and axiom audit passing and all **73 standalone declarations** in CP010–CP022 audited. There are **75 core declarations** at that revision.
- Main and identification formal source hashes match their recorded reports, with **71** and **90** declarations respectively. These branches overlap substantially; never add their counts as if they were independent discoveries.
- The review did not run a fresh local Lean compiler build. Hosted compilation evidence, source inspection, handwritten arguments, and fresh Python executions are distinct evidence types.

### Reproduction

Use separate clean checkouts or worktrees at the specified commits; do not reset someone else's working tree. At `4fe0bd2`:

```bash
python -m unittest discover -s tests -v
python studies/verify.py manifest
python studies/verify.py python
```

At `945c075`:

```bash
python -m unittest discover -s tests -v
```

If changing formal sources, use the pinned Lean toolchain and the repository's actual build/audit commands. `python studies/verify.py lean` checks the standalone archive declarations. Read `.github/workflows/research-checks.yml` for the core build/audit procedure. Do not report a future or skipped check as passing. For a documentation-only synthesis, check citations, calculations, links, and claims; another full numerical sweep is unnecessary unless a concrete uncertainty requires it.

## Conclusions the synthesis must preserve

### 1. Optimization restrictions are part of the result

In CP001–CP003 the material optimizer has the same opportunities and fewer purpose constraints. Its feasible policy set contains the constrained planner's set. Therefore the constrained planner cannot outperform its own unconstrained material optimum. Research content lies in the conditions for equality or a strict loss, including whether the storage bottleneck can be removed.

In the private-type renewal model, fix a receiver strategy and let both types share the same material payoff and action menu. The material type can copy the purpose type's lottery and maximizes material cash. Consequently its equilibrium expected cash is at least the purpose type's. A cash-proportional population process added to those unchanged primitives cannot create a strict purpose-type cash advantage. This is a conditional best-response argument, not a general theorem about all intelligent agents or all survival criteria.

### 2. A profitable receiver contract is different from actor viability

CP010's focal receiver gain is `1/6`. The purpose actor's cash is `-1 + (1/3)(9/10) = -7/10`; the material actor's cash is `(1/3)(1/10) = 1/30`. The actor gap is `-11/15`. The type prior is supplied externally, and no replacement/investment process establishes survival. Keep actor cash, purpose utility, behavior, receiver cash, and sponsor cash separate.

CP015's high-service target increases joint service from `2/5` to `3/5` while reducing receiver cash from `3/10` to `13/100`. Across its six locked settings and feasible parameter ranges, no funded target pure continuation beats the better outside option at a nonnegative surcharge. Mixed continuations were not exhaustively analyzed. At that anchor both types choose joint effort, so the improvement itself does not establish distinctive goal-driven behavior.

CP016 makes target receiver cash `58/100`, versus `57/100` for no offer, while sponsor debits are `45/100` and `27/100`. The two-ledger target gap remains `-17/100`. That is not a welfare calculation; the beneficiary's value and the sponsor's participation and replenishment are not modeled.

### 3. The verification impossibility is conditional on a pivotal preference range

CP006–CP008 fixes delivery cost at 1 and purpose value at `3/4`. A no-delivery/no-renewal equilibrium then obstructs strictly robust positive-fee verification under the declared comparison of continuation supports.

The review independently calculated a sensitivity example outside that range: cost 1, purpose value `5/4`, material value 0, prior `1/2`, actor renewal return 0; Basic report `(h,f)=(1/2,1/2)`, confirming report `(3/4,1/4)`, fee and available budget both `1/8`. Material actors uniquely abstain and purpose actors uniquely deliver. Basic receiver cash is zero for every credible pure or mixed continuation. Confirming receiver cash is `1/4` under its unique renewal policy. Every admissible fee-adjusted comparison gains `1/8`.

This is a handwritten exact sensitivity result with independent arithmetic, not a flaw in the original scoped theorem, a checked-in generalized production solver, or a new Lean-verified result. A future study of verification should separate `value < cost`, `value = cost`, and `value > cost` before making broader claims.

### 4. Identification is an auxiliary question

CP-ID02 shows that return-only choices depend on the net threshold `cost - purpose_value` and derives the compatible threshold set under its stipulated choice model. Finite records generally leave a set of thresholds rather than one point; even complete choice support over nonnegative returns cannot distinguish different strictly negative thresholds. Shifting cost and value by the same admissible amount leaves every return-only response unchanged. That is a valid inference limit. It does not show that two types with equal technology survive head-to-head competition, nor that an observed motive has been measured. Preserve the existing qualifications about stable preferences, optimization, known continuation structure, nuisance costs, ties, and compatibility sets rather than confidence intervals.

### 5. The latest studies need an explicit claim connection

CP018–CP022 address finite payment identification and audit design. Their missing connection from audit policy to agent resources and competition is acknowledged. Do not turn repeated caveats into an assumption that the connection exists. CP022's exploration choice is limited to its four-point grid, chosen variance/weight ceilings, synthetic truth placements, and conclusive reviews.

The review also found a small CP020 API defect: `snapshot` validates `events` by iterating it, then iterates it again after sorting. A generator is exhausted and produces zero counts. Published list-based fixtures are unaffected. Record this separately from substantive scientific objections and from any later versioned fix.

## Deliverable: one coherent synthesis and a decision

Write a concise main report, approximately 6–10 pages of equivalent prose, with appendices only where needed. It must include:

1. **One precise target question.** State the environment class, opportunities available to competitors, horizon, information, and meaning of competitive viability. Distinguish wealth from capability; distinguish surviving preference, consequential behavior, population persistence, and within-agent goal change.
2. **A claim/evidence map.** Map each study group to H1, H2, H3, or supporting method only. For each main claim list assumptions, mathematical evidence, computational scope, empirical status, nearest prior literature, and the strongest unresolved objection. Do not relabel a receiver cash comparison as H2.
3. **Three central results.** Prefer the common-menu/copying restriction, the fair-outside-option correction, and the cost/value identification boundary. Give derivations and one small example for each. Explain what fails when a pivotal assumption changes. Place subsidiary payment/audit exercises in a clearly described appendix.
4. **A literature comparison.** State the closest known result and the exact incremental contribution, if any. An expository synthesis or reproducibility contribution is a legitimate outcome. Do not claim foundational novelty from having implemented an established method.
5. **The missing mechanism.** Explain which connection from action to return, reinvestment, capability, and selection is absent. Explain why appending a growth plot to a stipulated cash ranking does not close it.
6. **A next-step decision.** Recommend either finishing as a bounded expository/reproducibility project, undertaking a narrowly justified empirical replication, or specifying one dynamic competition model. State what either possible result of that next step would change.

Preserve adverse results, unsupported cases, ties, infeasibility, and empty pure support. CP013 onward often studies pure continuations; do not inherit mixed-equilibrium completeness from an earlier study. Report synthetic grid counts as design-dependent calculations, never empirical sample sizes.

## Closest primary sources

- Land, *Against Orthogonality* (2013), reproduced in [A Nick Land Reader](https://endchan.org/.media/a65c7f6237d1b69dd98a0ec66e0179e5-applicationpdf.pdf), printed pp. 54–55. The motivating claim concerns competition and self-improvement; identification of motives is a different claim.
- Skalse et al. (2023), [Invariance in Policy Optimisation and Partial Identifiability in Reward Learning](https://proceedings.mlr.press/v202/skalse23a.html): relevant to reward ambiguity, with a much broader setup than the elementary CP-ID02 invariance.
- Holmström and Milgrom (1991), [Multitask Principal–Agent Analyses](https://web.stanford.edu/~milgrom/publishedarticles/Multitask%20Principal%20Agent.pdf): relevant to effort shifting when one task dimension is rewarded or measured.
- Horvitz and Thompson (1952), [A Generalization of Sampling Without Replacement from a Finite Universe](https://ww2.arb.ca.gov/sites/default/files/2025-09/Horvitz-GeneralizationSamplingWithout-1952.pdf): the established inverse-inclusion estimator used in the audit branch.

This is a targeted comparison, not an exhaustive novelty search. Verify additional relevant primary literature before making stronger originality claims.

## Conditions for a later dynamic-model proposal

Do not implement this proposal during consolidation. If it is the justified recommendation, specify one loop: interaction produces returns; agents can invest those returns; the changed state affects subsequent competitive success. Reuse one existing renewal/commitment mechanism.

Require common feasible actions, information and investment opportunities; a competent long-horizon comparator; recurrent purpose expenditure that changes behavior; explicit treatment of commitment, copying and matching; binding actor and institution budgets; and a predeclared selection/invasion criterion. Include neutral ties, adverse environments, finite-horizon sensitivity, and any terminal convention. A claim of long-run survival needs its own argument. If a commitment mechanism helps, both goal types must have fair access and its actual cost must be counted.

State whether the target is strict advantage, persistence despite a disadvantage, or neutral coexistence. These are different conclusions. A successful answer can be a no-go result or a robust survival region. No preferred philosophical verdict is required.

## Acceptance and stopping criteria

Accept the synthesis when a reader can identify exactly what is established, why it is relevant, and what remains missing without opening every archive. The owner should be able to explain one boundary and one failed favorable case in ordinary language and reproduce a small numerical example.

Stop and revise a proposed next model if its result merely restates an assigned fitness advantage; denies a useful action to the comparator; relies on an indefinitely funded unexplained sponsor; treats identical behavior as consequential goal persistence; or substitutes the count of proofs/experiments for a contribution. Do not extend the audit-record chain solely because the preceding prompt suggests another adjacent issue.

If no distinct research contribution beyond established methods and tailored examples remains, finish and label the project honestly as a student theoretical synthesis and reproducibility portfolio. That is a valid completed project.

At completion, update `docs/validation.md` with checks actually performed, explain the findings plainly, publish the reviewable result safely using the authorized account, and write the next detailed continuation prompt. Keep recommendations separate from actions actually taken.
