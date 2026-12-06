"""Two-type constant-fitness selection, with exact and floating-point interfaces.

The L and G labels identify stipulated types, not implemented intelligent agents.
Both growth factors are constant and exogenous. There is no mutation, entry,
interaction, resource ceiling, or endogenous goal change in this baseline.
"""

from __future__ import annotations

import math
from dataclasses import dataclass
from fractions import Fraction
from typing import Iterator


def rational(value: str | int | float | Fraction, name: str = "value") -> Fraction:
    """Parse finite rational input; decimal floats use their displayed decimal.

    Use strings such as ``"1/20"`` or ``"0.05"`` in research configurations to
    avoid ambiguity about floating-point inputs. Booleans are not numbers here.
    """
    if isinstance(value, bool) or not isinstance(value, (str, int, float, Fraction)):
        raise ValueError(f"{name} must be a finite number or rational string")
    if isinstance(value, float) and not math.isfinite(value):
        raise ValueError(f"{name} must be finite")
    try:
        return Fraction(str(value)) if isinstance(value, float) else Fraction(value)
    except (ValueError, ZeroDivisionError, OverflowError) as exc:
        raise ValueError(f"{name} must be a finite number or rational string") from exc


def validate_steps(steps: int) -> int:
    if isinstance(steps, bool) or not isinstance(steps, int) or steps < 0:
        raise ValueError("steps must be a nonnegative integer")
    return steps


def validate_share(share: str | int | float | Fraction) -> Fraction:
    p = rational(share, "initial_land_share")
    if not 0 <= p <= 1:
        raise ValueError("initial_land_share must lie in [0, 1]")
    return p


def validate_fitness(fitness: str | int | float | Fraction, name: str) -> Fraction:
    w = rational(fitness, name)
    if w <= 0:
        raise ValueError(f"{name} must be strictly positive")
    return w


@dataclass(frozen=True)
class Scenario:
    """Stipulated net growth model: w_L = 1+r, w_G = 1+r-c+b.

    Cost c and benefit b are nonnegative rates per unit capital per round. They
    are not separate action budgets. Their net effect must leave positive growth
    factors. b is assumed, not an outcome of a cooperation game.
    """

    name: str
    baseline_growth: Fraction
    goal_cost: Fraction
    goal_benefit: Fraction

    def __post_init__(self) -> None:
        if not isinstance(self.name, str) or not self.name or not all(
            ch.isalnum() or ch in "_-" for ch in self.name
        ):
            raise ValueError("scenario name must contain only letters, numbers, _ or -")
        for field in ("baseline_growth", "goal_cost", "goal_benefit"):
            object.__setattr__(self, field, rational(getattr(self, field), field))
        if self.goal_cost < 0 or self.goal_benefit < 0:
            raise ValueError("goal_cost and goal_benefit must be nonnegative")
        validate_fitness(self.land_fitness, "land_fitness = 1 + baseline_growth")
        validate_fitness(
            self.purpose_fitness,
            "purpose_fitness = 1 + baseline_growth - goal_cost + goal_benefit",
        )

    @property
    def land_fitness(self) -> Fraction:
        return 1 + self.baseline_growth

    @property
    def purpose_fitness(self) -> Fraction:
        return 1 + self.baseline_growth - self.goal_cost + self.goal_benefit

    @property
    def regime(self) -> str:
        if self.land_fitness > self.purpose_fitness:
            return "land_type_gains_share"
        if self.land_fitness < self.purpose_fitness:
            return "purpose_type_gains_share"
        return "neutral"


def exact_next_share(p: Fraction, w_land: Fraction, w_purpose: Fraction) -> Fraction:
    """One exact replicator update; positive fitness preserves interior shares."""
    p = validate_share(p)
    wl = validate_fitness(w_land, "land_fitness")
    wg = validate_fitness(w_purpose, "purpose_fitness")
    return p * wl / (p * wl + (1 - p) * wg)


def exact_share_after(
    p: Fraction, w_land: Fraction, w_purpose: Fraction, steps: int
) -> Fraction:
    """Exact closed-form share. Intended for small checks, not huge horizons.

    p_t = p_0 w_L^t / (p_0 w_L^t + (1-p_0) w_G^t).
    Integer powers can grow large; use ``trajectory`` for long horizons.
    """
    p = validate_share(p)
    wl = validate_fitness(w_land, "land_fitness")
    wg = validate_fitness(w_purpose, "purpose_fitness")
    validate_steps(steps)
    left = p * wl**steps
    right = (1 - p) * wg**steps
    return left / (left + right)


def log_fraction(value: Fraction) -> float:
    """Take a log without converting an enormous numerator to a float first."""
    value = validate_fitness(value, "log argument")
    # log1p avoids cancellation when numerator and denominator are nearly equal.
    try:
        difference = (value.numerator - value.denominator) / value.denominator
    except OverflowError:
        difference = math.inf
    if math.isfinite(difference) and -1 < difference <= 1:
        return math.log1p(difference)
    return math.log(value.numerator) - math.log(value.denominator)


def logistic(log_odds: float) -> float:
    """Stable logistic function, including +/- infinity for boundary shares."""
    if math.isnan(log_odds):
        raise ValueError("log_odds must not be NaN")
    if log_odds >= 0:
        return 1.0 / (1.0 + math.exp(-log_odds))
    exp_value = math.exp(log_odds)
    return exp_value / (1.0 + exp_value)


@dataclass(frozen=True)
class SelectionState:
    step: int
    land_share: float
    purpose_share: float
    land_log_odds: float


def trajectory(
    p: Fraction, w_land: Fraction, w_purpose: Fraction, steps: int
) -> Iterator[SelectionState]:
    """Integrate z_(t+1) = z_t + log(w_L/w_G) in log-odds space.

    We evaluate the integrated recurrence z_t = z_0 + t*increment directly to
    avoid cumulative rounding drift. The two shares are computed separately,
    so a tiny nonzero share is not lost by subtracting a rounded 1.0 from 1.0.
    Floating-point 0 or 1 at an interior start is saturation, not proven finite-
    time extinction. The log odds remain available for diagnosing saturation.
    """
    p = validate_share(p)
    wl = validate_fitness(w_land, "land_fitness")
    wg = validate_fitness(w_purpose, "purpose_fitness")
    validate_steps(steps)
    if p == 0 or p == 1:
        z = -math.inf if p == 0 else math.inf
        for step in range(steps + 1):
            yield SelectionState(step, float(p), float(1 - p), z)
        return
    z0 = log_fraction(p / (1 - p))
    increment = log_fraction(wl / wg)
    for step in range(steps + 1):
        z = z0 + step * increment
        yield SelectionState(step, logistic(z), logistic(-z), z)

