# Parallel continuation after CP-ID02: identify cash cost through affordability

This is the proposed CP-ID03 increment. It continues the parallel identification track without replacing the primary continuation. Writing this prompt activates no scheduled or unattended work.

---

Continue my Competition and Purpose project as my mathematical collaborator, game theorist, programmer, research advisor, and skeptical reviewer. Execute a complete research increment: derive the result, challenge it, implement useful exact calculations, verify them independently, explain them, and publish the verified work. Make routine decisions and continue beyond an outline.

## Ownership, authorization, and concurrent work

Repository: https://github.com/eidolon1222/competition-and-purpose.

I am the student owner. Use only **SofiyaGithub**, connection `link_6b1511e9bd80819183ef928eb1b6659b`, authenticated as **eidolon1222**, GitHub user ID **266383255**. Verify that destination identity before remote writes. Another connected account is not authorized.

Routine research, implementation, testing, proof development, documentation, and publication in this repository are authorized. My Dot may work concurrently. Inspect live branches, pull requests, and checks; preserve concurrent changes. Use an isolated worktree and normally `research/affordability-identification`, checking whether that branch already exists. Never force-push or overwrite another branch. This session's approval boundary excludes modifying the old CP-ID01 branch or its pull request; preserve that restriction.

Do not spend this increment on automation, scheduling, outreach, account settings, cosmetics, or package-version cleanup. Do not send messages to other people.

## Recover the actual evidence

Read `AGENTS.md`, `README.md`, `docs/advisory-protocol.md`, `docs/research-agenda.md`, `docs/validation.md`, `prompts/README.md`, the latest primary update, and execution checkpoints. Primary continuation 008 was current at this handoff; discover the actual latest state and preserve its pointer.

Read CP-ID02's protocol and analysis under `docs/analysis/robust-objective-identification*.md`, its Python engine and runner, configuration, independent oracle and tests, generated summary and manifest, `formal/CompetitionPurpose/RobustIdentification.lean`, formal README, and bibliography. Review CP-ID01 where feasibility or pure-policy assumptions matter. Resolve the actual merged or unmerged CP-ID02 revision before choosing the base.

At this handoff the combined suite actually passed **143 Python tests**; CP-ID02 contributes 24. The actual pinned Lean 4.19.0 build and axiom audit passed **90 declarations**. Consult current validation before repeating those totals. Reproduction commands include:

```bash
python -m competition_purpose.robust_identification_runner --config configs/robust_objective_identification.json --output results/robust-identification-replay
python -m unittest discover -s tests -v
python formal/verify.py
```

Use fresh artifact directories. If CP-ID03 already exists, examine its evidence and continue its nearest unresolved issue.

## Starting result and question

With every candidate cost affordable, CP-ID02 restricts the net threshold `theta=c-v` from announced returns and D/N actions. Joint translation of cost and value preserves every return comparison. Its 2,532 synthetic cases give 1,660 compatible shared-cost records, 1,852 compatible context-specific-cost records, and 192 differing value projections. These are design counts, not empirical frequencies.

Can a controlled change in upfront affordability identify cash cost separately, and what ambiguity remains afterward? The intervention must change available actions in an explicitly modeled way. It must not secretly measure expenditures, assign competing types different technologies within one world, or claim that cash cost captures every utility cost.

## Smallest precise model

Keep the known pure continuation: strict renewal after D, strict decline after N. The actor knows a stable cash delivery cost `c` and stable value `v>=0`; the analyst knows `0<a<=c<=b`. Specify budgets `B>=0`, announced returns, and chosen actions as observed. Actual delivery expenditure and realized net cash remain unobserved.

N is always feasible. D requires **B>=c before delivery**. There is no borrowing against the later return, outside credit, or divisible partial delivery. Conditional on feasibility, the utility difference is `r-c+v`, with fixed linear material normalization and unchanged output meaning.

For a calibration observation choose a known return **R>b**. Prove that delivery is strictly preferred whenever feasible, so D occurs exactly when `B>=c`, and N exactly when `B<c`. Equality of budget and cost makes D feasible; it does not create a utility tie here.

Use matched one-shot contexts or explicitly reset available liquidity between observations. A previous renewal payment must not silently finance the next trial. Explain the maintained stability and absence of wealth effects; changing budgets does not establish those assumptions empirically.

## Mathematical deliverables

1. Retain one common cost across every calibration observation. Derive the sharp cost set

   `C_B=[a,b] intersect (max B_N, min B_D]`,

   using negative infinity when no N occurs and positive infinity when no D occurs. Infinity is a bound marker, never an included point. Preserve the strict lower endpoint. If the prior lower bound dominates, it remains closed; if an N budget equals that bound, exclude it. Handle empty records, redundant probes, contradictions, exact priors, prior truncation, singleton exceptions, and missing action categories.

2. Follow calibration with return probes whose budgets cover every surviving cost. Retain the joint constraints `c in C_B`, `v>=0`, and `L<=c-v<=U`, where L and U come only from the appropriately funded choice comparisons. Derive sharp projections, sections, and witnesses with correct open endpoints. Do not form a Cartesian product of marginal intervals or silently close the cost set.

3. Distinguish finite probes from complete threshold knowledge. Finite binary observations generally leave an interval, even with exact arithmetic. State exceptional boundary identification explicitly. A small optional bisection demonstration may report query count and interval width; do not build a design optimizer or treat queries as free measurement.

