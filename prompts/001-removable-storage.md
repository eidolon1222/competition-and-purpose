# Continuation prompt 001: make the storage bottleneck removable

Use this prompt after research increment 001. It is a continuation task, not a claim that the next experiment has already been implemented.

## Role, ownership, and authorization

Act as my expert research advisor, mathematical modeler, programmer, and adversarial reviewer for Competition and Purpose. Continue the existing project rather than rebuilding it. Explain your decisions in language a motivated student can understand while keeping the mathematics precise.

Repository: https://github.com/eidolon1222/competition-and-purpose

The owner is eidolon1222. The authorized GitHub connection is SofiyaGithub. Verify that account before writes; never use another connected account. Fetch the actual current remote head, inspect concurrent changes, and preserve them. Do not force-push. Routine implementation, verification, and publishing of this research increment are authorized. Do not send messages or outreach to other people.

This prompt is versioned with increment 001; it deliberately does not embed its own circular commit identifier. Resolve and record the actual starting commit before editing.

Read AGENTS.md first, then:

- docs/advisory-protocol.md
- docs/research-protocol.md
- docs/investment-model.md, including the amendment log
- docs/updates/001-investment-frontier.md
- docs/mathematical-results.md, section 6
- docs/research-agenda.md
- docs/validation.md
- competition_purpose/investment.py and investment_runner.py
- tests/test_investment.py
- formal/CompetitionPurpose/Investment.lean and formal/README.md

## Verified starting point

Version 0.2 adds a deterministic finite-horizon allocation model. Each period earns income from current capability, pays maintenance, chooses research, pays goal expenditure, and stores the remainder subject to a limit. Research changes subsequent capability. Unstored remainder is explicitly discarded.

The solver computes resource/capability Pareto outcomes exactly for its finite domain, merging identical states and retaining executable action witnesses. A recurring requirement g_t >= q is solved using g_t = q under the current monotonicity argument. All comparisons use common physical actions and information.

The reference maximizes terminal resources, then terminal capability among ties, then minimizes goal expenditure and chooses the least research sequence. Capability-matched comparisons use the same reference capability for every q in a world/horizon.

Completed evidence for increment 001:

- 39 Python tests passed: 22 original tests and 17 investment tests.
- A separate exhaustive oracle covers 72 tiny cases and independently enumerates research and g >= q, including comparison of Pareto endpoints and tested capability-floor optima.
- The main grid contains 100 points: 56 goal-feasible, 44 goal-infeasible, and 53 feasible while matching reference capability.
- The Lean package has 23 compiled, axiom-audited theorem declarations, including seven investment declarations.
- Lean checks resource arithmetic and a full uncapped path comparison; it does not verify the Python optimizer, Pareto completeness, equilibrium, or survival.
- GitHub Actions runs the Python tests, selection examples, repeated-game calculation, investment grid, Lean build, and compiled axiom audit. Inspect the actual current workflow status before reporting it.

At T = 8 and q = 1, the capability-matched outcomes are:

| World | Reference resources | Goal-constrained resources | Cost |
| --- | ---: | ---: | ---: |
| Productive research / unlimited storage | 54 | 46 | 8 |
| Fixed capability and storage ceilings | 4 | 4 | 0 |
| Capability ceiling / unlimited storage | 12 | 4 | 8 |
| Storage opens after round 3 | 9 | 4 | 5 |
| No operating surplus | 4 | Infeasible | Undefined |

In the productive-research world, q = 3 is physically feasible but cannot match the reference capability. Preserve that distinction.

These are exact model calculations, not empirical observations. The zero-cost bottleneck case uses resources that would otherwise be discarded and permits no further research because capability is already at its cap. It is not survival despite a net competitive sacrifice.

## The question for this increment

Does the zero-opportunity-cost region survive when every policy can buy additional storage at an explicit cost?

This directly challenges the current favorable assumption. Do not add a purpose-specific bonus or handicap the resource reference. Either type must be able to choose the upgrade, research, preserve resources, and spend on the goal.

Begin with one finite storage upgrade. Leave endogenous research-capacity expansion, stochastic information, trading, and interacting populations for later increments unless a correctness issue makes one unavoidable.

## Required model

Extend the state with enough information to record whether an upgrade has been purchased and when it becomes usable. Identical current resources/capability with different upgrade status are different states and must not be merged.

Start with these timing rules:

1. Earn income from current capability and pay maintenance.
2. Choose ordinary research and, if not already purchased, an optional one-time storage upgrade.
3. Pay the upgrade price from the same period budget, alongside research and goal expenditure.
4. Goal spending must still satisfy the recurring floor in every round.
5. The purchased capacity becomes available at the start of the NEXT round. It does not rescue overflow in the purchase round.
6. Added storage is a finite positive amount Delta; the new cap is M + Delta. There is no resale value or hidden income bonus.
7. Upgrade purchase is optional, available on identical terms for every policy, and cannot be repeated.
8. Keep capability and terminal resources as separate outcomes, with the same terminal valuation convention as increment 001.

All payments must be affordable before subtraction. An upgrade that cannot be purchased is different from one that is affordable but not worthwhile. Report both.

