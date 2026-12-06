"""Exact incentive checks for an infinitely repeated prisoner's dilemma.

This module checks the specified grim-trigger strategy, not equilibrium
selection, learning, noisy monitoring, or endogenous institutional design.
"""

from dataclasses import dataclass
from fractions import Fraction

from .selection import rational


@dataclass(frozen=True)
class PrisonersDilemma:
    temptation: Fraction = Fraction(5)
    reward: Fraction = Fraction(3)
    punishment: Fraction = Fraction(1)
    sucker: Fraction = Fraction(0)

    def __post_init__(self) -> None:
        for name in ("temptation", "reward", "punishment", "sucker"):
            object.__setattr__(self, name, rational(getattr(self, name), name))
        if not self.temptation > self.reward > self.punishment > self.sucker:
            raise ValueError("payoffs must satisfy temptation > reward > punishment > sucker")

    @property
    def grim_trigger_threshold(self) -> Fraction:
        return (self.temptation - self.reward) / (self.temptation - self.punishment)

    def stage_best_response(self, opponent_action: str) -> str:
        """Defection strictly dominates under the validated stage-payoff order."""
        if opponent_action not in {"cooperate", "defect"}:
            raise ValueError("opponent_action must be cooperate or defect")
        return "defect"

    def cooperation_and_deviation_values(self, discount: Fraction) -> tuple[Fraction, Fraction]:
        delta = rational(discount, "discount")
        if not 0 <= delta < 1:
            raise ValueError("discount must lie in [0, 1)")
        cooperate = self.reward / (1 - delta)
        defect_once = self.temptation + delta * self.punishment / (1 - delta)
        return cooperate, defect_once

    def grim_trigger_supported(self, discount: Fraction) -> bool:
        cooperation, deviation = self.cooperation_and_deviation_values(discount)
        return cooperation >= deviation

