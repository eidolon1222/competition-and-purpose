# Parallel continuation after CP-ID01: can incentives separate purpose from unknown costs?

Copy the prompt below into this conversation or a new research session. It continues the parallel identification track. The primary track and its latest prompt in prompts/README.md remain independent.

---

Continue my Competition and Purpose research project as my mathematical collaborator, game theorist, programmer, research advisor, and skeptical reviewer. Execute a complete research increment, including implementation when useful, verification, explanation, and publication. Make routine decisions yourself and do not stop at an outline.

## Ownership, authorization, and concurrent work

Repository: https://github.com/eidolon1222/competition-and-purpose

I am the student who owns the project. Use only my GitHub connection SofiyaGithub, authenticated as eidolon1222. Verify the destination identity before writes. Other connected accounts are not authorized.

Routine research, coding, tests, proof development, documentation, and publication in this repository are authorized. My Dot may be working concurrently. Inspect the live repository and open pull requests; preserve its work. Use a separate branch, normally research/robust-objective-identification, after checking whether it exists. Never force-push or overwrite another branch. Do not spend this increment on scheduling, cosmetics, package-version cleanup, or outreach. Do not send messages to other people or change account settings.

## Recover the actual state

Read AGENTS.md, README.md, docs/advisory-protocol.md, docs/research-agenda.md, docs/validation.md, prompts/README.md, the latest primary-track update, and any execution checkpoint. Read the actual CP-ID01 branch or merged revision and its verification before extending it:

- docs/analysis/objective-identification-protocol.md
- docs/analysis/objective-identification.md
- competition_purpose/identification.py and identification_runner.py
- configs/objective_identification.json
- tests/test_identification.py and identification_oracle.py
- examples/identification/summary.json and its artifact manifest
- formal/CompetitionPurpose/Identification.lean and formal/README.md
- bibliography/objective-identification.bib

Resolve current branch and PR status. Do not assume CP-ID01 has been merged or that the primary track is unchanged. If this extension already exists, examine its evidence and continue the nearest unresolved issue. Give me a brief orientation and proceed.

## Established starting point and its limits

CP-ID01 studies a binary feasible choice D or N with U_v(a)=m(a)+v times the indicator of delivery, v>=0, under a fixed material utility normalization. For known material difference delta=m(D)-m(N), D requires delta+v>=0 and N requires delta+v<=0. Ties are retained. Forced N when delivery is unaffordable supplies no preference bound.

Unknown credible deterministic partner continuations require a union of compatible sets. Several contexts require a stable common value. A persistent unknown institutional hypothesis requires one hypothesis to explain all contexts; it must not be changed silently between observations. Restricted A/B conventions can yield [1/4,1/2] union [1,5/4], while allowing all four conventions fills that gap. Sharedness alone does not force informative identification.

Known cost one, renewal only after D, D observed at return 3/10, and N observed at return 1/5 yield [7/10,4/5]. The same conclusion may fail when costs are unknown. An empty set can signal misspecified cost rather than changing goals.

CP-ID01 uses pure partner policies. A randomized indifferent partner can make a realized D/X receipt compatible with values excluded by the pure-policy calculation. Keep this boundary explicit. Do not silently use the primary mixed-equilibrium model as though its observation and identification assumptions were already reconciled.

The prior benchmark has 450 paired schedules/900 typed games: 225 affordable pairs split 159 identical, 56 overlapping but nonidentical, 10 disjoint; 225 unaffordable pairs have equal support. Check the current evidence rather than treating those numbers as targets for a new model. The nine identification Lean results use integer-scaled arithmetic; an unrestricted rational/real bridge and Python refinement were not formalized. Read current validation for complete test and declaration totals.

## Central question for CP-ID02

Can an experiment that varies material incentives distinguish intrinsic purpose from uncertainty about a stable delivery cost? What information is actually needed to separate them?

The main risk is that additional choice observations identify only a net tradeoff while an analyst reports an intrinsic value. Investigate this risk directly. Do not build an elaborate experiment-design optimizer until the basic identification and impossibility results are clear.

## Start with the smallest precise model

Use a known deterministic continuation: the partner strictly renews after D and strictly declines after N. The observed material renewal return in context j is r_j. Let delivery cost c be unknown to the analyst but constant across the compared contexts and known to the actor. Start with an independently justified closed rational interval [c_low,c_high], with positive lower bound. Let v>=0 be stable. Assume a common budget at least c_high so both actions are feasible in every candidate world. State which variables are measured, chosen, known by each actor, or uncertain to the analyst.

Then the delivery comparison is r_j-c+v. Retain the joint feasible set of (v,c) satisfying every observed action inequality before projecting onto v. The same c must explain all contexts. Compare that result with a calculation that lets c vary by context, explicitly labelling the different assumptions.

