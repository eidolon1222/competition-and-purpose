"""Independent exact clipping on the normalized zero-, one- or two-cue box."""
from fractions import Fraction as F
from itertools import product


ZERO, ONE = F(0), F(1)
SQUARE = ((ZERO, ZERO), (ONE, ZERO), (ONE, ONE), (ZERO, ONE))


def affine(values):
    """Coefficients from values at (0,0), (1,0) and (0,1)."""
    origin, east, north = values
    return origin, east - origin, north - origin


def at(form, point):
    a, b, c = form
    x, y = point
    return a + b*x + c*y


def clip(vertices, halfspace):
    """Clip an ordered convex polygon, retaining points and collapsed segments."""
    out = []
    for i, current in enumerate(vertices):
        previous = vertices[i-1]
        left, right = at(halfspace, previous), at(halfspace, current)
        if (left < 0 < right) or (right < 0 < left):
            step = F(left, left - right)
            out.append(tuple(x + step*(y-x) for x, y in zip(previous, current)))
        if right >= 0:
            out.append(current)
    return tuple(dict.fromkeys(out))


def qualification(cash, paid):
    """Return max minimum paid mass on cash-feasible points and one violation.

    On the region where a given paid form is smallest the lower envelope is
    linear. Clipping and exact vertex evaluation also cover cash-feasible
    lines, points, and a tie along an entire edge.
    """
    if not cash or len(cash) != len(paid):
        raise ValueError("empty or inconsistent window collection")
    violation = next((p for p in SQUARE
                      if any(at(d, p) < 0 or at(q, p) <= 0
                             for d, q in zip(cash, paid))), None)
    domain = SQUARE
    for d in cash:
        domain = clip(domain, d)
    if not domain:
        return None, None, violation
    top = best = None
    for i, q in enumerate(paid):
        region = domain
        for k, other in enumerate(paid):
            if k != i:
                region = clip(region, tuple(a-b for a, b in zip(other, q)))
        for point in region:
            value = at(q, point)
            if top is None or value > top:
                top, best = value, point
    if top is None:
        raise AssertionError("all lower-envelope pieces vanished")
    if not all(at(d,best) >= 0 for d in cash) or min(at(q,best) for q in paid) != top:
        raise AssertionError("cash/paid optimum certificate failed")
    return top, best, violation


def status(admitted, violation):
    return "all" if admitted and not violation else "some" if admitted else "none"


def segments(raw):
    """Canonical union of closed rational intervals, retaining disconnections."""
    out = []
    for a, b in sorted(raw):
        if not out or a > out[-1][1]:
            out.append([a,b])
        elif b > out[-1][1]:
            out[-1][1] = b
    return out


def scalar_ranges(per_cell):
    return [segments(column) for column in zip(*per_cell)]


def aggregate_ranges(sources):
    result = []
    for k in range(5):
        parts = [[(lo*m, hi*m) for lo,hi in ranges[k]] for m,ranges in sources]
        result.append(segments([(sum(x[0] for x in word),sum(x[1] for x in word))
                                for word in product(*parts)]))
    return result
