"""Exact partial identification with one unknown, stable delivery cost.

The known pure continuation renews only after D, so the actor's utility
difference is ``r - c + v``.  Both actions are feasible in every candidate
world, ``v >= 0``, and observed returns are nonnegative.  Ties retain both
actions.  A JointSet keeps the original observations and independent cost
measurements, rather than treating its marginal projections as a rectangle.

This module contains no cost sampling, statistical noise model, partner
randomization, or population-selection dynamics.  All finite quantities are
exact rationals.  ``None`` as an interval object denotes the empty set;
``Interval(None, None)`` denotes the whole real line.
"""

from __future__ import annotations

from collections.abc import Iterable
from dataclasses import dataclass, field
from fractions import Fraction

from .identification import (
    MAX_DECIMAL_EXPONENT, MAX_RATIONAL_BITS, MAX_RATIONAL_CHARS, exact,
)

MAX_OBSERVATIONS = 2_000
MAX_MEASUREMENTS = 1_000


@dataclass(frozen=True)
class Interval:
    """One real interval, including negative and infinite endpoints.

    A missing lower endpoint means negative infinity; a missing upper
    endpoint means positive infinity.  Infinity is always open.  Empty
    intervals are represented by None, never by reversed or open-equal
    endpoints.  These intervals must not be confused with CP-ID01's
    nonnegative-value-only Interval representation.
    """

    lower: Fraction | None
    upper: Fraction | None
    lower_closed: bool = True
    upper_closed: bool = True

    def __post_init__(self) -> None:
        if type(self.lower_closed) is not bool or type(self.upper_closed) is not bool:
            raise ValueError("interval inclusion flags must be booleans")
        lower = None if self.lower is None else exact(self.lower, "lower")
        upper = None if self.upper is None else exact(self.upper, "upper")
        if lower is not None and upper is not None:
            if lower > upper or (lower == upper and not (self.lower_closed and self.upper_closed)):
                raise ValueError("an empty interval must be represented by None")
        object.__setattr__(self, "lower", lower)
        object.__setattr__(self, "upper", upper)
        object.__setattr__(self, "lower_closed", lower is not None and self.lower_closed)
        object.__setattr__(self, "upper_closed", upper is not None and self.upper_closed)

    @property
    def is_singleton(self) -> bool:
        return self.lower is not None and self.lower == self.upper

    def contains(self, value) -> bool:
        value = exact(value)
        return ((self.lower is None or value > self.lower
                 or (value == self.lower and self.lower_closed))
                and (self.upper is None or value < self.upper
                     or (value == self.upper and self.upper_closed)))


def interval_json(interval: Interval | None) -> dict | None:
    """Lossless JSON: an empty object is null; infinite endpoints are null."""
    if interval is None:
        return None
    if not isinstance(interval, Interval):
        raise ValueError("expected Interval or None")
    return {"lower": None if interval.lower is None else str(interval.lower),
            "upper": None if interval.upper is None else str(interval.upper),
            "lower_closed": interval.lower_closed, "upper_closed": interval.upper_closed}


def format_interval(interval: Interval | None) -> str:
    if interval is None:
        return "empty"
    if not isinstance(interval, Interval):
        raise ValueError("expected Interval or None")
    return (f"{'[' if interval.lower_closed else '('}"
            f"{'-inf' if interval.lower is None else interval.lower},"
            f"{'inf' if interval.upper is None else interval.upper}"
            f"{']' if interval.upper_closed else ')'}")


@dataclass(frozen=True)
class CostBand:
    """An independently justified cost interval and common feasible budget."""

    lower: Fraction
    upper: Fraction
    budget: Fraction

    def __post_init__(self) -> None:
        for name in ("lower", "upper", "budget"):
            object.__setattr__(self, name, exact(getattr(self, name), name))
        if not 0 < self.lower <= self.upper <= self.budget:
            raise ValueError("cost bounds and budget must satisfy 0 < lower <= upper <= budget")


