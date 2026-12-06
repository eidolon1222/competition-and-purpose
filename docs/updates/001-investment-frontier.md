# Research increment 001: exact investment choices

**Date:** 6 December 2026. **Version:** 0.2.0. **Question:** what does recurring purpose expenditure cost when investment decisions are actually optimized?

## What changed

The initial selection model uses assigned growth factors. This increment adds a separate, exact finite allocation model in which research choices determine the capability and resource path. It preserves the selection baseline rather than changing the meaning of its parameters.

The new command is:

~~~bash
python -m competition_purpose invest --config configs/investment_frontier.json --output results/investment
~~~

The [protocol](../investment-model.md) was committed locally before the first main-grid run. It is a versioned computational protocol, not an external preregistration. The later clarification of the uncapped-cost premise is recorded in its amendment log.

## The result, with its precise scope

For a fixed recurring goal floor q and terminal capability target kappa, the model computes the maximum feasible terminal resources V(q, kappa). Its opportunity cost is V(0, kappa) - V(q, kappa). Goal spending must occur in every period.

The full configuration covers five worlds, four horizons, and five spending floors: 100 points. Of these, 56 can meet their goal requirement and 44 cannot. Requiring the same terminal capability as the resource reference leaves 53 feasible points. These are deterministic cases, not observations supporting statistical significance.

At T = 8 and q = 1:

| World | Reference resources | Resources with the goal | Opportunity cost | Shared terminal capability |
| --- | ---: | ---: | ---: | ---: |
| Productive research, unlimited storage | 54 | 46 | 8 | 8 |
| Fixed capability and storage ceilings | 4 | 4 | 0 | 1 |
| Capability ceiling, unlimited storage | 12 | 4 | 8 | 1 |
| Storage opens after round 3 | 9 | 4 | 5 | 1 |
| No operating surplus | 4 | Infeasible | Undefined | — |

The productive-research case with q = 2 preserves capability 8 and costs 16 resources. With q = 3, goal spending remains physically feasible, but terminal capability is only 2; no path meets reference capability 8. Reporting only that goal spending “survives” would conceal this sacrifice.

## Why the zero-cost result occurs

In the fixed-bottleneck world, storage holds 4 and the net operating surplus is 1 per round. Without purpose expenditure, the extra unit is discarded. Spending that unit instead leaves the same stored resources.

Capability is already at its cap of 1 in this world, so no additional research is available. The zero-cost result therefore depends on a strong imposed restriction on productive uses. It is a tie caused by forced disposal, not a competitive victory or survival despite a positive net sacrifice.

Once storage is unlimited, retained resources can accumulate and each goal unit has an opportunity cost. If the ceiling disappears after three rounds, the first three goal units replace discarded surplus while the last five reduce retained resources.

## What was verified

- **Python:** all 39 tests passed, including 17 new investment tests.
- **Independent exact check:** a separate brute-force oracle covers 72 tiny cases, independently enumerating g >= q and research choices. It compares terminal Pareto outcomes and tested capability-floor optima.
- **Complete main grid:** 1,565 transitions considered; 312 witness accounting rows exported.
- **Lean:** 23 total theorem declarations compiled and passed the axiom audit, including seven new investment declarations.
- **Visual:** the SVG was rendered and inspected; infeasibility is explicitly separated from zero cost.
- **Adversarial review:** no core solver/Lean correctness blocker was found. Review identified and corrected the ambiguous phrase “no storage loss” to require unbounded storage for the optimized lower bound.

See the [verification record](../validation.md) and [Research checks workflow](https://github.com/eidolon1222/competition-and-purpose/actions/workflows/research-checks.yml) for local and per-revision hosted evidence.

## What the proof assistant actually checks

The new Lean file checks resource conservation, one-step feasibility/resource dominance, a full uncapped finite-path spending-cost identity, feasibility of its zero-goal comparison, the cumulative floor bound, and the storage-surplus identity.

For an uncapped feasible shared research schedule, removing goal expenditure preserves the research/capability path and increases terminal resources by exactly cumulative spending. Meeting a q floor for T periods therefore costs at least T*q relative to that zero-goal mimic. Applying the result to an optimized constrained path gives a handwritten optimized-value bound.

The Python optimizer, Pareto completeness, optimum existence, and the full capability dynamics are not Lean-verified. They have a handwritten correctness argument and independent finite tests. See [the theorem mapping](../../formal/README.md#investment-extension-exact-theorem-boundary).

## Interpretation for the philosophical project

This addition addresses one narrower question behind H1/H2: whether recurring goal expenditure necessarily consumes resources that could improve the best attainable resource outcome under a given environment.

It shows a sharp distinction between physical expenditure and opportunity cost. It does not implement terminal preferences, an actual cognitive agent, selection, a best response against another agent, invasion, or institutions. It does not demonstrate empirical welfare or originality of the mathematical methods.

The unconditional claim “any positive goal spending must reduce terminal resources in every environment” fails inside the fixed-bottleneck construction. The stronger claim about unrestricted competitive environments is untouched because the construction restricts investment opportunities.

## The recommended next task

Let every policy buy additional storage at an explicit price and with a one-round delivery delay. This tests whether a competent planner can remove the condition responsible for the tie. Keep the existing worlds as controls.

The complete next task is [continuation prompt 001](../../prompts/001-removable-storage.md). The [research agenda](../research-agenda.md) places it before proportional goals, uncertain constraints, and an interacting commitment game.

## Artifact map

- [Configuration](../../configs/investment_frontier.json)
- [Exact solver](../../competition_purpose/investment.py)
- [Independent tests](../../tests/test_investment.py)
- [Summary and provenance](../../examples/investment/summary.json)
- [Complete frontier table](../../examples/investment/frontier.csv)
- [Executable witnesses](../../examples/investment/witnesses.csv)
- [Figure](../../examples/investment/frontier.svg)
