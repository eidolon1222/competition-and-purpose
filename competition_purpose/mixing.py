"""Exact mixed support of noisy renewal via products of compact polygons."""

from __future__ import annotations

from dataclasses import dataclass
from fractions import Fraction as F
from itertools import combinations, product

from .reputation import BINDING, INSTITUTIONS, COST, VALUES, Case

Point = tuple[F, F]
Plane = tuple[F, F, F]  # a*x + b*y <= c
Polygon = tuple[Point, ...]  # sorted vertices; geometry is their convex hull
Interval = tuple[F, F]

BOX: tuple[Plane, ...] = ((-1, 0, 0), (1, 0, 1), (0, -1, 0), (0, 1, 1))
MODES = (0, None, 1)  # None is entire [0,1] with exact indifference


@dataclass(frozen=True)
class Block:
    sender: Polygon      # (a_M, a_P)
    receiver: Polygon    # (q_+, q_-)


def _vertices(planes: tuple[Plane, ...]) -> Polygon:
    """All vertices of a compact half-plane intersection already bounded by BOX."""
    result = set()
    for (a, b, c), (d, e, f) in combinations(planes, 2):
        determinant = a*e - b*d
        if determinant:
            x, y = F(c*e - b*f, determinant), F(a*f - c*d, determinant)
            if all(g*x + h*y <= j for g, h, j in planes):
                result.add((x, y))
    return tuple(sorted(result))


def _fixed(mode, coordinate):
    if mode is None:
        return ()
    a, b = (1, 0) if coordinate == 0 else (0, 1)
    return ((a, b, mode), (-a, -b, -mode))


def _sign(mode, a, b, c):
    """For own action mode 0 / mix / 1, constrain opposite-side gap a*x+b*y−c."""
    upper, lower = (a, b, c), (-a, -b, -c)
    if mode == 0:
        return (upper,)
    if mode == 1:
        return (lower,)
    return (upper, lower)


def support(case: Case, institution: str) -> tuple[Block, ...]:
    """Full union of closed products, deduplicating only identical block geometry.

    Coordinates at zero/one are also allowed in the indifferent mode. Each
    block is all products of both convex hulls, not just listed vertex pairs.
    """
    if institution not in INSTITUTIONS:
        raise ValueError("invalid receiver institution")
    by_sender, receiver_regions = {}, {}
    slope = case.renewal_return * (case.hit - case.false_alarm)
    receiver_weights = []
    for h, f in ((case.hit, case.false_alarm), (1-case.hit, 1-case.false_alarm)):
        # Signed renewal numerator: (h+f)*[(1-pi)*a_M+pi*a_P]-f.
        receiver_weights.append(((1-case.prior_p)*(h+f), case.prior_p*(h+f), f))
    receiver_modes = ((1, 0),) if institution == BINDING else tuple(product(MODES, repeat=2))
    blocks = {}
    for sm in product(MODES, repeat=2):
        sf = tuple(p for i, mode in enumerate(sm) for p in _fixed(mode, i))
        sender_gaps = tuple(p for mode, value in zip(sm, VALUES) for p in _sign(mode, slope, -slope, COST-value))
        for rm in receiver_modes:
            rf = tuple(p for i, mode in enumerate(rm) for p in _fixed(mode, i))
            receiver_gaps = (() if institution == BINDING else tuple(
                p for i, mode in enumerate(rm) for p in _sign(mode, *receiver_weights[i])))
            sender = by_sender.get((sf, receiver_gaps))
            if sender is None:
                sender = by_sender[sf, receiver_gaps] = _vertices(BOX + sf + receiver_gaps)
            if not sender:
                continue
            rk = (rf, sender_gaps)
            receiver = receiver_regions.get(rk)
            if receiver is None:
                receiver = receiver_regions[rk] = _vertices(BOX + rf + sender_gaps)
            if receiver:
                block = Block(sender, receiver)
                blocks[block] = None
    return tuple(sorted(blocks, key=lambda b: (b.sender, b.receiver)))


def prevalence(case: Case, point: Point) -> F:
    return (1-case.prior_p)*point[0] + case.prior_p*point[1]


def joint(case: Case, a: Point):
    """Pairs (delivery mass, no-delivery mass) for positive then negative signal."""
    m = prevalence(case, a)
    return ((m*case.hit, (1-m)*case.false_alarm), (m*(1-case.hit), (1-m)*(1-case.false_alarm)))


def receiver_cash(case: Case, a: Point, q: Point) -> F:
    return sum((prob*(d-n) for prob, (d,n) in zip(q, joint(case, a))), F(0))


def sender_cash_utility(case: Case, a: Point, q: Point):
    def renew(p):
        return p*q[0] + (1-p)*q[1]
    cash = tuple(case.renewal_return*(p*renew(case.hit)+(1-p)*renew(case.false_alarm))-p*COST for p in a)
    return cash, tuple(c+p*v for c,p,v in zip(cash, a, VALUES))


def _range(values):
    seq = tuple(values)
    return min(seq), max(seq)


def prevalence_by_block(case: Case, block: Block) -> Interval:
    return _range(prevalence(case, a) for a in block.sender)


def merge_intervals(intervals) -> tuple[Interval, ...]:
    merged = []
    for low, high in sorted(intervals):
        if merged and low <= merged[-1][1]:
            merged[-1] = merged[-1][0], max(merged[-1][1], high)
        else:
            merged.append((low, high))
    return tuple(merged)


def prevalence_union(case: Case, blocks) -> tuple[Interval, ...]:
    return merge_intervals(prevalence_by_block(case, b) for b in blocks)


def receiver_cash_range(case: Case, blocks) -> Interval:
    # Multi-affine across the two hulls, so both global extrema occur at vertex pairs.
    return _range(receiver_cash(case, a, q) for b in blocks for a, q in product(b.sender, b.receiver))


def boolean_witnesses(blocks):
    """A box corner in a hull is necessarily a vertex; exact pure projection."""
    def boolean(p):
        return all(x in (0, 1) for x in p)
    return frozenset(("".join("D" if x else "N" for x in a), "".join("R" if x else "X" for x in q))
                     for b in blocks for a, q in product(b.sender, b.receiver) if boolean(a) and boolean(q))
