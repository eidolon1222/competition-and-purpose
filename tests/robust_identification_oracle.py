"""Independent literal-utility oracle for CP-ID02.

This module imports no project code.  Expected answers never use production
inversion, interval, projection, parser, or witness routines.  At a fixed
parameter we compare terminal utilities over a finite arrangement of exact
breakpoints.  This is complete for the continuous nuisance parameter, not
an approximation obtained by sampling a cost grid.

For value projections the moving cost boundaries are c = r_j + v.  They
are parallel, and their order relative to the cost endpoints changes only
at v = a - r_j or v = b - r_j.  At fixed cost, value comparisons change at
v = c - r_j.  At fixed threshold, v = c - theta; cost admissibility changes
at c = theta, while choices change at theta = r_j.  These facts justify
checking every boundary, every intervening open cell, and every applicable
tail.  Weak utility comparisons and a compact cost band make the identified
projections closed; linearity makes each projection convex.
"""

from __future__ import annotations

from collections import Counter
from dataclasses import dataclass
from fractions import Fraction as F
from functools import lru_cache
from itertools import product
from typing import NamedTuple


class DirectInterval(NamedTuple):
    lower: F | None
    upper: F | None


@dataclass(frozen=True)
class LiteralProblem:
    lower: F
    upper: F
    budget: F
    observations: tuple[tuple[F, str], ...] = ()

    @classmethod
    def exact(cls, lower, upper, budget, observations=()):
        return cls(F(lower), F(upper), F(budget),
                   tuple((F(r), action) for r, action in observations))


def direct_support(budget, cost, value, return_value):
    """Evaluate both feasible actions using total terminal utility."""
    if value < 0:
        return frozenset()
    utility = {"N": budget}
    if cost <= budget:
        utility["D"] = budget - cost + return_value + value
    return frozenset(action for action, payoff in utility.items()
                     if all(payoff >= alternative for alternative in utility.values()))


def direct_joint_membership(problem, value, cost):
    if value < 0 or not problem.lower <= cost <= problem.upper:
        return False
    return all(action in direct_support(problem.budget, cost, value, r)
               for r, action in problem.observations)


def cell_probes(boundaries, *, lower_tail=False, upper_tail=False):
    """All equality points and one exact representative of each open cell."""
    ordered = sorted(set(boundaries))
    if not ordered:
        raise ValueError("a finite partition needs at least one boundary")
    probes = set(ordered)
    probes.update((left + right) / 2
                  for left, right in zip(ordered, ordered[1:]))
    if lower_tail:
        probes.add(ordered[0] - 1)
    if upper_tail:
        probes.add(ordered[-1] + 1)
    return tuple(sorted(probes))


def value_boundaries(problem):
    candidates = {F(0)}
    for r, _ in problem.observations:
        candidates.update((problem.lower - r, problem.upper - r))
    return frozenset(v for v in candidates if v >= 0)


def value_probes(problem):
    return cell_probes(value_boundaries(problem), upper_tail=True)


def cost_boundaries(problem):
    return frozenset((problem.lower, problem.upper, *(
        r for r, _ in problem.observations
        if problem.lower <= r <= problem.upper)))


def cost_probes(problem):
    return cell_probes(cost_boundaries(problem))


def threshold_boundaries(problem):
    # Including a is harmless: it can change which cost witness is available,
    # even when it does not change existence of a compatible world.
    return frozenset((problem.lower, problem.upper,
                      *(r for r, _ in problem.observations)))


def threshold_probes(problem):
    return cell_probes(threshold_boundaries(problem),
                       lower_tail=True, upper_tail=True)


def cost_boundaries_at_value(problem, value):
    return frozenset((problem.lower, problem.upper, *(
        r + value for r, _ in problem.observations
        if problem.lower <= r + value <= problem.upper)))


def cost_probes_at_value(problem, value):
    return cell_probes(cost_boundaries_at_value(problem, value))


def value_boundaries_at_cost(problem, cost):
    return frozenset((F(0), *(cost - r for r, _ in problem.observations
                             if cost - r >= 0)))


def value_probes_at_cost(problem, cost):
    return cell_probes(value_boundaries_at_cost(problem, cost), upper_tail=True)


@lru_cache(maxsize=65536)
def direct_shared_value(problem, value):
    return value >= 0 and any(
        direct_joint_membership(problem, value, cost)
        for cost in cost_probes_at_value(problem, value))


@lru_cache(maxsize=65536)
def direct_varying_value(problem, value):
    if value < 0:
        return False
    costs = cost_probes_at_value(problem, value)
    return all(any(action in direct_support(problem.budget, cost, value, r)
                   for cost in costs)
               for r, action in problem.observations)


@lru_cache(maxsize=65536)
def direct_cost_membership(problem, cost):
    return problem.lower <= cost <= problem.upper and any(
        direct_joint_membership(problem, value, cost)
        for value in value_probes_at_cost(problem, cost))


