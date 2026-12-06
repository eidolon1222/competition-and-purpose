"""Exact finite allocation frontiers under a recurring spending requirement.

This is a deterministic planning model, not an interacting population or game.
Capability is an integer productive state. A separate stipulated task battery
is reported by the artifact runner; neither quantity measures actual cognition.

The requested constraint is g[t] >= q. The solver uses g[t] = q without loss
for terminal resource/capability outcomes: replacing larger goal expenditures
by q leaves the research sequence feasible and weakly increases resources at
every step. Income depends on capability, not wealth; clipping at a common
storage cap is monotone. This reduction would need rechecking if those rules
changed or if total goal output became an additional optimization objective.
"""

from __future__ import annotations

from dataclasses import dataclass
from typing import Iterable

MAX_HORIZON = 32
MAX_INPUT_INTEGER = 1_000_000
MAX_STATES = 100_000
MAX_TRANSITIONS = 1_000_000


def natural(value: object, name: str, *, positive: bool = False, bounded: bool = False) -> int:
    minimum = 1 if positive else 0
    if type(value) is not int or value < minimum:
        qualifier = "positive" if positive else "nonnegative"
        raise ValueError(f"{name} must be a {qualifier} integer (not a boolean)")
    if bounded and value > MAX_INPUT_INTEGER:
        raise ValueError(f"{name} exceeds the input limit of {MAX_INPUT_INTEGER}")
    return value


@dataclass(frozen=True)
class InvestmentWorld:
    name: str
    initial_resources: int
    initial_capability: int
    base_income: int
    income_per_capability: int
    maintenance: int
    research_cost: int
    research_limit: int
    capability_caps: tuple[int, ...]
    storage_caps: tuple[int | None, ...]
    note: str = ""

    def __post_init__(self) -> None:
        if not isinstance(self.name, str) or not self.name or not all(c.isalnum() or c in "_-" for c in self.name):
            raise ValueError("world name must contain only letters, numbers, _ or -")
        if not isinstance(self.note, str):
            raise ValueError("world note must be a string")
        for field in ("initial_resources", "initial_capability", "base_income", "income_per_capability", "maintenance", "research_cost", "research_limit"):
            natural(getattr(self, field), field, positive=field == "research_cost", bounded=True)
        if not isinstance(self.capability_caps, (list, tuple)) or not isinstance(self.storage_caps, (list, tuple)):
            raise ValueError("capability_caps and storage_caps must be arrays")
        if not 1 <= len(self.capability_caps) <= MAX_HORIZON or len(self.storage_caps) != len(self.capability_caps):
            raise ValueError(f"capability/storage schedules must have matching lengths from 1 to {MAX_HORIZON}")
        capability_caps = tuple(self.capability_caps)
        storage_caps = tuple(self.storage_caps)
        previous_capability = self.initial_capability
        for cap in capability_caps:
            natural(cap, "capability cap", bounded=True)
            if cap < previous_capability:
                raise ValueError("capability caps must be nondecreasing and at least initial capability")
            previous_capability = cap
        previous_storage = storage_caps[0]
        for index, cap in enumerate(storage_caps):
            if cap is not None:
                natural(cap, "storage cap", bounded=True)
            if index and (previous_storage is None and cap is not None or previous_storage is not None and cap is not None and cap < previous_storage):
                raise ValueError("storage caps must be nondecreasing; null means permanently unlimited storage")
            previous_storage = cap
        if storage_caps[0] is not None and self.initial_resources > storage_caps[0]:
            raise ValueError("initial resources exceed the first storage cap")
        object.__setattr__(self, "capability_caps", capability_caps)
        object.__setattr__(self, "storage_caps", storage_caps)


@dataclass(frozen=True)
class InvestmentStep:
    round: int
    resources_before: int
    capability_before: int
    income: int
    maintenance: int
    research_units: int
    research_spending: int
    goal_spending: int
    discarded: int
    resources_after: int
    capability_after: int


def transition(world: InvestmentWorld, round_index: int, resources: int, capability: int, research_units: int, goal_spending: int) -> InvestmentStep:
    """Apply one feasible action; reject unaffordable subtraction explicitly."""
    for value, name in ((round_index, "round_index"), (resources, "resources"), (capability, "capability"), (research_units, "research_units"), (goal_spending, "goal_spending")):
        natural(value, name)
    if round_index >= len(world.capability_caps):
        raise ValueError("round_index exceeds the configured schedule")
    if research_units > world.research_limit or capability + research_units > world.capability_caps[round_index]:
        raise ValueError("research action exceeds its rate or capability limit")
    income = world.base_income + world.income_per_capability * capability
    research_spending = world.research_cost * research_units
    costs = world.maintenance + research_spending + goal_spending
    if costs > resources + income:
        raise ValueError("maintenance, research, and goal spending exceed available resources")
    remaining = resources + income - costs
    cap = world.storage_caps[round_index]
    resources_after = remaining if cap is None else min(cap, remaining)
    return InvestmentStep(
        round=round_index + 1,
        resources_before=resources,
        capability_before=capability,
        income=income,
        maintenance=world.maintenance,
        research_units=research_units,
        research_spending=research_spending,
        goal_spending=goal_spending,
        discarded=remaining - resources_after,
        resources_after=resources_after,
        capability_after=capability + research_units,
    )


