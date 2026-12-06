"""Exact allocation with fixed, available-budget, or net-flow purpose floors."""

from __future__ import annotations

from dataclasses import dataclass
from fractions import Fraction
from typing import Iterable

from .investment import InvestmentWorld, MAX_STATES, MAX_TRANSITIONS, natural
from .storage import StorageOutcome, StorageSolution, StorageStep, Upgrade, _timing, _witness_key, transition


def exact_share(value: int | str | Fraction) -> Fraction:
    if type(value) not in (int, str, Fraction):
        raise ValueError("share must be an exact rational, not a float or boolean")
    try:
        fraction = Fraction(value)
    except (ValueError, ZeroDivisionError) as exc:
        raise ValueError("invalid exact share") from exc
    if not 0 <= fraction <= 1:
        raise ValueError("share must be in [0,1]")
    return fraction


def _ceil_share(fraction: Fraction, amount: int) -> int:
    return -(-(fraction.numerator * amount) // fraction.denominator)


@dataclass(frozen=True)
class PurposeRule:
    kind: str
    amount: int | str | Fraction

    def __post_init__(self):
        if self.kind == "fixed":
            natural(self.amount, "fixed goal floor", bounded=True)
        elif self.kind in ("available_share", "flow_share"):
            object.__setattr__(self, "amount", exact_share(self.amount))
        else:
            raise ValueError("unknown purpose rule")

    def floor(self, available: int, net_flow: int) -> int:
        natural(available, "available budget")
        natural(net_flow, "nonnegative net flow")
        if self.kind == "fixed":
            return self.amount
        return _ceil_share(self.amount, available if self.kind == "available_share" else net_flow)


def budget(resources: int, income: int, maintenance: int) -> tuple[int, int]:
    return resources + income - maintenance, max(0, income - maintenance)


@dataclass(frozen=True)
class PurposeStep:
    payments: StorageStep
    available_budget: int
    net_flow: int
    purpose_floor: int
    share_of_available: Fraction | None
    share_of_flow: Fraction | None


def solve_purpose(world: InvestmentWorld, offer: Upgrade | None, horizon: int, rule: PurposeRule, *,
                  max_states: int = MAX_STATES, max_transitions: int = MAX_TRANSITIONS) -> StorageSolution:
    """Minimum-floor paths preserve every attainable Pareto optimum.

    Compare a feasible arbitrary above-floor path with the same research and
    purchase dates using only the required floors. At the same capability,
    income, upgrade status and round, higher opening resources give higher A.
    For the available rule A - ceil(r*A) = floor((1-r)*A) is nondecreasing;
    for flow/fixed rules their required amount stays the same. Therefore the
    comparison pays the same other costs and clips at the same cap, ending
    each round with at least as much cash and identical capability/upgrade
    status. It does NOT imply lower later dollar floors or minimal total
    purpose spending over all possible witnesses: spending is measured, not
    optimized. All layers merge only identical states and status.
    """
    _timing(world, offer, horizon)
    if not isinstance(rule, PurposeRule):
        raise ValueError("expected exact purpose rule")
    natural(max_states, "max_states", positive=True)
    natural(max_transitions, "max_transitions", positive=True)
    initial = StorageOutcome(world.initial_resources, world.initial_capability, (), None)
    states = {(initial.resources, initial.capability, False): initial}
    affordable_rounds = set()
    layers = [1]
    considered = 0
    for i in range(horizon):
        future: dict[tuple[int, int, bool], StorageOutcome] = {}
        for (r, k, active), witness in states.items():
            a, f = budget(r, world.base_income + world.income_per_capability * k, world.maintenance)
            if a < 0:
                continue
            goal = rule.floor(a, f)
            for buy in ((False, True) if offer is not None and not active else (False,)):
                spare = a - goal - (offer.price if buy else 0)
                if spare < 0:
                    continue
                if buy:
                    affordable_rounds.add(i + 1)
                max_units = min(world.research_limit, world.capability_caps[i] - k, spare // world.research_cost)
                if considered + max_units + 1 > max_transitions:
                    raise ValueError(f"exact purpose transition budget exceeded ({max_transitions})")
                for units in range(max_units + 1):
                    considered += 1
                    step = transition(world, offer, i, r, k, active, units, goal, buy)
                    state = step.resources_after, step.capability_after, step.upgrade_active_next_round
                    candidate = StorageOutcome(*state[:2], witness.research_actions + (units,),
                                               i + 1 if buy else witness.purchase_round)
                    old = future.get(state)
                    if old is None or _witness_key(candidate) < _witness_key(old):
                        future[state] = candidate
                    if len(future) > max_states:
                        raise ValueError(f"exact purpose state budget exceeded ({max_states})")
        states = future
        layers.append(len(states))
    return StorageSolution(tuple(states[key] for key in sorted(states)), tuple(layers),
                           tuple(sorted(affordable_rounds)), considered)


def replay_purpose(world: InvestmentWorld, offer: Upgrade | None, research_actions: Iterable[int],
                   rule: PurposeRule, purchase_round: int | None) -> tuple[PurposeStep, ...]:
    actions = tuple(research_actions)
    _timing(world, offer, len(actions))
    if not isinstance(rule, PurposeRule):
        raise ValueError("expected exact purpose rule")
    if purchase_round is not None:
        natural(purchase_round, "purchase round", positive=True)
        if purchase_round > len(actions):
            raise ValueError("purchase round must be inside witness")
    r, k, active = world.initial_resources, world.initial_capability, False
    result = []
    for i, units in enumerate(actions):
        a, f = budget(r, world.base_income + world.income_per_capability * k, world.maintenance)
        if a < 0:
            raise ValueError("maintenance is unaffordable")
        goal = rule.floor(a, f)
        step = transition(world, offer, i, r, k, active, units, goal, purchase_round == i + 1)
        result.append(PurposeStep(step, a, f, goal, Fraction(goal, a) if a else None,
                                  Fraction(goal, f) if f else None))
        r, k, active = step.resources_after, step.capability_after, step.upgrade_active_next_round
    return tuple(result)
