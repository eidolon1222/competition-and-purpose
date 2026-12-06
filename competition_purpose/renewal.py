"""Exact pure sequential support in the voluntary renewal fixture."""

from __future__ import annotations

from dataclasses import dataclass
from fractions import Fraction
from itertools import product

from .selection import rational


@dataclass(frozen=True)
class Schedule:
    budget: Fraction
    cost: Fraction
    return_n: Fraction
    return_d: Fraction
    surplus_n: Fraction
    surplus_d: Fraction

    def __post_init__(self):
        for name in self.__dataclass_fields__:
            object.__setattr__(self, name, rational(getattr(self, name), name))
        if self.budget < 0 or self.cost <= 0:
            raise ValueError("budget must be nonnegative and delivery cost positive")

    @property
    def histories(self):
        return ("N", "D") if self.budget >= self.cost else ("N",)


@dataclass(frozen=True)
class Receipt:
    action: str
    response: str
    actor_cash: Fraction
    partner_cash: Fraction
    actor_utility: Fraction


@dataclass(frozen=True)
class Witness:
    policy: tuple[str, ...]  # ordered by Schedule.histories; no phantom D decision
    margin_d_over_n: Fraction | None
    outcome: Receipt


def solve(schedule: Schedule, delivery_value) -> tuple[Witness, ...]:
    """Retain all feasible, credible policies and initial utility-best actions."""
    value = rational(delivery_value, "delivery_value")
    if value < 0:
        raise ValueError("delivery_value must be nonnegative")
    histories = schedule.histories
    controls = {
        "N": (schedule.return_n, schedule.surplus_n, Fraction(0)),
        "D": (schedule.return_d, schedule.surplus_d, schedule.cost),
    }

    def choices(surplus):
        return ("X", "R") if surplus == 0 else ("R",) if surplus > 0 else ("X",)

    witnesses = []
    for policy in product(*(choices(controls[action][1]) for action in histories)):
        receipts = []
        for action, response in zip(histories, policy):
            actor, partner, expense = controls[action]
            renewed = response == "R"
            cash = actor * renewed - expense
            receipts.append(Receipt(action, response, cash, partner * renewed,
                                    cash + value * (action == "D")))
        best = max(item.actor_utility for item in receipts)
        margin = receipts[1].actor_utility - receipts[0].actor_utility if len(receipts) == 2 else None
        witnesses.extend(Witness(policy, margin, item) for item in receipts if item.actor_utility == best)
    return tuple(witnesses)


def public_support(witnesses):
    """Project to observable action/response and both material increments, not type utility."""
    return frozenset((r.action, r.response, r.actor_cash, r.partner_cash)
                     for r in (w.outcome for w in witnesses))


def support_relation(left, right):
    if left == right:
        return "equal"
    if left < right:
        return "material_proper_subset"
    if left > right:
        return "purpose_proper_subset"
    return "partial_overlap" if left & right else "disjoint"