@dataclass(frozen=True)
class TerminalOutcome:
    resources: int
    capability: int
    research_actions: tuple[int, ...]


def best_outcome(outcomes: Iterable[TerminalOutcome], capability_floor: int = 0) -> TerminalOutcome | None:
    """Maximize resources, then capability, then choose the least action tuple."""
    natural(capability_floor, "capability_floor")
    eligible = (outcome for outcome in outcomes if outcome.capability >= capability_floor)
    return min(eligible, key=lambda x: (-x.resources, -x.capability, x.research_actions), default=None)


def pareto_outcomes(outcomes: Iterable[TerminalOutcome]) -> tuple[TerminalOutcome, ...]:
    """Return every nondominated (resources, capability) endpoint exactly."""
    ordered = sorted(outcomes, key=lambda x: (-x.capability, -x.resources, x.research_actions))
    best_resources = -1
    result = []
    for outcome in ordered:
        if outcome.resources > best_resources:
            result.append(outcome)
            best_resources = outcome.resources
    return tuple(sorted(result, key=lambda x: (x.capability, x.resources)))


@dataclass(frozen=True)
class AllocationSolution:
    horizon: int
    goal_floor: int
    terminal_outcomes: tuple[TerminalOutcome, ...]
    states_per_round: tuple[int, ...]
    transitions_considered: int

    @property
    def feasible(self) -> bool:
        return bool(self.terminal_outcomes)

    @property
    def pareto_frontier(self) -> tuple[TerminalOutcome, ...]:
        return pareto_outcomes(self.terminal_outcomes)

    def best(self, capability_floor: int = 0) -> TerminalOutcome | None:
        return best_outcome(self.terminal_outcomes, capability_floor)


def solve_allocation(world: InvestmentWorld, horizon: int, goal_floor: int, *, max_states: int = MAX_STATES, max_transitions: int = MAX_TRANSITIONS) -> AllocationSolution:
    """Exact state merging, with no beam search or approximate policy pruning.

    At each time, identical (resources, capability) states have identical future
    options. Keep their lexicographically least research sequence as a witness.
    All endpoints for the g=q reduction are retained, including dominated ones.
    Work-budget exhaustion raises ValueError; no approximate answer is returned.
    """
    natural(horizon, "horizon", positive=True)
    natural(goal_floor, "goal_floor", bounded=True)
    natural(max_states, "max_states", positive=True)
    natural(max_transitions, "max_transitions", positive=True)
    if horizon > len(world.capability_caps):
        raise ValueError("horizon exceeds the configured schedules")
    states: dict[tuple[int, int], tuple[int, ...]] = {(world.initial_resources, world.initial_capability): ()}
    counts = [1]
    transitions_considered = 0
    for round_index in range(horizon):
        next_states: dict[tuple[int, int], tuple[int, ...]] = {}
        for (resources, capability), actions in sorted(states.items()):
            budget = resources + world.base_income + world.income_per_capability * capability - world.maintenance - goal_floor
            if budget < 0:
                continue
            maximum_research = min(world.research_limit, world.capability_caps[round_index] - capability, budget // world.research_cost)
            if transitions_considered + maximum_research + 1 > max_transitions:
                raise ValueError(f"exact allocation transition budget exceeded ({max_transitions}); reduce the configuration")
            for research_units in range(maximum_research + 1):
                transitions_considered += 1
                step = transition(world, round_index, resources, capability, research_units, goal_floor)
                state = (step.resources_after, step.capability_after)
                sequence = actions + (research_units,)
                previous = next_states.get(state)
                if previous is None or sequence < previous:
                    next_states[state] = sequence
                if len(next_states) > max_states:
                    raise ValueError(f"exact allocation state budget exceeded ({max_states}); reduce the configuration")
        states = next_states
        counts.append(len(states))
        if not states:
            counts.extend([0] * (horizon - round_index - 1))
            break
    outcomes = tuple(TerminalOutcome(resources=r, capability=k, research_actions=actions) for (r, k), actions in sorted(states.items()))
    return AllocationSolution(horizon, goal_floor, outcomes, tuple(counts), transitions_considered)


def replay(world: InvestmentWorld, research_actions: Iterable[int], goal_floor: int) -> tuple[InvestmentStep, ...]:
    """Reconstruct all period accounting from an exported research witness."""
    natural(goal_floor, "goal_floor", bounded=True)
    actions = tuple(research_actions)
    if not 1 <= len(actions) <= len(world.capability_caps):
        raise ValueError("witness length must be positive and fit the configured schedules")
    resources, capability = world.initial_resources, world.initial_capability
    result = []
    for round_index, research_units in enumerate(actions):
        step = transition(world, round_index, resources, capability, research_units, goal_floor)
        result.append(step)
        resources, capability = step.resources_after, step.capability_after
    return tuple(result)