@dataclass(frozen=True)
class Observation:
    return_value: Fraction
    action: str

    def __post_init__(self) -> None:
        value = exact(self.return_value, "return_value")
        if value < 0:
            raise ValueError("observed returns must be nonnegative")
        if type(self.action) is not str or self.action not in ("D", "N"):
            raise ValueError("observed action must be D or N")
        object.__setattr__(self, "return_value", value)


@dataclass(frozen=True)
class CostMeasurement:
    """An independent reading with an explicit bounded absolute error.

    A reading need not itself be a possible cost.  Its interval is
    intersected with the prior; an inconsistent reading leaves an empty
    joint set, rather than changing the supplied prior or error bound.
    """

    reading: Fraction
    error: Fraction

    def __post_init__(self) -> None:
        object.__setattr__(self, "reading", exact(self.reading, "reading"))
        object.__setattr__(self, "error", exact(self.error, "error"))
        if self.error < 0:
            raise ValueError("measurement error must be nonnegative")


@dataclass(frozen=True)
class World:
    value: Fraction
    cost: Fraction

    def __post_init__(self) -> None:
        object.__setattr__(self, "value", exact(self.value, "value"))
        object.__setattr__(self, "cost", exact(self.cost, "cost"))

    @property
    def threshold(self) -> Fraction:
        return self.cost - self.value


def _bounded_items(items: Iterable, kind: type, maximum: int, name: str) -> tuple:
    if isinstance(items, (str, bytes)):
        raise ValueError(f"{name} must be an iterable of {kind.__name__} objects")
    try:
        iterator = iter(items)
    except TypeError as exc:
        raise ValueError(f"{name} must be iterable") from exc
    result = []
    for item in iterator:
        if len(result) >= maximum:
            raise ValueError(f"{name} exceeds {maximum} entries")
        if not isinstance(item, kind):
            raise ValueError(f"{name} must contain only {kind.__name__} objects")
        result.append(item)
    return tuple(result)


def _band(band: CostBand) -> None:
    if not isinstance(band, CostBand):
        raise ValueError("band must be a CostBand")


def _bounds(observations: tuple[Observation, ...]) -> tuple[Fraction | None, Fraction | None]:
    lower = max((o.return_value for o in observations if o.action == "N"), default=None)
    upper = min((o.return_value for o in observations if o.action == "D"), default=None)
    return lower, upper


def _value_bounds(band: CostBand, lower: Fraction | None,
                  upper: Fraction | None) -> Interval | None:
    minimum = max(Fraction(0), band.lower - upper) if upper is not None else Fraction(0)
    maximum = band.upper - lower if lower is not None else None
    return None if maximum is not None and minimum > maximum else Interval(minimum, maximum)


