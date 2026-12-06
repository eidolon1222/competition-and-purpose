"""Exact inverse choice sets under deterministic, pure partner policies.

An interval has closed finite endpoints and an optional unbounded upper end.
The representation is a finite union of intervals in the real half-line, not
a grid over preference values.  Unknown policies are existential witnesses;
the context-combination functions make the order of quantifiers explicit.
Randomized continuations and expected-utility inversion under mixed policies
are outside this model; a realized response need not reveal its probability.
"""

from __future__ import annotations

from collections.abc import Iterable, Mapping, Sequence
from dataclasses import dataclass
from fractions import Fraction
from itertools import product

from .renewal import Schedule

MAX_INTERVALS = 20_000
MAX_CONTEXTS = 2_000
MAX_HYPOTHESES = 64
MAX_RATIONAL_BITS = 4_096
MAX_RATIONAL_CHARS = 512
MAX_DECIMAL_EXPONENT = 1_024


def exact(value, name: str = "value") -> Fraction:
    """Accept bounded exact rational input; floats and booleans are rejected.

    Limits protect exact arithmetic from huge integers and compact strings
    such as 1e1000000000.  They are resource limits, not preference bounds.
    """
    if isinstance(value, bool) or not isinstance(value, (str, int, Fraction)):
        raise ValueError(f"{name} must be an integer, rational string, or Fraction")
    if isinstance(value, str):
        if len(value) > MAX_RATIONAL_CHARS:
            raise ValueError(f"{name} exceeds {MAX_RATIONAL_CHARS} input characters")
        if "e" in value.lower():
            try:
                exponent = int(value.lower().rsplit("e", 1)[1])
            except ValueError as exc:
                raise ValueError(f"{name} must be an exact finite rational") from exc
            if abs(exponent) > MAX_DECIMAL_EXPONENT:
                raise ValueError(f"{name} exceeds the decimal-exponent resource limit")
    try:
        parsed = Fraction(value)
    except (ValueError, ZeroDivisionError, OverflowError) as exc:
        raise ValueError(f"{name} must be an exact finite rational") from exc
    if max(abs(parsed.numerator).bit_length(), parsed.denominator.bit_length()) > MAX_RATIONAL_BITS:
        raise ValueError(f"{name} exceeds the {MAX_RATIONAL_BITS}-bit exact-arithmetic limit")
    return parsed


@dataclass(frozen=True)
class Interval:
    """A closed interval in [0, infinity); None denotes an unbounded end."""

    lower: Fraction
    upper: Fraction | None = None

    def __post_init__(self) -> None:
        lower = exact(self.lower, "lower")
        upper = None if self.upper is None else exact(self.upper, "upper")
        if lower < 0 or (upper is not None and upper < lower):
            raise ValueError("interval endpoints must satisfy 0 <= lower <= upper")
        object.__setattr__(self, "lower", lower)
        object.__setattr__(self, "upper", upper)


ValueSet = tuple[Interval, ...]
EMPTY: ValueSet = ()
NONNEGATIVE: ValueSet = (Interval(Fraction(0)),)


def normalize(intervals: Iterable[Interval]) -> ValueSet:
    """Sort and merge overlapping or touching intervals, preserving gaps."""
    values = []
    try:
        iterator = iter(intervals)
    except TypeError as exc:
        raise ValueError("a value set must be an iterable of Interval objects") from exc
    for interval in iterator:
        if not isinstance(interval, Interval):
            raise ValueError("a value set must contain only Interval objects")
        if len(values) >= MAX_INTERVALS:
            raise ValueError(f"value set exceeds {MAX_INTERVALS} intervals")
        values.append(interval)
    values.sort(key=lambda i: (i.lower, i.upper is None, i.upper or Fraction(0)))
    merged: list[Interval] = []
    for interval in values:
        if not merged or (merged[-1].upper is not None and interval.lower > merged[-1].upper):
            merged.append(interval)
        else:
            previous = merged[-1]
            upper = (None if previous.upper is None or interval.upper is None
                     else max(previous.upper, interval.upper))
            merged[-1] = Interval(previous.lower, upper)
    return tuple(merged)


def union(*value_sets: Iterable[Interval]) -> ValueSet:
    """Existential union; the union of no sets is empty."""
    if len(value_sets) > MAX_CONTEXTS:
        raise ValueError(f"union exceeds {MAX_CONTEXTS} input value sets")
    return normalize(interval for values in value_sets for interval in normalize(values))


