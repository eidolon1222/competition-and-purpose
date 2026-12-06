import CompetitionPurpose.StorageUpgrade

namespace CompetitionPurpose

/-- Ceiling of the exact rational share a/b of the pre-action budget A.
The theorems below require b > 0 and a ≤ b explicitly. -/
def proportionalFloor (a b budget : Nat) : Nat := (a * budget + (b - 1)) / b

/-- The ceiling and complementary floor always partition the budget. -/
theorem proportional_floor_partition (a b budget : Nat) (hb : 0 < b) (ha : a ≤ b) :
    proportionalFloor a b budget + ((b-a)*budget)/b = budget := by
  let c := (a * budget + (b - 1)) / b
  let f := ((b-a)*budget)/b
  have hc := (Nat.le_div_iff_mul_le hb).1 (Nat.le_refl c :
     c ≤ (a * budget + (b - 1)) / b)
  have hf := (Nat.le_div_iff_mul_le hb).1 (Nat.le_refl f :
     f ≤ ((b-a)*budget)/b)
  have hc' := (Nat.div_lt_iff_lt_mul hb).1 (Nat.lt_succ_self c :
     (a * budget + (b - 1)) / b < c+1)
  have hf' := (Nat.div_lt_iff_lt_mul hb).1 (Nat.lt_succ_self f :
     ((b-a)*budget)/b < f+1)
  simp only [Nat.succ_mul] at hc' hf'
  have hmass : a*budget + (b-a)*budget = budget*b := by
    rw [← Nat.add_mul, Nat.add_sub_of_le ha, Nat.mul_comm b budget]
  have hi : c+f ≤ budget := by
    have lt : (c+f)*b < (budget+1)*b := by
      simp only [Nat.add_mul, Nat.one_mul]
      omega
    exact Nat.le_of_lt_succ (Nat.lt_of_mul_lt_mul_right lt)
  have lo : budget ≤ c+f := by
    have lt : budget*b < (c+f+1)*b := by
      simp only [Nat.add_mul, Nat.one_mul]
      omega
    exact Nat.le_of_lt_succ (Nat.lt_of_mul_lt_mul_right lt)
  exact Nat.le_antisymm hi lo

/-- Exact retained-budget identity before any other optional action costs. -/
theorem proportional_retained_exact (a b budget : Nat) (hb : 0 < b) (ha : a ≤ b) :
    budget - proportionalFloor a b budget = ((b-a)*budget)/b := by
  have h := proportional_floor_partition a b budget hb ha
  exact Nat.sub_eq_of_eq_add (by simpa only [Nat.add_comm] using h.symm)

/-- Even if the dollar floor increases as resources accumulate, the budget
left after paying exactly the floor cannot shrink. -/
theorem proportional_retained_monotone (a b smaller larger : Nat)
    (hb : 0 < b) (ha : a ≤ b) (hle : smaller ≤ larger) :
    smaller - proportionalFloor a b smaller ≤ larger - proportionalFloor a b larger := by
  rw [proportional_retained_exact a b smaller hb ha, proportional_retained_exact a b larger hb ha]
  exact (Nat.le_div_iff_mul_le hb).2
    (Nat.le_trans ((Nat.le_div_iff_mul_le hb).1 (Nat.le_refl _))
      (Nat.mul_le_mul_left (b-a) hle))

/-- Reported denominator: available after maintenance including reserves, or
current net flow alone. Feasibility separately pays maintenance first. -/
def proportionalDenominator (availableBasis : Bool) (resources income maintenance : Nat) : Nat :=
  if availableBasis then resources + income - maintenance else income - maintenance

/-- Resource stream under common capability-dependent income, maintenance,
research and purchase schedules. The external goal rule can see current cash. -/
def proportionalResources (initial : Nat) (base : Option Nat) (extra price : Nat)
    (income maintenance research : Nat → Nat) (buy : Nat → Bool)
    (goal : Nat → Nat → Nat) : Nat → Nat
  | 0 => initial
  | t + 1 =>
      let r := proportionalResources initial base extra price income maintenance research buy goal t
      investmentResources (base.map (fun old => storageUpgradeCap old extra buy t)) r (income t)
        (maintenance t + storageUpgradeExpense research price buy t) (goal t r)