@lru_cache(maxsize=65536)
def direct_threshold_membership(problem, threshold):
    candidates = {problem.lower, problem.upper}
    if problem.lower <= threshold <= problem.upper:
        candidates.add(threshold)
    return any(direct_joint_membership(problem, cost - threshold, cost)
               for cost in cell_probes(candidates))


def interval_membership(interval, value):
    return interval is not None and (
        interval.lower is None or interval.lower <= value) and (
        interval.upper is None or value <= interval.upper)


def recover_closed_projection(boundaries, predicate, *,
                              lower_tail=False, upper_tail=False):
    """Recover a closed convex set from independently evaluated whole cells.

    This does not substitute a projection formula.  It evaluates literal
    utility feasibility at each boundary and a representative of every cell,
    then checks that those answers agree with one closed convex interval.
    Continuum completeness rests on the arrangement argument above, not on
    this sampled shape check alone.
    """
    boundaries = tuple(sorted(set(boundaries)))
    probes = cell_probes(boundaries, lower_tail=lower_tail, upper_tail=upper_tail)
    answers = {point: bool(predicate(point)) for point in probes}
    retained = [point for point in boundaries if answers[point]]
    if not retained:
        if any(answers.values()):
            raise AssertionError("a retained open cell lacks a closed endpoint")
        return None
    lower = None if lower_tail and answers[boundaries[0] - 1] else min(retained)
    upper = None if upper_tail and answers[boundaries[-1] + 1] else max(retained)
    result = DirectInterval(lower, upper)
    if any(interval_membership(result, point) != answer
           for point, answer in answers.items()):
        raise AssertionError("literal feasibility is not the recovered closed interval")
    return result


@lru_cache(maxsize=16384)
def projected_values(problem, *, varying=False):
    predicate = direct_varying_value if varying else direct_shared_value
    return recover_closed_projection(value_boundaries(problem),
                                     lambda v: predicate(problem, v), upper_tail=True)


@lru_cache(maxsize=16384)
def projected_costs(problem):
    return recover_closed_projection(cost_boundaries(problem),
                                     lambda c: direct_cost_membership(problem, c))


@lru_cache(maxsize=16384)
def projected_thresholds(problem):
    return recover_closed_projection(threshold_boundaries(problem),
                                     lambda t: direct_threshold_membership(problem, t),
                                     lower_tail=True, upper_tail=True)


def direct_cost_section(problem, value):
    return recover_closed_projection(cost_boundaries_at_value(problem, value),
                                     lambda c: direct_joint_membership(problem, value, c))


def direct_value_section(problem, cost):
    return recover_closed_projection(value_boundaries_at_cost(problem, cost),
                                     lambda v: direct_joint_membership(problem, v, cost),
                                     upper_tail=True)


def direct_type_support(problem, value, return_value):
    candidates = {problem.lower, problem.upper}
    crossing = return_value + value
    if problem.lower <= crossing <= problem.upper:
        candidates.add(crossing)
    return frozenset(action
                     for cost in cell_probes(candidates)
                     for action in direct_support(problem.budget, cost, value, return_value))


def intervention_boundaries(problem, purpose):
    return frozenset(x for x in (
        F(0), problem.lower, problem.upper,
        problem.lower - purpose, problem.upper - purpose) if x >= 0)


def direct_guaranteed_separation(problem, purpose, return_value):
    return (return_value >= 0
            and direct_type_support(problem, F(0), return_value) == {"N"}
            and direct_type_support(problem, purpose, return_value) == {"D"})


def protocol_problems():
    """Inputs from the protocol, independent of production configuration parsing."""
    returns = tuple(map(F, ("0", "1/4", "1/2", "3/4", "1", "5/4", "3/2")))
    observations = tuple(product(returns, ("N", "D")))
    records = ((), *((observation,) for observation in observations),
               *product(observations, repeat=2))
    return tuple(LiteralProblem(a, a + width, F(2), tuple(record))
                 for a, width, record in product(
                     map(F, ("1/4", "1/2", "1")),
                     map(F, ("0", "1/4", "3/4", "1")), records))


def independent_grid_counts(problems=None):
    """Classifications are discovered from utilities, never fitted to targets."""
    counts = Counter()
    for problem in protocol_problems() if problems is None else problems:
        values = projected_values(problem)
        varying = projected_values(problem, varying=True)
        costs = projected_costs(problem)
        thresholds = projected_thresholds(problem)
        counts["cases"] += 1
        counts["shared_empty" if values is None else "shared_nonempty"] += 1
        counts["varying_empty" if varying is None else "varying_nonempty"] += 1
        counts["same_value_projection" if values == varying
               else "different_value_projection"] += 1
        if values is not None:
            counts["value_singleton" if values.lower == values.upper
                   else "value_nonsingleton"] += 1
            counts["value_unbounded" if values.upper is None else "value_bounded"] += 1
            if costs.lower == costs.upper:
                counts["cost_singleton"] += 1
            if thresholds.lower == thresholds.upper:
                counts["threshold_singleton"] += 1
    return dict(sorted(counts.items()))
