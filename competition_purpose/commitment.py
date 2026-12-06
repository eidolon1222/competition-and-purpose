"""Finite two-player commitment game with exact expected material and purpose payoffs."""

from __future__ import annotations

from dataclasses import dataclass
from fractions import Fraction
from itertools import product

from .investment import natural

PROJECT = {"CC": (3, 3), "CD": (0, 5), "DC": (5, 0), "DD": (1, 1)}
ACTIONS = tuple(PROJECT)


def rational(value, name):
    if type(value) not in (int, str, Fraction):
        raise ValueError(f"{name} must be an exact rational, not float or boolean")
    try:
        return Fraction(value)
    except (ValueError, ZeroDivisionError) as exc:
        raise ValueError(f"invalid {name}") from exc


@dataclass(frozen=True)
class Objective:
    cooperation_value: Fraction = Fraction()
    delivery_value: Fraction = Fraction()

    def __post_init__(self):
        for field in ("cooperation_value", "delivery_value"):
            value = rational(getattr(self, field), field)
            if value < 0:
                raise ValueError(f"{field} must be nonnegative")
            object.__setattr__(self, field, value)

    def deliveries(self):
        return (False,) if self.delivery_value < 1 else (True,) if self.delivery_value > 1 else (False, True)


@dataclass(frozen=True)
class Contract:
    deposit: int
    activation_fee: int
    detection: Fraction
    false_positive: Fraction
    reservation_fee: int = 0

    def __post_init__(self):
        for field in ("deposit", "activation_fee", "reservation_fee"):
            natural(getattr(self, field), field, bounded=True)
        for field in ("detection", "false_positive"):
            p = rational(getattr(self, field), field)
            if not 0 <= p <= 1:
                raise ValueError(f"{field} must be a probability")
            object.__setattr__(self, field, p)

    @property
    def effective_penalty(self):
        return self.deposit * (self.detection - self.false_positive)


@dataclass(frozen=True)
class ProjectOutcome:
    material: tuple[Fraction, Fraction]
    utility: tuple[Fraction, Fraction]
    reservation_paid: tuple[int, int]
    activation_paid: tuple[int, int]
    expected_forfeit: tuple[Fraction, Fraction]
    active: bool
    activation_status: str


@dataclass(frozen=True)
class Game:
    budgets: tuple[int, int]
    objectives: tuple[Objective, Objective]
    contract: Contract | None = None

    def __post_init__(self):
        if type(self.budgets) is not tuple or len(self.budgets) != 2:
            raise ValueError("two player budgets required")
        for value in self.budgets:
            natural(value, "budget", bounded=True)
        if (type(self.objectives) is not tuple or len(self.objectives) != 2
                or any(not isinstance(obj, Objective) for obj in self.objectives)):
            raise ValueError("two player objectives required")
        if self.contract is not None and not isinstance(self.contract, Contract):
            raise ValueError("invalid common contract")

    @property
    def offer_options(self):
        return tuple((False, True) if self.contract and b >= self.contract.reservation_fee else (False,)
                     for b in self.budgets)

    @property
    def can_fund_activation(self):
        c = self.contract
        return tuple(bool(c and b >= c.reservation_fee + c.activation_fee + c.deposit) for b in self.budgets)

    @property
    def histories(self):
        return tuple(product(*self.offer_options))

    def activation_status(self, offers):
        if (type(offers) is not tuple or len(offers) != 2
                or any(type(x) is not bool for x in offers) or offers not in self.histories):
            raise ValueError("infeasible offer history")
        if self.contract is None:
            return "no_contract_menu"
        if not all(offers):
            return "not_both_offered"
        return "active" if all(self.can_fund_activation) else "both_offered_not_funded"

    def project(self, offers, actions):
        status = self.activation_status(offers)
        if type(actions) is not str or actions not in PROJECT:
            raise ValueError("invalid project action pair")
        c = self.contract
        active = status == "active"
        reservation = tuple(c.reservation_fee if o else 0 for o in offers)
        activation = (c.activation_fee, c.activation_fee) if active else (0, 0)
        forfeits = tuple(c.deposit * (c.detection if a == "D" else c.false_positive)
                         if active else Fraction() for a in actions)
        material = tuple(x - r - h - l for x, r, h, l in zip(PROJECT[actions], reservation, activation, forfeits, strict=True))
        utility = tuple(m + (objective.cooperation_value if action == "C" else 0)
                        for m, objective, action in zip(material, self.objectives, actions, strict=True))
        return ProjectOutcome(material, utility, reservation, activation, forfeits, active, status)

    def delivery_payoffs(self, project, delivered):
        """One unit costs one cash unit from the separate, common reserve."""
        if (type(delivered) is not tuple or len(delivered) != 2
                or any(type(d) is not bool for d in delivered)):
            raise ValueError("two binary delivery decisions required")
        return (tuple(m - d for m, d in zip(project.material, delivered, strict=True)),
                tuple(u + (obj.delivery_value - 1) * d
                      for u, obj, d in zip(project.utility, self.objectives, delivered, strict=True)))


