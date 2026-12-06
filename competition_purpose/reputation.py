"""Finite exact pure support for a private type and a noisy public signal."""

from __future__ import annotations

from dataclasses import dataclass
from fractions import Fraction
from itertools import product

from .selection import rational

TYPE_MAPS = ("NN", "ND", "DN", "DD")  # order is M,P
SIGNALS = ("+", "-")
DISCRETION = "discretion"
BINDING = "binding_positive"
INSTITUTIONS = (DISCRETION, BINDING)
VALUES = (Fraction(0), Fraction(3, 4))
COST = Fraction(1)  # both types have exactly one liquid unit, so both actions are feasible


@dataclass(frozen=True)
class Case:
    prior_p: Fraction
    hit: Fraction
    false_alarm: Fraction
    renewal_return: Fraction

    def __post_init__(self):
        for name in self.__dataclass_fields__:
            object.__setattr__(self, name, rational(getattr(self, name), name))
        if not all(0 < probability < 1 for probability in (self.prior_p, self.hit, self.false_alarm)):
            raise ValueError("type prior and both signal rates must be strictly interior")
        if self.renewal_return < 0:
            raise ValueError("renewal return must be nonnegative")


@dataclass(frozen=True)
class Belief:
    joint_d: Fraction
    joint_n: Fraction

    @property
    def signal_mass(self):
        return self.joint_d + self.joint_n

    @property
    def posterior_d(self):
        return self.joint_d / self.signal_mass

    @property
    def if_renew(self):
        return (self.joint_d - self.joint_n) / self.signal_mass

    @property
    def credible(self):
        if self.joint_d == self.joint_n:
            return ("X", "R")
        return ("R",) if self.joint_d > self.joint_n else ("X",)


@dataclass(frozen=True)
class Candidate:
    institution: str
    type_map: str
    receiver: str    # order is +,-
    delivery_mass: Fraction
    renewal_mass: Fraction
    actor_cash: tuple[Fraction, Fraction]
    actor_utility: tuple[Fraction, Fraction]
    actor_margin: tuple[Fraction, Fraction]   # utility D−N under fixed response
    actor_best: tuple[bool, bool]
    receiver_if_renew: tuple[Fraction, Fraction]
    receiver_cash: Fraction

    @property
    def supported(self):
        return all(self.actor_best)


def beliefs(case: Case, type_map: str) -> tuple[Belief, Belief]:
    if type_map not in TYPE_MAPS:
        raise ValueError("invalid M,P action map")
    d = (1 - case.prior_p) * (type_map[0] == "D") + case.prior_p * (type_map[1] == "D")
    return (Belief(d * case.hit, (1 - d) * case.false_alarm),
            Belief(d * (1 - case.hit), (1 - d) * (1 - case.false_alarm)))


def candidates(case: Case, institution: str) -> tuple[Candidate, ...]:
    """Evaluate every pure type map under each available credible/binding response.

    The receiver sees only the signal. Any unilateral actor deviation keeps
    the tested signal-response rule fixed, and does not update the candidate's beliefs.
    """
    if institution not in INSTITUTIONS:
        raise ValueError("invalid receiver institution")
    rows = []
    for actions in TYPE_MAPS:
        posterior = beliefs(case, actions)
        rules = ("RX",) if institution == BINDING else map("".join, product(*(b.credible for b in posterior)))
        for response in rules:
            pos, neg = (decision == "R" for decision in response)
            renew_d = case.hit * pos + (1 - case.hit) * neg
            renew_n = case.false_alarm * pos + (1 - case.false_alarm) * neg
            cash = {"D": case.renewal_return * renew_d - COST, "N": case.renewal_return * renew_n}
            margin = tuple(cash["D"] - cash["N"] + v for v in VALUES)
            best = tuple((gap >= 0 if action == "D" else gap <= 0) for action, gap in zip(actions, margin))
            rows.append(Candidate(
                institution, actions, response, sum((b.joint_d for b in posterior), Fraction(0)),
                sum((b.signal_mass for b, a in zip(posterior, response) if a == "R"), Fraction(0)),
                tuple(cash[a] for a in actions), tuple(cash[a] + v * (a == "D") for a, v in zip(actions, VALUES)),
                margin, best, tuple(b.if_renew for b in posterior),
                sum((b.joint_d - b.joint_n for b, a in zip(posterior, response) if a == "R"), Fraction(0)),
            ))
    return tuple(rows)