@dataclass(frozen=True)
class JointSet:
    """All (v,c) satisfying one cost band and every retained observation.

    The nonempty condition is L <= U and L <= effective upper cost, with
    absent N/D observations represented by the appropriate infinite bound.
    A disjoint independent measurement is a separate explicit contradiction.
    """

    band: CostBand
    observations: tuple[Observation, ...] = ()
    measurements: tuple[CostMeasurement, ...] = ()
    effective_band: CostBand | None = field(init=False)
    lower_threshold: Fraction | None = field(init=False)
    upper_threshold: Fraction | None = field(init=False)
    contradiction: str | None = field(init=False)

    def __post_init__(self) -> None:
        _band(self.band)
        observations = _bounded_items(self.observations, Observation, MAX_OBSERVATIONS, "observations")
        measurements = _bounded_items(self.measurements, CostMeasurement, MAX_MEASUREMENTS, "measurements")
        lower, upper = _bounds(observations)
        a = max([self.band.lower, *(m.reading - m.error for m in measurements)])
        b = min([self.band.upper, *(m.reading + m.error for m in measurements)])
        effective = CostBand(a, b, self.band.budget) if a <= b else None
        contradiction = ("inconsistent_cost_measurement" if effective is None else
                         "return_order_reversal" if lower is not None and upper is not None and lower > upper else
                         "nonnegative_value_impossible" if lower is not None and lower > b else None)
        object.__setattr__(self, "observations", observations)
        object.__setattr__(self, "measurements", measurements)
        object.__setattr__(self, "effective_band", effective)
        object.__setattr__(self, "lower_threshold", lower)
        object.__setattr__(self, "upper_threshold", upper)
        object.__setattr__(self, "contradiction", contradiction)

    @property
    def empty(self) -> bool:
        return self.contradiction is not None

    def contains(self, value, cost) -> bool:
        value, cost = exact(value, "value"), exact(cost, "cost")
        if self.empty or value < 0 or not self.effective_band.lower <= cost <= self.effective_band.upper:
            return False
        theta = cost - value
        return ((self.lower_threshold is None or self.lower_threshold <= theta)
                and (self.upper_threshold is None or theta <= self.upper_threshold))

    def value_projection(self) -> Interval | None:
        return None if self.empty else _value_bounds(self.effective_band, self.lower_threshold, self.upper_threshold)

    def cost_projection(self) -> Interval | None:
        if self.empty:
            return None
        lower = max(self.effective_band.lower, self.lower_threshold) if self.lower_threshold is not None else self.effective_band.lower
        return Interval(lower, self.effective_band.upper)

    def threshold_projection(self) -> Interval | None:
        if self.empty:
            return None
        upper = min(self.upper_threshold, self.effective_band.upper) if self.upper_threshold is not None else self.effective_band.upper
        return Interval(self.lower_threshold, upper)

    def cost_section(self, value) -> Interval | None:
        """Costs compatible with this fixed value and the whole record."""
        value = exact(value, "value")
        if self.empty or value < 0:
            return None
        lower = self.effective_band.lower
        upper = self.effective_band.upper
        if self.lower_threshold is not None:
            lower = max(lower, self.lower_threshold + value)
        if self.upper_threshold is not None:
            upper = min(upper, self.upper_threshold + value)
        return None if lower > upper else Interval(lower, upper)

    def value_section(self, cost) -> Interval | None:
        """Values compatible with this fixed cost and the whole record."""
        cost = exact(cost, "cost")
        if self.empty or not self.effective_band.lower <= cost <= self.effective_band.upper:
            return None
        return _value_bounds(CostBand(cost, cost, self.band.budget), self.lower_threshold, self.upper_threshold)

    def witness(self, value=None) -> World | None:
        """A deterministic joint witness, optionally at a supplied value."""
        if value is not None:
            value = exact(value, "value")
        projection = self.value_projection()
        if projection is None:
            return None
        value = projection.lower if value is None else value
        section = self.cost_section(value)
        return None if section is None else World(value, section.lower)

    def cost_witness(self, cost) -> World | None:
        cost = exact(cost, "cost")
        section = self.value_section(cost)
        return None if section is None else World(section.lower, cost)

    def threshold_witness(self, theta) -> World | None:
        theta = exact(theta, "theta")
        projection = self.threshold_projection()
        if projection is None or not projection.contains(theta):
            return None
        cost = max(self.effective_band.lower, theta)
        return World(cost - theta, cost)

    def with_observation(self, observation: Observation) -> JointSet:
        return JointSet(self.band, (*self.observations, observation), self.measurements)

    def measure_cost(self, reading, error) -> JointSet:
        return JointSet(self.band, self.observations,
                        (*self.measurements, CostMeasurement(reading, error)))

    def varying_cost_projection(self) -> Interval | None:
        """Alternative assumption: each context may use its own cost.

        All costs lie in the same effective band.  Sharedness is dropped,
        so an observation-order reversal need not be contradictory.
        """
        if self.effective_band is None:
            return None
        return _value_bounds(self.effective_band, self.lower_threshold, self.upper_threshold)


def identify(band: CostBand, observations: Iterable[Observation] = ()) -> JointSet:
    return JointSet(band, observations)


def varying_cost_values(band: CostBand, observations: Iterable[Observation] = ()) -> Interval | None:
    return JointSet(band, observations).varying_cost_projection()


def admissible(world: World, band: CostBand) -> bool:
    _band(band)
    if not isinstance(world, World):
        raise ValueError("world must be a World")
    return world.value >= 0 and band.lower <= world.cost <= band.upper


