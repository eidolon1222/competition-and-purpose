# Exact investment frontier: protocol 001

**Status at specification:** written before execution of the main configuration grid on 6 December 2026. This is a versioned computational protocol, not an external preregistration or an empirical study. Later exploratory changes must be identified separately.

**Question:** What is the minimum terminal-resource opportunity cost of guaranteeing recurring expenditure on another purpose, when the reference planner can choose its own investments under the same physical rules?

**Claim addressed:** a finite allocation subproblem relevant to H1/H2 in the [research protocol](research-protocol.md). This addition does not test population selection, strategic interaction, invasion, goal modification, or general intelligence.

## 1. Why this is the next experiment

The initial baseline stipulates a growth cost and a compensating benefit. This model replaces that accounting shortcut with actual resource budgets, research choices, maintenance, storage, and an exact finite optimization. No bonus is attached to a preferred goal label.

The useful result is a boundary between positive opportunity cost, a zero-cost tie, and infeasibility. A constrained resource planner cannot outperform an unconstrained optimizer of the same criterion: the unconstrained optimizer already has all the constrained planner's options.

## 2. State, timing, and actions

Time is t = 0, ..., T - 1. Resources r and capability k are nonnegative integers. All planners know the entire environment schedule.

At the start of a round, income is y = base_income + income_per_capability × k. The planner pays maintenance m, buys n research units at unit price c > 0, and spends g units on the external purpose. Feasibility is checked before subtraction:

~~~text
m + c*n + g <= r + y
0 <= n <= research_limit
k + n <= capability_cap[t]
~~~

Income uses current capability. Research improves the next round's capability:

~~~text
k_next = k + n
leftover = r + y - m - c*n - g
r_next = min(storage_cap[t], leftover)   # or leftover if storage is unbounded
discarded = leftover - r_next
~~~

No borrowing, depreciation, productive goal benefit, stochastic shock, or endogenous capacity expansion is included. The fixed limits are model assumptions. The storage-opening schedule is known to every planner.

The accounting identity is:

~~~text
r + y = maintenance + research_spending + goal_spending + discarded + r_next
~~~

A path that cannot pay the required maintenance and spending is infeasible. Infeasibility must not be encoded as zero resources.

## 3. What capability and purpose mean here

Capability k is an abstract productive state. The toy task battery contains task difficulties 1 through task_count; capability k passes exactly those tasks with difficulty at most k. Report min(k, task_count) and task_count separately. These stipulated threshold tasks provide a fixed score independent of the resource outcome; they are not an empirical cognitive benchmark or an implementation of intelligence.

Goal spending g is a resource expenditure. The model contains no welfare-production function, so spending is not a measured benefit to people or a demonstrated achievement of a real ethical goal.

A recurrent floor q requires g >= q in every round. This rules out counting a large final-period donation as sustained purpose expression. It remains a strong, explicitly chosen outcome constraint, not an inferred terminal utility function.

## 4. The optimization target

For a fixed terminal capability floor kappa, define:

~~~text
V(q, kappa) = maximum terminal resources
             among feasible deterministic paths
             with goal_spending[t] >= q in every round
             and terminal_capability >= kappa.
C(q, kappa) = V(0, kappa) - V(q, kappa).
~~~

The same kappa is used in each comparison. If no qualifying path exists, V and C are undefined and must be reported as infeasible.

For each world/horizon, select the q = 0 resource reference by:

1. Highest terminal resources.
2. Highest terminal capability among ties.
3. Lowest total goal expenditure among remaining ties.
4. Lexicographically smallest research-action sequence.

Set kappa to that reference's terminal capability. For every q, report both the best resource endpoint without the additional capability floor and the best resource endpoint meeting kappa. This exposes cases where resources can be retained only by sacrificing capability.

Also retain the nondominated resource/capability endpoints for each q. An endpoint is dominated when another has at least as many resources and at least as much capability, with one strict improvement. Do not mix or convexify deterministic paths and present expected goal delivery as an every-round guarantee.

### Why the solver may fix g = q

Under these dynamics, income depends on k and time, and having more resources never removes an action. For any feasible path with g >= q, keep the same research schedule and reduce its spending to q each period. By induction, capability stays identical and resources stay weakly higher, even with common storage clipping.

Therefore g = q suffices to attain the best terminal resource/capability outcomes. This reduction would need a new proof if spending produced benefits, altered relationships, or entered a cumulative-goal objective. The solver is not enumerating every possible larger-spending path.

### Exactness and terminal valuation

