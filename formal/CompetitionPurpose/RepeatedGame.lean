import Std

/-!
# A concrete coordination problem

This is the project's illustrative 3/5/0/1 payoff table, not a payoff table
empirically estimated from companies or attributed to Nick Land.
-/

namespace CompetitionPurpose

inductive Action where
  | coordinate
  | race
  deriving DecidableEq, Repr

def payoff : Action → Action → Nat
  | .coordinate, .coordinate => 3
  | .coordinate, .race => 0
  | .race, .coordinate => 5
  | .race, .race => 1

/-- Racing is a strictly better one-shot response to either opponent action. -/
theorem racing_strictly_dominates (other : Action) :
    payoff .coordinate other < payoff .race other := by
  cases other <;> decide

/-- Nevertheless both actors prefer mutual coordination to mutual racing. -/
theorem mutual_coordination_is_better :
    payoff .race .race < payoff .coordinate .coordinate := by
  decide

/-- Cleared-denominator grim-trigger incentive condition for discount
`numerator / denominator`. For the interpretation as a discounted game,
require `numerator < denominator` and `0 < denominator`.

The handwritten derivation starts with
`3/(1-delta) >= 5 + delta/(1-delta)` and obtains
`5*q <= 3*q + 4*p`. This theorem verifies its exact integer boundary.
It does not itself construct an infinite game or prove subgame perfection. -/
theorem grim_trigger_boundary (numerator denominator : Nat) :
    5 * denominator ≤ 3 * denominator + 4 * numerator ↔
      denominator ≤ 2 * numerator := by
  omega

/-- The half-discount boundary satisfies the weak incentive condition. -/
theorem half_discount_satisfies_condition :
    5 * (2 : Nat) ≤ 3 * 2 + 4 * 1 := by
  decide

end CompetitionPurpose