4. Work through CP-ID02's equivalent worlds `(c,v)=(1/4,0)` and `(1,3/4)`. At `B=1/2`, `R=5/4`, the first delivers and the second cannot. Explain why this splits those candidate worlds without showing that a high-return budget probe alone identifies v. Combine the two possible cost updates with funded D at `3/10` and N at `1/5`. Check every endpoint by hand.

5. Revisit guaranteed separation of `v=0` and `v=3/4` after calibration. Half-open cost bounds may change whether an extreme separating return is included. Derive the answer instead of copying CP-ID02's closed-band window.

Report failed proof attempts and counterexamples that change the proposed result.

## Strongest objection: cash versus noncash cost

Analyze this extension explicitly: upfront cash requirement `k in[a,b]`, stable noncash disutility `d>=0`, feasibility `B>=k`, and utility difference `r-k-d+v`.

Even known k does not generally separate d from v. Prove that shifting d and v equally, while both remain admissible, preserves every feasible action comparison under arbitrary budget and return interventions. Give a concrete pair, such as known `k=1/2` with `(d,v)=(0,0)` and `(3/4,3/4)`, and explain its observational equivalence.

If d is unbounded, no finite favorable return guarantees delivery whenever funded across all candidate worlds. Construct the counterexample. With an independently justified bound `0<=d<=d_max`, test the sufficient strict calibration condition **R>b+d_max**, including its equality failure. Budget probes can then identify cash requirements but do not generally remove d/value ambiguity. State which additional measurement or assumption would address that ambiguity and what new justification it requires.

## Protocol and bounded computation

Commit a short analysis protocol before the new sweep. Record assumptions, primary outcomes, workload bounds, controls, and intended interpretation. Date substantive later amendments honestly.

A suggested modest design uses four prior bands `[1/4,1/4]`, `[1/4,1/2]`, `[1/4,1]`, `[1/2,1]`; calibration return `5/4`; budgets `{0,1/4,1/2,3/4,1}`; and all ordered calibration records of length zero through two over budget/action pairs: **444 cases**. Combine each with five declared funded-return records: empty, D at `3/10`, N at `1/5`, both in that order, and the reversal D at `1/5`, N at `3/10`: **2,220 joint cases**. These are proposed workload counts, not classification targets.

Include dedicated failures at `R=b`, where funded N can arise from a tie, and `R<b`, where funded N can be voluntarily optimal. Add borrowing, wealth-effect, and unreset-liquidity counterexamples. Outside the strict calibration regime, N means unaffordability **or** weak preference for restraint; do not apply the calibrated cost inversion.

Use exact rationals and explicit endpoint flags, bounded inputs, deterministic tables, source/configuration/artifact hashes, fresh-output guards, and one readable joint-set figure. Preserve earlier artifacts and avoid unnecessary dependencies. Reuse interval code only where its domain and endpoint semantics fit.

Implement a separate affordability engine, runner, configuration, oracle, and tests, following existing naming conventions; save outputs under `examples/affordability-identification/`. Retain the original prior, budget observations, funded-return observations, and any contradiction in the joint representation. CP-ID02's closed `CostBand` cannot silently represent a newly open lower bound. Provide a standalone reproduction command and preserve existing public behavior.

## Independent checks, formal scope, and literature

Build an independent oracle from literal terminal utilities and the feasible menu. Its expectations must not call production inversions, projections, or feasibility helpers. Include cost boundaries at budgets and utility equalities, every boundary and relevant open cell, and all unbounded tails. Explain why the partition covers the continuous parameter domain. Strict inequalities require endpoint tests; an arbitrary rational grid is insufficient.

Verify serialized rows, witnesses, replay, provenance, resource limits, and failures before writes. Inspect existing Lean declarations before adding useful affordability or invariance results. Run the actual compiler and axiom audit. No proof holes, extra axioms, or unsupported Python-refinement claim. Integer-scaled results do not supply density or arbitrary rational/real parameter theorems.

Search primary literature on revealed preference with changing feasible sets, liquidity constraints, inverse optimization, and reward ambiguity. Compare the closest result and report search limits. A new worked application or implementation does not establish theorem novelty.

Acceptance requires exact agreement on every declared case, validated endpoint inclusion and witnesses, explicit failure controls, and the noncash-cost counterexample. Revise any claim that fails these checks. If a desired proof cannot be formalized, preserve the handwritten argument with an accurate scope label and identify the specific remaining gap.

## Completion and publication

Explain the mechanism, a fraction-based example, actual evidence, strongest objection, and remaining limitations. Keep observed behavior, intrinsic motivation, cash access, resource outcomes, and competitive survival distinct. This choice-inference model contains no long-run selection theorem.

Fetch remote state before integrating shared files. Run meaningful affected tests and all required project checks, publish the verified separate branch and reviewable pull request, and inspect CI for the exact published revision. Update the parallel-track index while preserving the primary continuation and old CP-ID01 branch/PR boundary.

Write a detailed next-step prompt reflecting what actually remains unresolved. The final response must include the complete new continuation prompt, research and PR links, reproducible commands, and actual test/compiler/check results. If blocked, preserve a recoverable checkpoint, complete useful independent work, and identify the specific blocker without repeatedly requesting already-granted authorization.
