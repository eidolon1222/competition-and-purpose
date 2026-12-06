import CompetitionPurpose.Investment

namespace CompetitionPurpose

/-- Status at the start of round t. Purchasing in t affects t+1, not t. -/
def storageUpgradeActive (buy : Nat → Bool) : Nat → Bool
  | 0 => false
  | t + 1 => storageUpgradeActive buy t || buy t

def storageUpgradeCap (base extra : Nat) (buy : Nat → Bool) (t : Nat) : Nat :=
  if storageUpgradeActive buy t then base + extra else base

def storageUpgradeExpense (expense : Nat → Nat) (price : Nat)
    (buy : Nat → Bool) (t : Nat) : Nat :=
  expense t + if buy t then price else 0

def storageUpgradeResources (initial base extra price : Nat)
    (income expense goal : Nat → Nat) (buy : Nat → Bool) : Nat → Nat
  | 0 => initial
  | t + 1 => investmentResources (some (storageUpgradeCap base extra buy t))
      (storageUpgradeResources initial base extra price income expense goal buy t)
      (income t) (storageUpgradeExpense expense price buy t) (goal t)

/-- All schedule payments are covered, and each scheduled purchase occurs
while the upgrade is still inactive. This is a fixed-schedule notion. -/
def StorageUpgradeFeasible (initial base extra price : Nat)
    (income expense goal : Nat → Nat) (buy : Nat → Bool) (horizon : Nat) : Prop :=
  ∀ t, t < horizon →
    (buy t = true → storageUpgradeActive buy t = false) ∧
    storageUpgradeExpense expense price buy t + goal t ≤
      storageUpgradeResources initial base extra price income expense goal buy t + income t

/-- A legal purchase leaves its own capacity at the old limit, and the next
period uses the upgraded limit. This includes a purchase in the last round. -/
theorem storage_purchase_activates_next_round
    (base extra t : Nat) (buy : Nat → Bool)
    (inactive : storageUpgradeActive buy t = false)
    (purchase : buy t = true) :
    storageUpgradeCap base extra buy t = base ∧
    storageUpgradeCap base extra buy (t + 1) = base + extra := by
  simp [storageUpgradeCap, storageUpgradeActive, inactive, purchase]

/-- The purchase price is charged against the same budget as maintenance,
research and goals. In the purchase round, discarded stock is measured under
the old cap, not the enlarged one. -/
theorem storage_purchase_round_accounting
    (initial base extra price t : Nat) (income expense goal : Nat → Nat)
    (buy : Nat → Bool)
    (feasible : StorageUpgradeFeasible initial base extra price income expense goal buy (t + 1))
    (purchase : buy t = true) :
    let r := storageUpgradeResources initial base extra price income expense goal buy t
    storageUpgradeResources initial base extra price income expense goal buy (t + 1) +
      investmentDiscarded (some base) r (income t) (expense t + price) (goal t) +
      expense t + price + goal t = r + income t := by
  have h := feasible t (Nat.lt_succ_self t)
  have old := (storage_purchase_activates_next_round base extra t buy (h.1 purchase) purchase).1
  have fee : storageUpgradeExpense expense price buy t = expense t + price := by
    simp [storageUpgradeExpense, purchase]
  have budget := investment_budget_conservation (some base)
    (storageUpgradeResources initial base extra price income expense goal buy t)
    (income t) (expense t + price) (goal t) (by simpa only [fee] using h.2)
  simpa only [storageUpgradeResources, old, fee, Nat.add_assoc] using budget

/-- At fixed income, research and purchase schedules, lowering goal spending
can only increase retained resources. Each path uses exactly the same capacity
in each round because start-of-round activation depends on purchases alone. -/
theorem storage_lower_goal_weakly_increases_resources
    (initial base extra price : Nat) (income expense lower upper : Nat → Nat)
    (buy : Nat → Bool) (horizon : Nat)
    (less : ∀ t, t < horizon → lower t ≤ upper t)
    (feasible : StorageUpgradeFeasible initial base extra price income expense upper buy horizon) :
    storageUpgradeResources initial base extra price income expense upper buy horizon ≤
      storageUpgradeResources initial base extra price income expense lower buy horizon := by
  induction horizon with
  | zero => exact Nat.le_refl initial
  | succ t ih =>
    have prev := ih
      (fun r hr => less r (Nat.lt_trans hr (Nat.lt_succ_self t)))
      (fun r hr => feasible r (Nat.lt_trans hr (Nat.lt_succ_self t)))
    exact (investment_lower_goal_preserves_feasibility_and_resources
      (some (storageUpgradeCap base extra buy t)) _ _ (income t)
      (storageUpgradeExpense expense price buy t) _ _ prev
      (less t (Nat.lt_succ_self t)) (feasible t (Nat.lt_succ_self t)).2).2

