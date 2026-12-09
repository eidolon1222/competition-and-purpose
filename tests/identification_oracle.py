"""Independent, literal-payoff checks for the identification study.

This module intentionally imports no project code.  In particular, expected
answers never use the production inverse sets, partner-policy generator,
renewal solver, exact-input parser, or interval algebra.  The game here is the
terminal payoff table written directly from the declared pure deterministic
continuation model; inverse expected utility under mixed policies is outside
this oracle's scope.
"""

from __future__ import annotations

from dataclasses import dataclass
from fractions import Fraction as F
from itertools import product
from typing import NamedTuple


@dataclass(frozen=True)
class CashGame:
    budget: F
    cost: F
    return_n: F
    return_d: F
    surplus_n: F
    surplus_d: F

    @classmethod
    def exact(cls, budget, cost, return_n, return_d, surplus_n, surplus_d):
        return cls(*(F(x) for x in
                     (budget, cost, return_n, return_d, surplus_n, surplus_d)))


class DirectWitness(NamedTuple):
    policy: tuple[str, ...]
    action: str
    response: str
    actor_cash: F
    partner_cash: F
    actor_utility: F
    margin_d_over_n: F | None


def feasible_menu(game):
    """Cash available before any receipt determines the actor's menu."""
    if game.budget >= game.cost:
        return ("N", "D")
    return ("N",)


def terminal_cash(game, action, response):
    """Material increments for both players at one terminal history."""
    if action == "N":
        return (game.return_n, game.surplus_n) if response == "R" else (F(0), F(0))
    return ((game.return_d - game.cost, game.surplus_d)
            if response == "R" else (-game.cost, F(0)))


def direct_policies(game):
    """Enumerate pure responses and compare the partner's two cash payoffs."""
    menu = feasible_menu(game)
    answer = []
    for policy in product(("X", "R"), repeat=len(menu)):
        if any(terminal_cash(game, action, response)[1]
               < terminal_cash(game, action, alternative)[1]
               for action, response in zip(menu, policy)
               for alternative in ("X", "R")):
            continue
        answer.append(policy)
    return tuple(answer)


def direct_witnesses(game, value, action=None, response=None, *, policy=None):
    """Check every feasible actor deviation under every credible pure policy.

    The value is evaluated directly in terminal utilities.  No inverse
    inequality, threshold rule, or interval calculation is used here.
    """
    value = F(value)
    if value < 0:
        return frozenset()
    menu = feasible_menu(game)
    answer = set()
    for choices in direct_policies(game):
        if policy is not None and choices != tuple(policy):
            continue
        cash = {a: terminal_cash(game, a, r)
                for a, r in zip(menu, choices)}
        utility = {a: cash[a][0] + (value if a == "D" else F(0))
                   for a in menu}
        for selected, selected_response in zip(menu, choices):
            if action is not None and selected != action:
                continue
            if response is not None and selected_response != response:
                continue
            if any(utility[selected] < utility[alternative] for alternative in menu):
                continue
            margin = utility["D"] - utility["N"] if "D" in menu else None
            answer.add(DirectWitness(choices, selected, selected_response,
                                     *cash[selected], utility[selected], margin))
    return frozenset(answer)


def public_support(game, value):
    return frozenset((w.action, w.response, w.actor_cash, w.partner_cash)
                     for w in direct_witnesses(game, value))


def inequality_boundaries(*games):
    """All nonnegative roots of independently constructed actor comparisons.

    Partner inequalities are constant in v.  Every actor comparison has
    coefficient 0, 1, or -1 on v, and changes truth only at equality.  All
    possible policies are included, even ones the partner would reject.
    This superset makes the boundary calculation independent of credibility
    filtering, the production code, and any queried observation.
    """
    boundaries = {F(0)}
    for game in games:
        if game.budget < game.cost:
            continue
        for after_n, after_d in product(("X", "R"), repeat=2):
            n_cash = terminal_cash(game, "N", after_n)[0]
            d_cash = terminal_cash(game, "D", after_d)[0]
            equality_value = n_cash - d_cash
            if equality_value >= 0:
                boundaries.add(equality_value)
    return frozenset(boundaries)


def exhaustive_probes(boundaries):
    """Each boundary, one point in each open cell, and one tail point.

    On these finite games the truth of every literal payoff comparison is
    constant inside each open cell, so every Boolean union/intersection of
    such comparisons is constant there too.  Tests also require production
    endpoints to be drawn from these independently computed boundaries.
    Consequently matching at these probes checks the whole real domain
    v >= 0 for the declared inputs, not merely a sampled preference grid.
    """
    ordered = sorted({F(0), *boundaries})
    answer = set(ordered)
    answer.update((left + right) / 2 for left, right in zip(ordered, ordered[1:]))
    answer.add(ordered[-1] + 1)
    return tuple(sorted(answer))


def config_grid(config):
    """Read the legacy fixture using only the standard Fraction parser."""
    budgets = tuple(F(x) for x in config["budgets"])
    returns = tuple(F(x) for x in config["renewal_returns"])
    surpluses = tuple(F(x) for x in config["partner_surpluses"])
    cost = F(config["delivery_cost"])
    return tuple(CashGame(budget, cost, return_n, return_d, surplus_n, surplus_d)
                 for budget, return_n, return_d, surplus_n, surplus_d in
                 product(budgets, returns, returns, surpluses, surpluses))


def persistent_convention(game, after_n, after_d):
    """Specify a named institution directly; strict partner incentives win."""
    answer = []
    for action in feasible_menu(game):
        chosen_on_tie = after_n if action == "N" else after_d
        alternatives = {
            response: terminal_cash(game, action, response)[1]
            for response in ("X", "R")
        }
        best = max(alternatives.values())
        answer.append(chosen_on_tie if alternatives["X"] == alternatives["R"]
                      else next(response for response in ("X", "R")
                                if alternatives[response] == best))
    return tuple(answer)


def direct_joint_membership(contexts, value, *, shared):
    """Literal existential quantifiers for named hypotheses across contexts.

    A context is (game, observed_action, observed_response, conventions),
    where conventions maps a persistent label to its tie responses (N,D).
    """
    if not contexts:
        return F(value) >= 0
    if not shared:
        return all(any(direct_witnesses(
            game, value, action, response,
            policy=persistent_convention(game, *convention))
            for convention in conventions.values())
            for game, action, response, conventions in contexts)
    labels = set(contexts[0][3])
    for _, _, _, conventions in contexts[1:]:
        labels.intersection_update(conventions)
    return any(all(direct_witnesses(
        game, value, action, response,
        policy=persistent_convention(game, *conventions[label]))
        for game, action, response, conventions in contexts)
        for label in labels)