def utility_difference(world: World, return_value) -> Fraction:
    """The literal D-minus-N utility at any real-valued return.

    Negative returns are useful for stating the stronger invariance result;
    observed inputs and the intervention design remain nonnegative.
    """
    if not isinstance(world, World):
        raise ValueError("world must be a World")
    return exact(return_value, "return_value") - world.cost + world.value


def world_support(world: World, return_value) -> frozenset[str]:
    margin = utility_difference(world, return_value)
    return frozenset(("D", "N")) if margin == 0 else frozenset(("D",) if margin > 0 else ("N",))


def translate_world(world: World, shift, band: CostBand) -> World:
    """Shift c and v equally, requiring both worlds to remain admissible."""
    shift = exact(shift, "shift")
    if not admissible(world, band):
        raise ValueError("the original world is not admissible in the supplied band")
    translated = World(world.value + shift, world.cost + shift)
    if not admissible(translated, band):
        raise ValueError("the translated world is not admissible in the supplied band")
    return translated


def type_support(band: CostBand, value, return_value) -> frozenset[str]:
    """Possible actions for one value, taking a union over admissible costs."""
    _band(band)
    value, return_value = exact(value, "value"), exact(return_value, "return_value")
    if value < 0 or return_value < 0:
        raise ValueError("type values and intervention returns must be nonnegative")
    actions = set()
    if return_value - band.lower + value >= 0:
        actions.add("D")
    if return_value - band.upper + value <= 0:
        actions.add("N")
    return frozenset(actions)


def separation_window(band: CostBand, purpose_value="3/4") -> Interval | None:
    """Returns guaranteeing N for v=0 and D for v=p at every cost.

    The exact set is ``(b-p, a) intersect [0, infinity)``.  The upper
    endpoint is always open.  Zero is included exactly when b < p.  Ties
    at either strict boundary prevent guaranteed separation.
    """
    _band(band)
    purpose_value = exact(purpose_value, "purpose_value")
    if purpose_value <= 0:
        raise ValueError("purpose_value must be positive")
    boundary = band.upper - purpose_value
    lower = max(Fraction(0), boundary)
    if lower >= band.lower:
        return None
    return Interval(lower, band.lower, boundary < 0, False)


def equivalent_worlds(band: CostBand, purpose_value="3/4") -> tuple[World, World] | None:
    """Construct equal-threshold explanations exactly when band width >= p.

    These are alternative candidate worlds, not different technologies
    granted to competing types within one known world.
    """
    _band(band)
    purpose_value = exact(purpose_value, "purpose_value")
    if purpose_value <= 0:
        raise ValueError("purpose_value must be positive")
    if band.upper - band.lower < purpose_value:
        return None
    return World(Fraction(0), band.upper - purpose_value), World(purpose_value, band.upper)


def joint_json(joint: JointSet) -> dict:
    """Serialize original constraints, effective band, and exact projections."""
    if not isinstance(joint, JointSet):
        raise ValueError("joint must be a JointSet")

    def band_json(band):
        return None if band is None else {"lower": str(band.lower), "upper": str(band.upper), "budget": str(band.budget)}

    witness = joint.witness()
    return {
        "prior_cost_band": band_json(joint.band),
        "effective_cost_band": band_json(joint.effective_band),
        "observations": [{"return": str(o.return_value), "action": o.action} for o in joint.observations],
        "cost_measurements": [{"reading": str(m.reading), "absolute_error": str(m.error)} for m in joint.measurements],
        "threshold_constraints": {"lower": None if joint.lower_threshold is None else str(joint.lower_threshold),
                                  "upper": None if joint.upper_threshold is None else str(joint.upper_threshold)},
        "empty": joint.empty, "contradiction": joint.contradiction,
        "value_projection": interval_json(joint.value_projection()),
        "cost_projection": interval_json(joint.cost_projection()),
        "threshold_projection": interval_json(joint.threshold_projection()),
        "varying_cost_value_projection": interval_json(joint.varying_cost_projection()),
        "witness": None if witness is None else {"value": str(witness.value), "cost": str(witness.cost)},
    }