/-- In particular, replacing any feasible over-floor spending schedule by
the exact floor retains an affordable schedule, with the same one-time
purchase decision and activation dates. -/
theorem storage_goal_floor_mimic_feasible
    (initial base extra price floor : Nat) (income expense goal : Nat → Nat)
    (buy : Nat → Bool) (horizon : Nat)
    (meets : ∀ t, t < horizon → floor ≤ goal t)
    (feasible : StorageUpgradeFeasible initial base extra price income expense goal buy horizon) :
    StorageUpgradeFeasible initial base extra price income expense (fun _ => floor) buy horizon := by
  intro t ht
  have more := storage_lower_goal_weakly_increases_resources initial base extra price
    income expense (fun _ => floor) goal buy t
    (fun r hr => meets r (Nat.lt_trans hr ht))
    (fun r hr => feasible r (Nat.lt_trans hr ht))
  have pays := (feasible t ht).2
  have less := meets t ht
  refine ⟨(feasible t ht).1, ?_⟩
  change storageUpgradeExpense expense price buy t + floor ≤ _
  omega

/-- For an affordable purchase from a full store, only the part of its price
not covered by the current post-goal surplus depletes stored resources. -/
theorem storage_purchase_round_price_gap (base surplus price : Nat)
    (affordable : price ≤ base + surplus) :
    min base (base + surplus - price) = base - (price - surplus) := by
  omega

/-- Future rounds with constant nonnegative surplus and no further payments
other than the already-netted goal/maintenance. -/
def storageConstantSurplusPath (cap surplus initial : Nat) : Nat → Nat
  | 0 => initial
  | t + 1 => min cap (storageConstantSurplusPath cap surplus initial t + surplus)

/-- Once capacity is available, a constant surplus accumulates until the new
cap binds. The starting store must already be within capacity. -/
theorem storage_constant_surplus_closed (cap surplus initial rounds : Nat)
    (within : initial ≤ cap) :
    storageConstantSurplusPath cap surplus initial rounds =
      min cap (initial + rounds * surplus) := by
  induction rounds with
  | zero => simp [storageConstantSurplusPath, Nat.min_eq_right within]
  | succ rounds ih =>
    simp only [storageConstantSurplusPath, ih, Nat.succ_mul]
    omega

/-- In the isolated full-store world with positive added capacity and an
affordable purchase, the fixed purchase schedule beats never purchasing
(which ends at base) exactly if subsequent accumulation exceeds the purchase
price not absorbed by contemporaneous surplus. This is not an optimum proof. -/
theorem storage_fixed_purchase_strict_break_even (base extra surplus price rounds : Nat)
    (positive : 0 < extra) (affordable : price ≤ base + surplus) :
    base < storageConstantSurplusPath (base + extra) surplus
        (min base (base + surplus - price)) rounds ↔
      price - surplus < rounds * surplus := by
  rw [storage_constant_surplus_closed (base + extra) surplus
    (min base (base + surplus - price)) rounds (by omega)]
  rw [storage_purchase_round_price_gap base surplus price affordable]
  omega

/-- Equality in the same fixed-purchase comparison is the recovery boundary.
The strict condition on additional capacity rules out a trivial cap tie. -/
theorem storage_fixed_purchase_tie (base extra surplus price rounds : Nat)
    (positive : 0 < extra) (affordable : price ≤ base + surplus) :
    storageConstantSurplusPath (base + extra) surplus
        (min base (base + surplus - price)) rounds = base ↔
      price - surplus = rounds * surplus := by
  rw [storage_constant_surplus_closed (base + extra) surplus
    (min base (base + surplus - price)) rounds (by omega)]
  rw [storage_purchase_round_price_gap base surplus price affordable]
  omega

end CompetitionPurpose
