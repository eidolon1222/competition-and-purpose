"""Exact receiver purchase support with discretionary continuation in both arms."""

from __future__ import annotations

from dataclasses import dataclass
from fractions import Fraction as F
from functools import lru_cache
from itertools import product

from .mixing import Block, Interval, boolean_witnesses, merge_intervals, receiver_cash, support
from .reputation import DISCRETION, Case
from .selection import rational


@dataclass(frozen=True)
class Continuation:
    blocks: tuple[Block, ...]
    block_payoffs: tuple[Interval, ...]
    payoff_union: tuple[Interval, ...]
    pooling_no_delivery_decline: bool


@lru_cache(maxsize=256)
def continuation(case: Case) -> Continuation:
    blocks = support(case, DISCRETION)
    # This continuous multi-affine function fills each connected block's whole
    # image interval and reaches the endpoints at vertex pairs. It need not
    # fill the gaps between different blocks.
    ranges = []
    for block in blocks:
        values = [receiver_cash(case, a, q) for a,q in product(block.sender, block.receiver)]
        ranges.append((min(values), max(values)))
    return Continuation(blocks, tuple(ranges), merge_intervals(ranges),
                        ("NN", "XX") in boolean_witnesses(blocks))


def independent_differences(basic, confirming, fee):
    """Image of independent choices in two finite unions of closed intervals."""
    return merge_intervals((c0-b1-fee, c1-b0-fee)
                           for (b0,b1),(c0,c1) in product(basic, confirming))


@dataclass(frozen=True)
class Decision:
    feasible: bool
    increment_union: tuple[Interval, ...] | None

    @property
    def flags(self):
        intervals = self.increment_union
        if not self.feasible:
            return dict(
                strict_buy_possible=False, weak_buy_possible=False,
                strict_refusal_possible=False, weak_refusal_possible=False,
                exact_tie_possible=False, strictly_robust_buy=False, weakly_robust_buy=False,
                strictly_robust_refusal=False, weakly_robust_refusal=False, opposite_strict_choices_possible=False,
                refusal_only_feasible=True,
            )
        lo, hi = intervals[0][0], intervals[-1][1]
        return dict(
            strict_buy_possible=hi > 0, weak_buy_possible=hi >= 0,
            strict_refusal_possible=lo < 0, weak_refusal_possible=lo <= 0,
            exact_tie_possible=any(low <= 0 <= high for low,high in intervals),
            strictly_robust_buy=lo > 0, weakly_robust_buy=lo >= 0,
            strictly_robust_refusal=hi < 0, weakly_robust_refusal=hi <= 0,
            opposite_strict_choices_possible=lo < 0 < hi, refusal_only_feasible=False,
        )

    @property
    def status(self):
        if not self.feasible:
            return "purchase_infeasible"
        flags = self.flags
        if flags["strictly_robust_buy"]:
            return "strictly_robust_buy"
        if flags["strictly_robust_refusal"]:
            return "strictly_robust_refusal"
        if flags["opposite_strict_choices_possible"]:
            return "opposite_strict_choices"
        if flags["strict_buy_possible"]:
            return "buy_or_tie"
        if flags["strict_refusal_possible"]:
            return "refusal_or_tie"
        return "tie_only"


def compare(basic: Case, confirming: Case, fee, budget, *, matched_same_technology=False) -> Decision:
    """Compare two exact equilibrium-payoff sets, with a fee paid only for buy.

    The default permits independent continuation selection. The matched
    control pairs every equilibrium with itself and is available only when
    technologies are exactly equal. It imposes a common continuation and does
    not claim agents naturally select it. With an unaffordable fee no buy
    continuation is a feasible choice and the difference is undefined.
    """
    fee, budget = rational(fee, "fee"), rational(budget, "verifier_budget")
    if min(fee, budget) < 0:
        raise ValueError("fee and verifier budget must be nonnegative")
    if basic.prior_p != confirming.prior_p or basic.renewal_return != confirming.renewal_return:
        raise ValueError("continuations must match prior and renewal return")
    if matched_same_technology and basic != confirming:
        raise ValueError("matched continuation is defined only for identical technology")
    if fee > budget:
        return Decision(False, None)
    if matched_same_technology:
        return Decision(True, ((-fee,-fee),))
    return Decision(True, independent_differences(continuation(basic).payoff_union,
                                                  continuation(confirming).payoff_union, fee))