def intersection(*value_sets: Iterable[Interval]) -> ValueSet:
    """Conjunctive intersection; no constraints leave [0, infinity)."""
    if len(value_sets) > MAX_CONTEXTS:
        raise ValueError(f"intersection exceeds {MAX_CONTEXTS} input value sets")
    result = NONNEGATIVE
    # Validate all inputs even if an earlier input is empty.
    normalized = [normalize(values) for values in value_sets]
    for values in normalized:
        combined = []
        left = right = 0
        while left < len(result) and right < len(values):
            a, b = result[left], values[right]
            lower = max(a.lower, b.lower)
            upper = (b.upper if a.upper is None else a.upper if b.upper is None
                     else min(a.upper, b.upper))
            if upper is None or lower <= upper:
                combined.append(Interval(lower, upper))
            if a.upper is None and b.upper is None:
                break
            if b.upper is None or (a.upper is not None and a.upper <= b.upper):
                left += 1
            else:
                right += 1
        result = normalize(combined)
    return result


def contains(values: Iterable[Interval], value) -> bool:
    """Membership of an exact test value in the represented real-valued set."""
    value = exact(value)
    return any(i.lower <= value and (i.upper is None or value <= i.upper)
               for i in normalize(values))


def _action(action: str) -> None:
    if not isinstance(action, str) or action not in ("N", "D"):
        raise ValueError("action must be N or D")


def _response(response: str | None) -> None:
    if response is not None and (not isinstance(response, str) or response not in ("X", "R")):
        raise ValueError("response must be X, R, or None")


def known_values(delta, action: str, delivery_feasible: bool = True) -> ValueSet:
    """Invert a known material difference m(D)-m(N), retaining exact ties.

    An infeasible D observation is inconsistent.  If only N is feasible, it
    imposes no preference restriction and delta may be None (undefined).
    """
    _action(action)
    if type(delivery_feasible) is not bool:
        raise ValueError("delivery_feasible must be a boolean")
    if delta is not None:
        delta = exact(delta, "delta")
    elif delivery_feasible:
        raise ValueError("delta is required when both actions are feasible")
    if not delivery_feasible:
        return NONNEGATIVE if action == "N" else EMPTY
    threshold = -delta
    if action == "D":
        return (Interval(max(Fraction(0), threshold)),)
    return EMPTY if threshold < 0 else (Interval(Fraction(0), threshold),)


def _schedule(schedule: Schedule) -> None:
    if not isinstance(schedule, Schedule):
        raise ValueError("schedule must be a renewal.Schedule")
    # Schedule is reused as a data container.  Its existing constructor parses
    # inputs; at this boundary all arithmetic fields must actually be exact.
    for name in schedule.__dataclass_fields__:
        exact(getattr(schedule, name), name)
    if schedule.budget < 0 or schedule.cost <= 0:
        raise ValueError("budget must be nonnegative and delivery cost positive")


def credible_policies(schedule: Schedule) -> tuple[tuple[str, ...], ...]:
    """All pure partner best responses at feasible histories, independent of v."""
    _schedule(schedule)

    def choices(surplus: Fraction) -> tuple[str, ...]:
        if surplus == 0:
            return ("X", "R")
        return ("R",) if surplus > 0 else ("X",)

    surpluses = {"N": schedule.surplus_n, "D": schedule.surplus_d}
    return tuple(product(*(choices(surpluses[action]) for action in schedule.histories)))


def policy_for_ties(schedule: Schedule, after_n: str, after_d: str) -> tuple[str, ...]:
    """Apply a named tie convention; strict partner incentives override it."""
    _schedule(schedule)
    for response in (after_n, after_d):
        _response(response)
        if response is None:
            raise ValueError("a tie convention must specify X or R at both histories")
    conventions = {"N": after_n, "D": after_d}
    surpluses = {"N": schedule.surplus_n, "D": schedule.surplus_d}
    return tuple(conventions[action] if surpluses[action] == 0
                 else "R" if surpluses[action] > 0 else "X"
                 for action in schedule.histories)


@dataclass(frozen=True)
class PolicyWitness:
    """A credible observation-matching policy and its complete inverse set.

    Empty sets are retained so an optimality contradiction remains auditable.
    The policy is ordered by feasible histories; an absent D is not a tie.
    """

    policy: tuple[str, ...]
    delta: Fraction | None
    values: ValueSet
    action: str
    response: str
    actor_cash: Fraction
    partner_cash: Fraction


