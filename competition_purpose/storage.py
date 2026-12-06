"""Finite common-action storage expansion, with exact witnesses and no resale."""

from __future__ import annotations

from dataclasses import dataclass
from typing import Iterable

from .investment import InvestmentWorld, MAX_STATES, MAX_TRANSITIONS, natural


@dataclass(frozen=True)
class Upgrade:
    price: int
    added_capacity: int

    def __post_init__(self) -> None:
        natural(self.price, "upgrade price", bounded=True)
        natural(self.added_capacity, "added capacity", positive=True, bounded=True)


@dataclass(frozen=True)
class StorageStep:
    round: int
    resources_before: int
    capability_before: int
    income: int
    maintenance: int
    research_units: int
    research_spending: int
    goal_spending: int
    upgrade_active_at_opening: bool
    upgrade_purchased: bool
    upgrade_spending: int
    upgrade_active_next_round: bool
    storage_cap_used: int | None
    discarded: int
    resources_after: int
    capability_after: int


@dataclass(frozen=True)
class StorageOutcome:
    resources: int
    capability: int
    research_actions: tuple[int, ...]
    purchase_round: int | None


def _witness_key(outcome: StorageOutcome) -> tuple:
    return (outcome.research_actions, outcome.purchase_round is not None, outcome.purchase_round or 0)


def _best_key(outcome: StorageOutcome) -> tuple:
    return (-outcome.resources, -outcome.capability, *_witness_key(outcome))


@dataclass(frozen=True)
class StorageSolution:
    terminal_outcomes: tuple[StorageOutcome, ...]
    states_per_round: tuple[int, ...]
    purchase_feasible_rounds: tuple[int, ...]
    transitions_considered: int

    def best(self, capability_floor: int = 0, *, purchased: bool | None = None) -> StorageOutcome | None:
        natural(capability_floor, "capability floor")
        if purchased is not None and type(purchased) is not bool:
            raise ValueError("purchased filter must be a boolean")
        return min(
            (outcome for outcome in self.terminal_outcomes if outcome.capability >= capability_floor
             and (purchased is None or purchased == (outcome.purchase_round is not None))),
            key=_best_key, default=None,
        )

    @property
    def pareto_frontier(self) -> tuple[StorageOutcome, ...]:
        wealth = -1
        result = []
        for outcome in sorted(self.terminal_outcomes, key=lambda x: (-x.capability, -x.resources, *_witness_key(x))):
            if outcome.resources > wealth:
                result.append(outcome)
                wealth = outcome.resources
        return tuple(sorted(result, key=lambda x: (x.capability, x.resources)))


def _timing(world: InvestmentWorld, upgrade: Upgrade | None, horizon: int) -> None:
    natural(horizon, "horizon", positive=True)
    if horizon > len(world.capability_caps):
        raise ValueError("horizon exceeds the configured schedules")
    if upgrade is not None and (not isinstance(upgrade, Upgrade) or None in world.storage_caps[:horizon]):
        raise ValueError("an upgrade requires finite scheduled storage throughout the horizon")


def transition(world: InvestmentWorld, upgrade: Upgrade | None, round_index: int, resources: int,
               capability: int, active: bool, research_units: int, goal_spending: int,
               purchase: bool) -> StorageStep:
    """An active upgrade is one purchased before this period, never during it."""
    for name, value in (("round_index", round_index), ("resources", resources), ("capability", capability),
                        ("research_units", research_units), ("goal_spending", goal_spending)):
        natural(value, name)
    if round_index >= len(world.capability_caps):
        raise ValueError("round_index exceeds the configured schedule")
    if type(active) is not bool or type(purchase) is not bool:
        raise ValueError("upgrade flags must be booleans")
    if (active or purchase) and (upgrade is None or world.storage_caps[round_index] is None):
        raise ValueError("upgrade not available")
    if purchase and active:
        raise ValueError("upgrade already purchased")
    if research_units > world.research_limit or capability + research_units > world.capability_caps[round_index]:
        raise ValueError("research action exceeds its rate or capability limit")
    income = world.base_income + world.income_per_capability * capability
    research_spending = world.research_cost * research_units
    upgrade_spending = upgrade.price if purchase else 0
    costs = world.maintenance + research_spending + goal_spending + upgrade_spending
    if resources + income < costs:
        raise ValueError("maintenance, research, upgrade and goal spending exceed available resources")
    remainder = resources + income - costs
    base_cap = world.storage_caps[round_index]
    cap = base_cap + upgrade.added_capacity if active else base_cap
    after = remainder if cap is None else min(remainder, cap)
    return StorageStep(round_index + 1, resources, capability, income, world.maintenance, research_units,
                       research_spending, goal_spending, active, purchase, upgrade_spending, active or purchase,
                       cap, remainder - after, after, capability + research_units)