/-- At a fixed round, preserve optional actions and clipping while replacing
an affordable actual payment by the exact floor at a weakly larger store. -/
theorem proportional_floor_round_dominates (a b : Nat) (availableBasis : Bool)
    (small large income maintenance other goal : Nat) (cap : Option Nat)
    (hb : 0 < b) (ha : a ≤ b) (more : small ≤ large)
    (affordable : maintenance + other + goal ≤ small + income)
    (met : proportionalFloor a b (proportionalDenominator availableBasis small income maintenance) ≤ goal) :
    let exactGoal := proportionalFloor a b (proportionalDenominator availableBasis large income maintenance)
    maintenance + other + exactGoal ≤ large + income ∧
      investmentResources cap small income (maintenance + other) goal ≤
        investmentResources cap large income (maintenance + other) exactGoal := by
  cases availableBasis with
  | false =>
    exact investment_lower_goal_preserves_feasibility_and_resources cap
      large small income (maintenance + other) _ goal more met affordable
  | true =>
    have ready : small + income - maintenance ≤ large + income - maintenance := by omega
    have retain := proportional_retained_monotone a b _ _ hb ha ready
    have capLarge : proportionalFloor a b (large + income - maintenance) ≤
        large + income - maintenance := by
      calc
        _ ≤ _ + ((b-a)*(large+income-maintenance))/b := Nat.le_add_right _ _
        _ = _ := proportional_floor_partition a b _ hb ha
    simp only [proportionalDenominator, Bool.true_eq, if_true] at met ⊢
    cases cap <;> simp only [investmentResources, investmentLeftover] <;> omega

/-- The given actual spending trajectory is feasible and meets its floor.
Income and research schedules, hence the capability path, are held fixed
rather than solving capability transitions inside this resource model. -/
def ProportionalScheduleFeasible (a b : Nat) (availableBasis : Bool)
    (initial : Nat) (base : Option Nat) (extra price : Nat) (income maintenance research : Nat → Nat)
    (buy : Nat → Bool) (goal : Nat → Nat → Nat) (horizon : Nat) : Prop :=
  ∀ t, t < horizon →
    let r := proportionalResources initial base extra price income maintenance research buy goal t
    (buy t = true → storageUpgradeActive buy t = false) ∧
    maintenance t + storageUpgradeExpense research price buy t + goal t r ≤ r + income t ∧
    proportionalFloor a b (proportionalDenominator availableBasis r (income t) (maintenance t))
      ≤ goal t r

/-- Mimicking a feasible above-floor schedule with the exact floor at each
new state preserves affordability and never reduces terminal retained
resources. The same purchase sequence fixes its validity, activation dates,
and clipping, and common prescribed income/research hold capability fixed. -/
theorem proportional_exact_floor_schedule (a b : Nat) (availableBasis : Bool)
    (initial : Nat) (base : Option Nat) (extra price : Nat) (income maintenance research : Nat → Nat)
    (buy : Nat → Bool) (goal : Nat → Nat → Nat) (horizon : Nat)
    (hb : 0 < b) (ha : a ≤ b)
    (feasible : ProportionalScheduleFeasible a b availableBasis initial base extra price
      income maintenance research buy goal horizon) :
    let exactGoal := fun t r =>
      proportionalFloor a b (proportionalDenominator availableBasis r (income t) (maintenance t))
    ProportionalScheduleFeasible a b availableBasis initial base extra price
      income maintenance research buy exactGoal horizon ∧
    proportionalResources initial base extra price income maintenance research buy goal horizon ≤
      proportionalResources initial base extra price income maintenance research buy exactGoal horizon := by
  let exactGoal := fun t r =>
    proportionalFloor a b (proportionalDenominator availableBasis r (income t) (maintenance t))
  change ProportionalScheduleFeasible a b availableBasis initial base extra price
      income maintenance research buy exactGoal horizon ∧
    proportionalResources initial base extra price income maintenance research buy goal horizon ≤
      proportionalResources initial base extra price income maintenance research buy exactGoal horizon
  induction horizon with
  | zero =>
    exact ⟨fun _ h => by omega, Nat.le_refl initial⟩
  | succ t ih =>
    have prev := ih (fun r hr => feasible r (Nat.lt_trans hr (Nat.lt_succ_self t)))
    have current := feasible t (Nat.lt_succ_self t)
    have step := proportional_floor_round_dominates a b availableBasis _ _ (income t)
      (maintenance t) (storageUpgradeExpense research price buy t) _
      (base.map (fun old => storageUpgradeCap old extra buy t)) hb ha prev.2 current.2.1 current.2.2
    refine ⟨?_, step.2⟩
    intro r hr
    by_cases earlier : r < t
    · exact prev.1 r earlier
    · have eq : r = t := by omega
      subst r
      exact ⟨current.1, step.1, Nat.le_refl _⟩

end CompetitionPurpose