@dataclass(frozen=True)
class ProjectEquilibrium:
    actions: str
    utility_advantage_vs_unilateral_flip: tuple[Fraction, Fraction]

    @property
    def deviation_status(self):
        return tuple("strict" if gap > 0 else "tie" for gap in self.utility_advantage_vs_unilateral_flip)


@dataclass(frozen=True)
class SPEWitness:
    """Reachable offer path plus a complete pure project-contingency selection."""
    offers: tuple[bool, bool]
    continuation_actions: tuple[str, ...]
    offer_advantage_vs_unilateral_flip: tuple[Fraction | None, Fraction | None]

    @property
    def deviation_status(self):
        return tuple("uncontested" if v is None else "strict" if v > 0 else "tie"
                     for v in self.offer_advantage_vs_unilateral_flip)


@dataclass(frozen=True)
class Solution:
    histories: tuple[tuple[bool, bool], ...]
    credible: tuple[tuple[ProjectEquilibrium, ...], ...]
    witnesses: tuple[SPEWitness, ...]
    on_path_delivery_options: tuple[tuple[bool, ...], ...]
    credible_selection_count: int

    def unique_outcomes(self):
        """Tuples (offers, project actions, delivery choices), not complete strategies."""
        support = {(w.offers, w.continuation_actions[self.histories.index(w.offers)]) for w in self.witnesses}
        return tuple((h, a, d) for h, a in sorted(support) for d in product(*self.on_path_delivery_options))


def project_equilibria(game, offers):
    table = {actions: game.project(offers, actions).utility for actions in ACTIONS}
    answer = []
    for actions, utility in table.items():
        gaps = []
        for i in range(2):
            alternative = actions[:i] + ("D" if actions[i] == "C" else "C") + actions[i + 1:]
            gaps.append(utility[i] - table[alternative][i])
        if all(g >= 0 for g in gaps):
            answer.append(ProjectEquilibrium(actions, tuple(gaps)))
    return tuple(answer)


def solve(game):
    """Enumerate all pure SPE outcome supports and their credible project witnesses.

    Delivery is a final, independent best response. Its optimized contribution
    to utility is constant at every offer/project history. Omitting that
    constant for earlier deviations preserves all signs. Off-path deliveries
    can be any locally optimal option; this function does not count how many
    complete delivery strategies realize the same support or witness.
    """
    histories = game.histories
    history_index = {h: i for i, h in enumerate(histories)}
    credible = tuple(project_equilibria(game, h) for h in histories)
    witnesses = []
    selections = 0
    for continuation in product(*(tuple(x.actions for x in rows) for rows in credible)):
        selections += 1
        utility = [game.project(h, a).utility for h, a in zip(histories, continuation, strict=True)]
        for idx, h in enumerate(histories):
            gaps = []
            for player in range(2):
                flip = tuple(not value if i == player else value for i, value in enumerate(h))
                j = history_index.get(flip)
                gaps.append(None if j is None else utility[idx][player] - utility[j][player])
            if all(g is None or g >= 0 for g in gaps):
                witnesses.append(SPEWitness(h, continuation, tuple(gaps)))
    return Solution(histories, credible, tuple(witnesses), tuple(o.deliveries() for o in game.objectives), selections)