@dataclass(frozen=True)
class Compatibility:
    values: ValueSet
    witnesses: tuple[PolicyWitness, ...]
    status: str


def compatibility(schedule: Schedule, action: str, response: str | None = None,
                  *, policy: tuple[str, ...] | None = None) -> Compatibility:
    """Union inverse sets of all credible, pure observation-matching policies.

    response=None records an action-only observation.  Supplying a complete
    deterministic policy conditions on its off-path decision as well.  These
    sets do not cover randomized continuations or inverse expected utility
    from their realized responses.  Incorrect input raises ValueError; valid
    but impossible pure-policy observations return an empty set with an
    explicit feasibility, credibility, or optimality category.
    """
    _schedule(schedule)
    _action(action)
    _response(response)
    policies = credible_policies(schedule)
    if policy is not None:
        if not isinstance(policy, tuple) or policy not in policies:
            raise ValueError("policy must be a complete credible tuple over feasible histories")
        policies = (policy,)
    if action not in schedule.histories:
        return Compatibility(EMPTY, (), "infeasible_action")
    witnesses = []
    for candidate in policies:
        decisions = dict(zip(schedule.histories, candidate))
        observed_response = decisions[action]
        if response is not None and observed_response != response:
            continue
        cash_n = schedule.return_n if decisions["N"] == "R" else Fraction(0)
        feasible = "D" in decisions
        cash_d = ((schedule.return_d if decisions["D"] == "R" else Fraction(0))
                  - schedule.cost) if feasible else None
        delta = cash_d - cash_n if feasible else None
        values = known_values(delta, action, feasible)
        actor_cash = cash_n if action == "N" else cash_d
        surplus = schedule.surplus_n if action == "N" else schedule.surplus_d
        partner_cash = surplus if observed_response == "R" else Fraction(0)
        witnesses.append(PolicyWitness(candidate, delta, values, action,
                                       observed_response, actor_cash, partner_cash))
    values = union(*(w.values for w in witnesses))
    status = ("compatible" if values else "no_nonnegative_value" if witnesses
              else "incredible_response")
    return Compatibility(values, tuple(witnesses), status)


def _contexts(contexts: Sequence[Mapping[str, ValueSet]]) -> tuple[dict[str, ValueSet], ...]:
    if not isinstance(contexts, Sequence) or isinstance(contexts, (str, bytes)):
        raise ValueError("contexts must be a sequence of hypothesis mappings")
    if len(contexts) > MAX_CONTEXTS:
        raise ValueError(f"more than {MAX_CONTEXTS} contexts")
    parsed = []
    for context in contexts:
        if not isinstance(context, Mapping) or len(context) > MAX_HYPOTHESES:
            raise ValueError(f"each context must map at most {MAX_HYPOTHESES} hypotheses")
        if any(not isinstance(label, str) or not label for label in context):
            raise ValueError("hypothesis labels must be nonempty strings")
        parsed.append({label: normalize(values) for label, values in context.items()})
    return tuple(parsed)


def independent_contexts(contexts: Sequence[Mapping[str, ValueSet]]) -> ValueSet:
    """For every context there exists a compatible (context-specific) label."""
    parsed = _contexts(contexts)
    return intersection(*(union(*context.values()) for context in parsed))


def shared_contexts(contexts: Sequence[Mapping[str, ValueSet]]) -> ValueSet:
    """There exists one common label compatible in every context."""
    parsed = _contexts(contexts)
    if not parsed:
        return NONNEGATIVE
    labels = set(parsed[0]).intersection(*(set(context) for context in parsed[1:]))
    return union(*(intersection(*(context[label] for context in parsed)) for label in sorted(labels)))


def format_values(values: Iterable[Interval]) -> str:
    """Stable plain-text notation; infinity is not a finite numeric endpoint."""
    intervals = normalize(values)
    return " U ".join(f"[{i.lower},{i.upper}]" if i.upper is not None
                      else f"[{i.lower},inf)" for i in intervals) if intervals else "empty"


def values_json(values: Iterable[Interval]) -> list[dict[str, str | None]]:
    """Lossless JSON-compatible endpoints: strings and a null unbounded end."""
    return [{"lower": str(i.lower), "upper": None if i.upper is None else str(i.upper)}
            for i in normalize(values)]