Merge only states that have the same information relevant to future transitions, and retain an executable witness. Any stronger pruning rule requires an explicit argument and an independent exhaustive check.

Capability has no terminal resale value in the resource criterion. Last-round research may be selected to meet the capability floor or break a resource tie. Display capability separately and test several horizons rather than hiding this endpoint convention.

## 5. Fixed main grid

Use horizons 2, 4, 6, and 8; recurrent goal floors 0, 1, 2, 3, and 4; and task_count = 12. This produces 100 world/horizon/floor combinations, including infeasible ones.

Common parameters: initial resources 4; initial capability 1; base income 0; income per capability 2; maintenance 1; research unit cost 2; research limit 1 per round.

| World | Capability cap | Storage | Purpose of comparison |
| --- | --- | --- | --- |
| open_accumulation | 9 throughout | Unbounded | Productive research with no storage loss. The capability cap does not block a feasible research sequence within the longest tested horizon. |
| fixed_bottleneck | 1 throughout | 4 throughout | Test whether otherwise discarded resources can finance recurring purpose expenditure. |
| storage_open | 1 throughout | Unbounded | Remove storage clipping while retaining the same productive-capacity ceiling. |
| storage_opens_midway | 1 throughout | 4 in rounds 1–3; unbounded afterward | Test a known interior removal of the storage bottleneck. Short horizons may end before it opens. |
| no_surplus | 1 throughout | 4 throughout | Raise maintenance to 2; test whether continued spending remains feasible without operating surplus. |

Use the prefix of each schedule corresponding to T. Report the full grid; do not remove unfavorable or infeasible cases.

## 6. Analytical expectations, before grid execution

These are mathematical expectations for testing, not observations.

- Feasible value functions cannot improve when a recurring goal requirement is tightened at a fixed capability floor.
- With unbounded storage, a zero-goal path can mimic a goal-spending research schedule and retain the cumulative goal spending. Hence C(q, kappa) >= T*q whenever the constrained problem is feasible. Observing no discard on only the goal-spending path is insufficient: its zero-goal comparison could still hit a finite cap.
- If the required spending in each round is covered by resources that would otherwise be discarded, it may leave the resource and capability path unchanged. Such a tie uses surplus that has zero opportunity cost in the model.
- Removing storage clipping can restore a positive opportunity cost.
- Positive recurring expenditure can become infeasible even when q = 0 remains feasible.
- A zero-cost tie cannot establish survival despite a net competitive sacrifice, because the measured sacrifice is zero.

## 7. Verification and required outputs

Use a Python standard-library implementation with integer arithmetic. Check it against a separate brute-force oracle on tiny instances. The oracle must independently enumerate research and g >= q choices and must not call the production transition or action-generation functions.

Check conservation, affordability, state limits, deterministic ties, infeasibility, the uncapped lower bound, a storage-surplus tie, and a known storage opening. Do not use a bounded or interrupted search as evidence of exactness.

Save the complete configuration, summary JSON, frontier CSV, witness CSV, and an SVG plot. Include configuration/source hashes, model identity, and Git provenance. The main-grid run is a deterministic calculation, not a statistical sample. Do not assign p-values to grid size.

The Lean extension checks stated arithmetic and pathwise implications. A successful Lean build does not verify the entire Python optimizer, every configuration, or the source-to-model interpretation. Record the precise boundary in the [formal package](../formal/README.md).

## 8. Strongest objection and next task

The strongest objection to a favorable bottleneck case is that a competent resource optimizer may buy storage, expand research capacity, trade, or find another investment. The current model prohibits these actions for everyone.

The next experiment should make at least one such constraint removable at a stated price and delay, available equally to every policy. A result deserves greater attention if its interpretation survives that change. Even then, interaction and competitive survival remain separate research stages.

## 9. Method and novelty

Multiobjective sequential decision problems and exact Pareto methods are established research areas. See [Roijers et al. (2013)](https://roijers.info/pub/roijers13a.pdf) and [Li, Ju, and Shroff (2025)](https://proceedings.iclr.cc/paper_files/paper/2025/hash/f8290ccc2905538be1a7f7914ccef629-Abstract-Conference.html).

The immediate contribution is a transparent operationalization, exact comparison, witness record, and adversarial interpretation of this philosophical question. No methods novelty or original theorem is claimed.

## 10. Amendment log

After the first main-grid calculation, independent review narrowed the phrase "no storage loss" in section 6 to "unbounded storage." This makes the condition cover both comparison paths rather than only an observed goal-spending path. The grid, implementation, and intended uncapped proposition were unchanged. This wording correction is recorded as a post-run clarification.
