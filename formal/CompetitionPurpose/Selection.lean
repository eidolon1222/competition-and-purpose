import Std

/-!
# Finite-time selection with fixed growth factors

These are mathematical statements about a deliberately restricted model.
They are not assertions about actual artificial intelligence, capitalism,
or the validity of Nick Land's philosophy.

We use natural-number population weights and multipliers, and compare
normalized shares by cross-multiplication. No truncated natural-number
division is used. A common positive denominator can represent rational
growth factors without changing normalized shares (the bridge is explained
in docs/mathematical-results.md; that bridge is a handwritten argument).
-/

namespace CompetitionPurpose

/-- Unnormalized weight after `rounds` identical multiplication steps. -/
def population (initial multiplier : Nat) : Nat → Nat
  | 0 => initial
  | rounds + 1 => population initial multiplier rounds * multiplier

/-- The iteration and its closed form agree at every finite time. -/
theorem population_closed_form (initial multiplier rounds : Nat) :
    population initial multiplier rounds = initial * multiplier ^ rounds := by
  induction rounds with
  | zero => simp [population]
  | succ rounds ih =>
    simp only [population, ih, Nat.pow_succ]
    exact Nat.mul_assoc initial (multiplier ^ rounds) multiplier

/-- Positive initial weight and multiplier keep weight positive. -/
theorem population_positive {initial multiplier : Nat}
    (hi : 0 < initial) (hm : 0 < multiplier) (rounds : Nat) :
    0 < population initial multiplier rounds := by
  induction rounds with
  | zero => exact hi
  | succ rounds ih => exact Nat.mul_pos ih hm

/-- With equal initial weights, a larger multiplier never gives less weight. -/
theorem population_monotone_growth {a b : Nat} (hab : a ≤ b)
    (initial rounds : Nat) :
    population initial a rounds ≤ population initial b rounds := by
  induction rounds with
  | zero => exact Nat.le_refl initial
  | succ rounds ih => exact Nat.mul_le_mul ih hab

/-- A strict multiplier advantage gives a strict weight advantage after at
least one round, provided the common initial weight is positive. -/
theorem population_strict_growth {initial a b : Nat}
    (hi : 0 < initial) (hab : a < b) (rounds : Nat) :
    population initial a (rounds + 1) <
      population initial b (rounds + 1) := by
  have hb : 0 < b := Nat.lt_of_le_of_lt (Nat.zero_le a) hab
  have hp := population_positive hi hb rounds
  change population initial a rounds * a < population initial b rounds * b
  exact Nat.lt_of_le_of_lt
    (Nat.mul_le_mul_right a
      (population_monotone_growth (Nat.le_of_lt hab) initial rounds))
    (Nat.mul_lt_mul_of_pos_left hab hp)

/-- Equal growth preserves the cross-product expressing the initial ratio.
With positive weights, this is equivalent to unchanged relative shares. -/
theorem equal_growth_preserves_ratio (x y multiplier rounds : Nat) :
    population x multiplier rounds * y =
      population y multiplier rounds * x := by
  simp only [population_closed_form]
  ac_rfl

/-- A growth advantage increases the advantaged type's relative weight,
even when its initial weight differs from the other type's. This compares
ratios by cross-products and does not divide natural numbers. -/
theorem faster_growth_improves_relative_weight {x y a b : Nat}
    (hx : 0 < x) (hy : 0 < y) (hab : a < b) (rounds : Nat) :
    population y a (rounds + 1) * x <
      population x b (rounds + 1) * y := by
  calc
    population y a (rounds + 1) * x =
        population (x * y) a (rounds + 1) := by
      simp only [population_closed_form]
      ac_rfl
    _ < population (x * y) b (rounds + 1) :=
      population_strict_growth (Nat.mul_pos hx hy) hab rounds
    _ = population x b (rounds + 1) * y := by
      simp only [population_closed_form]
      ac_rfl

/-- One round of higher growth increases normalized share. The two sides
are the positive-denominator cross-products for
`x*b / (x*b + y*a) > x / (x+y)`.
Strict positivity of the updated denominator follows from these assumptions. -/
theorem higher_growth_increases_share {x y a b : Nat}
    (hx : 0 < x) (hy : 0 < y) (hab : a < b) :
    x * (x * b + y * a) < (x * b) * (x + y) := by
  have hprod : x * y * a < x * y * b :=
    Nat.mul_lt_mul_of_pos_left hab (Nat.mul_pos hx hy)
  calc
    x * (x * b + y * a) = x * x * b + x * y * a := by
      simp [Nat.mul_add, Nat.mul_assoc]
    _ < x * x * b + x * y * b := Nat.add_lt_add_left hprod _
    _ = (x * b) * (x + y) := by
      simp only [Nat.mul_add]
      ac_rfl

/-- A purely algebraic cost-benefit boundary. Terms are integer-scaled
quantities; applications additionally require positive growth factors.
The theorem does not show that a compensating benefit actually exists. -/
theorem benefit_exceeds_cost_iff_growth_advantage
    (baseline cost benefit : Int) :
    baseline < baseline - cost + benefit ↔ cost < benefit := by
  omega

/-- Equal cost and benefit imply equal growth; the converse also holds. -/
theorem benefit_equals_cost_iff_equal_growth
    (baseline cost benefit : Int) :
    baseline - cost + benefit = baseline ↔ benefit = cost := by
  omega

end CompetitionPurpose