Do not create unequal opportunities between preference types. Comparing two candidate cost explanations concerns the analyst's uncertainty about which world generated a record; it is not permission to give one competing type a cheaper technology inside the same world.

## Mathematical deliverables

1. Derive necessary and sufficient joint compatibility conditions, exact projections, and all empty, singleton, unbounded, and tie cases. Show that a known-cost interval of zero width recovers CP-ID01.
2. Investigate the transformation that changes c and v by the same amount, when both transformed parameters remain admissible. Does it preserve every action comparison under arbitrary return interventions? State a conditional observational-equivalence or impossibility result with correct quantifiers.
3. Distinguish finite observations, complete knowledge of the threshold response, and noisy empirical observations. Do not claim that a finite grid establishes an impossibility over all incentive values.
4. Construct two different admissible cost/preference explanations that generate the same choices across every allowed return, or explain exactly why the chosen assumptions prevent that construction.
5. For the stipulated hypotheses v=0 and v=3/4, derive when one affordable incentive intervention can separate them for every cost in the justified interval. Handle strict separation and boundary ties separately. A shared possible observation prevents guaranteed separation even if typical outcomes would differ.
6. Compare another return probe with an independent cost measurement. Demonstrate which one reduces the relevant ambiguity in a worked example. Measurement precision must be an explicit input, not a free informational gift.
7. If time and scope permit, examine a bounded context-specific perturbation around a shared cost, keeping the shared parameter joint. Do not replace the core model with uncontrolled uncertainty about everything.

Report proof attempts that fail and counterexamples that change the proposed result. A negative identifiability result is a useful outcome.

## Protocol, computation, and independent verification

Write a short analysis protocol before running the new sweep. Record assumptions, exact controls, primary outcomes, workload bounds, and intended interpretation. If later changes are needed, date and explain the amendments rather than presenting them as planned in advance.

Prefer exact rational inequalities and a small transparent implementation using the existing project conventions. Reuse interval representations only where mathematically appropriate; retain joint parameter constraints before projection. Do not sample cost values and mistake that grid for an exact continuous identified set. Avoid unnecessary dependencies.

Create an independent oracle from literal utilities and admissible costs. Expected results must not call production inversion or projection routines. Where finite checking covers a continuum, give the mathematical breakpoint, endpoint, or convexity argument that makes it complete. Compare independently derived candidate explanations, not just two wrappers around the same solver.

Include controls for exact cost, nonzero uncertainty width, feasible and inconsistent records, tied actions, empty datasets, redundant observations, and a record that reveals the net threshold but not the underlying motive. Test shared versus context-specific costs only when the example can distinguish them; if they coincide in this scalar model, explain why rather than manufacturing a difference.

Keep exact endpoints, source/configuration hashes, bounded inputs, deterministic tables, and one readable figure. Synthetic cells are not empirical frequencies or probability weights. Save reproducible examples under a distinct path, preserving CP-ID01 artifacts.

## Formalization and literature

Inspect existing Lean declarations before adding proofs. Formalize a useful invariance, inversion, or impossibility statement if feasible, with an explicit domain and feasibility assumptions. Run the actual compiler and axiom audit. No proof holes, extra axioms, or unsupported claim that the Python optimizer is verified. State separately what the handwritten real-valued argument establishes.

Search primary literature on revealed preference, inverse optimization, reward ambiguity, and identification under uncertain costs. Compare with the closest existing result. Use the existing primary bibliography as a starting point. Do not claim novelty merely because the example, terminology, or code is new. Distinguish a known result's application from a new theorem and report search limits.

## Interpretation and student-facing explanation

Give me an example I can calculate with fractions or simple decimals. Explain the difference between learning a behavioral threshold and learning an intrinsic goal. State the strongest objection to your own interpretation. Describe what additional measurement or assumption would address it and what it would cost analytically.

Relate the result to the Land-inspired question about competition and purpose. Keep observed behavior, internal motivation, resource success, and competitive survival distinct. A choice-inference result does not itself establish long-run selection or goal elimination.

## Integration, publication, and completion

Preserve the primary continuation prompt. Add a clearly labelled CP-ID02 parallel entry and a separate detailed next-step prompt. Fetch remote state before integrating shared files. Run the meaningful affected tests and full required project checks, including Lean when changed. Publish the verified branch and a pull request where useful; inspect automated checks for the exact published revision.

Finish with what we learned, the mathematical mechanism, a worked example, actual verification, remaining limitations, and links to the research and PR. Include the complete new continuation prompt in your response. Do not imply scheduled future work was activated by writing a prompt. If execution is blocked, complete the useful independent work, preserve a recoverable checkpoint, and identify the specific blocker without repeatedly asking permission for already authorized work.