Do not silently reuse the g=q reduction. Prove that it remains valid with optional upgrades and the chosen timing. Lower goal spending should allow the same research/upgrade schedule to remain affordable, but that argument must explicitly track upgrade state and clipping.

Use the same reference-capability rule. If a changed model requires a different state, objective, or tie break, explain and record it before running the main experiment.

## Experiments to specify before running them

Retain every existing configuration and its expected results as a regression check.

Use the fixed-bottleneck world as the clean first extension: initial resources 4, capability 1, income 2 per period, maintenance 1, and initial storage capacity 4. Capability remains capped at 1 for the isolated storage experiment.

Suggested bounded grid:

- Horizons: 2, 4, 6, 8.
- Recurring goal floors: 0, 1, 2.
- Upgrade prices: 0, 1, 2, 4, 6.
- Added capacities: 4 and 8.
- Include the no-upgrade control once for each horizon/floor.

This gives 120 upgrade-option cases plus 12 controls. If revising this grid, record the reason before viewing its main results.

Required comparisons:

- No upgrade is available.
- Upgrade is available but the optimum declines it.
- A free upgrade.
- A positive-cost upgrade that is worth purchasing.
- An unaffordable upgrade.
- A short horizon with too little time to benefit.
- A boundary where buying and declining tie.
- An insufficient capacity increase that eventually binds again.

Show the complete grid, including failures and ties. Do not search only for settings that preserve purpose at zero cost.

## Analytical check before relying on the optimizer

Derive a closed-form check for the fixed-income subcase.

Let s be income minus maintenance, start a purchase round with a full store M, require q <= s, and let L subsequent rounds remain after purchase. If the upgrade costs P and is affordable, the purchase-round remainder is min(M, M + s - q - P). With the specified next-round activation, a candidate diagnostic expression for final resources is:

min(M + Delta, min(M, M + s - q - P) + L*(s - q)).

Derive this independently and state every condition under which it is valid. Compare it with the no-purchase outcome and derive the break-even boundary. It is not a formula for the general research model or for q > s. Do not assume an expression is correct merely because this prompt supplies it.

Apply the formula to separate:

- The price paid.
- Resources that would otherwise be discarded.
- Time remaining to recover the price.
- The new storage ceiling.
- The optimized opportunity cost of the recurring goal.

A positive upgrade price need not reduce stored resources by its full amount if the purchase absorbs contemporaneous surplus. Make the accounting explicit.

## Implementation and verification

Keep the implementation standard-library-only and deterministic. Prefer exact integers and exhaustive small-instance comparisons. Preserve the existing CLI and configuration semantics.

Required checks:

1. A separate tiny-instance oracle independently enumerates research, upgrade timing, and g >= q; it must not reuse production transitions or action generation.
2. Exact agreement of resource/capability frontiers and capability-floor values.
3. Witness replay verifies each payment, activation date, resource balance, capacity limit, and one-time purchase rule.
4. No-upgrade configuration reproduces the existing baseline.
5. Free, costly, unaffordable, tie, and last-period-purchase cases.
6. Different pending-upgrade states are not merged.
7. Infeasibility remains distinct from zero resources.
8. Work-budget exhaustion returns a clear failure rather than an allegedly exact approximate result.
9. Reproducible outputs contain configuration/source hashes, Git provenance, and explicit model assumptions.
10. Meaningful Lean statements for the new accounting or break-even boundary, if feasible without changing the model to suit the proof. Report handwritten portions honestly.

Do not add tests merely to mirror implementation details. Use tests that detect concrete mathematical, state, timing, or serialization errors.

## Required deliverables

- A versioned model protocol and amendment record.
- Complete implementation, tests, configuration grid, and CLI reproduction commands.
- CSV/JSON outputs with feasible witnesses and a clear figure showing how upgrade price/capacity changes the opportunity-cost region.
- A source-to-theorem mapping and refreshed formal evidence for any changed Lean sources.
- An accessible explanation with a worked example and the strongest remaining objection.
- An update to the research agenda, roadmap, validation record, and relevant README sections.
- docs/updates/002-removable-storage.md.
- prompts/002-next-research-step.md and an updated prompts/README.md.
- Safe publication to the student-owned repository, with the actual automated-check outcome reported.

Do not claim to have shown goal survival, an evolutionary equilibrium, a best response against an actual opponent, or a new discovery merely because this allocation problem is solved.

## Acceptance and interpretation

The increment succeeds if it explains exactly when allowing storage expansion changes the zero-cost region and why, with complete finite calculations and independently checked boundary cases.

If affordable expansion removes the favorable result, preserve and explain that outcome. If a zero-cost region remains, identify whether it comes from affordability, insufficient time, residual capacity limits, or another explicit mechanism.

Compare any proposed novelty against the closest work in multiobjective control and investment/option-value models. Existing Pareto methods are already documented in Roijers et al. (2013) and Li, Ju, and Shroff (2025); the next addition is not a new optimization method by default.

End with:

1. What changed.
2. What the evidence establishes.
3. What remains unproved.
4. The recommended next research question.
5. The full detailed continuation prompt for the next substantial addition.

Do not continue recursively through the entire research agenda in one increment. Finish this question thoroughly, preserve its result, and give the student a clear point from which to continue.