def solve_storage(world: InvestmentWorld, upgrade: Upgrade | None, horizon: int, goal_floor: int, *,
                  max_states: int = MAX_STATES, max_transitions: int = MAX_TRANSITIONS) -> StorageSolution:
    """Exact g=q reduction; see the monotonicity argument below.

    Follow the same research and purchase schedule as any g>=q path. Opening
    capability and whether the upgrade is active are unchanged. Lowering goal
    spend preserves combined affordability, leaves at least as much remainder,
    and clips at the same cap. Induction preserves feasibility and weakly more
    resources. Since terminal goal spending is not a benefit, g=q suffices.

    State keys are observed at a round boundary. After purchase its status is
    'active starting next round'; identical state and flags then share futures.
    Witness dates remain in the action history for deterministic tie resolution.
    """
    _timing(world, upgrade, horizon)
    natural(goal_floor, "goal floor", bounded=True)
    natural(max_states, "max_states", positive=True)
    natural(max_transitions, "max_transitions", positive=True)
    initial = StorageOutcome(world.initial_resources, world.initial_capability, (), None)
    states = {(initial.resources, initial.capability, False): initial}
    layers = [1]
    affordable_rounds = set()
    considered = 0
    for i in range(horizon):
        future: dict[tuple[int, int, bool], StorageOutcome] = {}
        for (r, k, active), witness in states.items():
            budget = r + world.base_income + world.income_per_capability * k - world.maintenance - goal_floor
            for purchase in ((False, True) if upgrade is not None and not active else (False,)):
                spare = budget - (upgrade.price if purchase else 0)
                if spare < 0:
                    continue
                if purchase:
                    affordable_rounds.add(i + 1)
                max_research = min(world.research_limit, world.capability_caps[i] - k, spare // world.research_cost)
                if considered + max_research + 1 > max_transitions:
                    raise ValueError(f"exact storage transition budget exceeded ({max_transitions})")
                for units in range(max_research + 1):
                    considered += 1
                    step = transition(world, upgrade, i, r, k, active, units, goal_floor, purchase)
                    state = step.resources_after, step.capability_after, step.upgrade_active_next_round
                    candidate = StorageOutcome(*state[:2], witness.research_actions + (units,),
                                               i + 1 if purchase else witness.purchase_round)
                    old = future.get(state)
                    if old is None or _witness_key(candidate) < _witness_key(old):
                        future[state] = candidate
                    if len(future) > max_states:
                        raise ValueError(f"exact storage state budget exceeded ({max_states})")
        states = future
        layers.append(len(states))
    return StorageSolution(tuple(states[key] for key in sorted(states)), tuple(layers),
                           tuple(sorted(affordable_rounds)), considered)


def replay(world: InvestmentWorld, upgrade: Upgrade | None, research_actions: Iterable[int],
           goal_floor: int, purchase_round: int | None) -> tuple[StorageStep, ...]:
    actions = tuple(research_actions)
    _timing(world, upgrade, len(actions))
    natural(goal_floor, "goal floor", bounded=True)
    if purchase_round is not None:
        natural(purchase_round, "purchase round", positive=True)
        if purchase_round > len(actions):
            raise ValueError("purchase round must be inside the witness horizon")
    r, k, active = world.initial_resources, world.initial_capability, False
    result = []
    for i, units in enumerate(actions):
        step = transition(world, upgrade, i, r, k, active, units, goal_floor, purchase_round == i + 1)
        result.append(step)
        r, k, active = step.resources_after, step.capability_after, step.upgrade_active_next_round
    return tuple(result)


def fixed_income_check(store: int, surplus: int, goal_floor: int, price: int, added_capacity: int,
                       rounds_after_purchase: int) -> dict[str, int | bool | None]:
    """Full store, constant finite capacities and net income, no research, q<=surplus.

    No purchase always leaves the full store. At a proposed affordable purchase
    only up to the inflow replacing otherwise discarded resources is absorbed;
    later nonnegative net inflows refill the remaining drawdown subject to the
    new cap. For positive Delta a buy strictly wins iff L*(s-q) > drawdown.
    """
    for name, value in (("store", store), ("surplus", surplus), ("goal_floor", goal_floor), ("price", price),
                        ("added_capacity", added_capacity), ("rounds_after_purchase", rounds_after_purchase)):
        natural(value, name, positive=name == "added_capacity")
    if goal_floor > surplus:
        raise ValueError("fixed-income check requires goal floor <= surplus")
    free_cash = surplus - goal_floor
    affordable = price <= store + free_cash
    drawdown = max(0, price - free_cash) if affordable else None
    recovery = rounds_after_purchase * free_cash
    end = min(store + added_capacity, store - drawdown + recovery) if affordable else None
    relation = None if end is None else (end > store) - (end < store)
    return {
        "affordable": affordable, "unspent_flow_without_purchase": free_cash,
        "price_absorbed_by_otherwise_discarded_flow": min(price, free_cash) if affordable else None,
        "purchase_round_closing": store - drawdown if affordable else None,
        "purchase_round_drawdown": drawdown, "later_net_flow_before_clipping": recovery,
        "terminal_without_purchase": store, "terminal_with_purchase": end,
        "terminal_advantage_sign": relation,
    }
