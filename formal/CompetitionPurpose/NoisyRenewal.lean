import CompetitionPurpose.PartnerRenewal

/-! Conditional arithmetic for a two-signal reputation game. Probability
masses are denominator-cleared integers. Partner action is held fixed
across a unilateral actor deviation. No solver or equilibrium completeness
result is asserted. -/

namespace CompetitionPurpose

def noisyReceipts (renewPlus renewMinus : Bool) (plus scale : Int) : Int :=
  renewalReceipt renewPlus plus + renewalReceipt renewMinus (scale - plus)

/-- Scaled focal utility of the stated action against the stated policy.
Clearing the signal denominator multiplies delivery price and private
value, not just the cash payoff from renewal. -/
def noisyActorUtility (deliver renewPlus renewMinus : Bool)
    (hit falsePos scale reward cost value : Int) : Int :=
  reward * noisyReceipts renewPlus renewMinus (if deliver then hit else falsePos) scale -
    (if deliver then scale * cost else 0) +
    (if deliver then scale * value else 0)

def noisyDiscretionCredible (renew : Bool) (delivered nondelivered : Int) : Prop :=
  RenewalCredible renew (delivered - nondelivered)

/-- At either signal, the denominator is positive under interior conditional
signal rates and a nonnegative action split. Both pure pooling endpoints
are allowed. Inputs are common-denominator counts, not sample sizes. -/
theorem noisy_interior_both_signal_masses_positive
    (delivered nondelivered scale hit falsePos : Int)
    (hd : 0 ≤ delivered) (hn : 0 ≤ nondelivered) (total : 0 < delivered+nondelivered)
    (hpos : 0 < hit) (fpos : 0 < falsePos) (hbelow : hit < scale) (fbelow : falsePos < scale) :
    0 < delivered*hit + nondelivered*falsePos ∧
      0 < delivered*(scale-hit) + nondelivered*(scale-falsePos) := by
  have pos (u v : Int) (hu : 0 < u) (hv : 0 < v) :
      0 < delivered*u + nondelivered*v := by
    by_cases h : 0 < delivered
    · have a := Int.mul_pos h hu
      have b := Int.mul_nonneg hn (Int.le_of_lt hv)
      omega
    · have a := Int.mul_nonneg hd (Int.le_of_lt hu)
      have b := Int.mul_pos (show 0 < nondelivered by omega) hv
      omega
  exact ⟨pos hit falsePos hpos fpos, pos (scale-hit) (scale-falsePos) (by omega) (by omega)⟩

/-- Positive signal mass permits denominator clearing. Comparing the
delivered posterior with one half amounts to comparing twice its
numerator with total mass, equivalently delivered against nondelivered. -/
theorem noisy_receiver_bayes_sign (delivered nondelivered : Int) :
    (noisyDiscretionCredible true delivered nondelivered ↔
      delivered+nondelivered ≤ 2*delivered) ∧
    (noisyDiscretionCredible false delivered nondelivered ↔
      2*delivered ≤ delivered+nondelivered) ∧
    ((noisyDiscretionCredible true delivered nondelivered ∧
      noisyDiscretionCredible false delivered nondelivered) ↔ delivered = nondelivered) := by
  unfold noisyDiscretionCredible
  obtain ⟨hr, hd, ht⟩ := renewal_partner_response_sign (delivered-nondelivered)
  rw [hr, hd]
  refine ⟨?_, ?_, ?_⟩ <;> omega

/-- The expected material renewal difference before delivery price is
reward times the signal likelihood difference times the policy switch:
+ only contributes h−f, − only contributes f−h, and both/none give zero. -/
theorem noisy_policy_switch_gap (renewPlus renewMinus : Bool)
    (hit falsePos scale : Int) :
    noisyReceipts renewPlus renewMinus hit scale - noisyReceipts renewPlus renewMinus falsePos scale =
      if renewPlus = renewMinus then 0 else if renewPlus then hit-falsePos else falsePos-hit := by
  cases renewPlus <;> cases renewMinus <;> simp [noisyReceipts, renewalReceipt] <;> omega

/-- Under a common renewal reward and a fixed signal response rule, the
cleared utility contrast contains no type-specific material term. -/
theorem noisy_actor_cleared_delivery_gap (renewPlus renewMinus : Bool)
    (hit falsePos scale reward cost value : Int) :
    noisyActorUtility true renewPlus renewMinus hit falsePos scale reward cost value -
      noisyActorUtility false renewPlus renewMinus hit falsePos scale reward cost value =
      reward * (noisyReceipts renewPlus renewMinus hit scale - noisyReceipts renewPlus renewMinus falsePos scale) -
        scale * cost + scale * value := by
  simp [noisyActorUtility, Int.mul_sub]
  omega

/-- The shared cash reward plus type-specific value must exceed the cleared
price for strict delivery. At equality both actions tie. -/
theorem noisy_actor_strict_and_tied_delivery (renewPlus renewMinus : Bool)
    (hit falsePos scale reward cost value : Int) :
    let gain := reward * (noisyReceipts renewPlus renewMinus hit scale -
      noisyReceipts renewPlus renewMinus falsePos scale) + scale * value
    let uN := noisyActorUtility false renewPlus renewMinus hit falsePos scale reward cost value
    let uD := noisyActorUtility true renewPlus renewMinus hit falsePos scale reward cost value
    (uN < uD ↔ scale * cost < gain) ∧ (uN = uD ↔ scale * cost = gain) ∧
      (uD < uN ↔ gain < scale * cost) := by
  dsimp only
  have h := noisy_actor_cleared_delivery_gap renewPlus renewMinus hit falsePos scale reward cost value
  constructor
  · omega
  · constructor <;> omega

/-- Against a fixed common policy, the type with greater private delivery
value cannot best-respond by no delivery if the lower-value type can
best-respond by delivery. Positive scale preserves the strict wedge. -/
theorem noisy_reverse_separation_impossible (renewPlus renewMinus : Bool)
    (hit falsePos scale reward cost low high : Int)
    (positive : 0 < scale) (order : low < high)
    (lowChoosesD : noisyActorUtility false renewPlus renewMinus hit falsePos scale reward cost low ≤
      noisyActorUtility true renewPlus renewMinus hit falsePos scale reward cost low) :
    noisyActorUtility false renewPlus renewMinus hit falsePos scale reward cost high <
      noisyActorUtility true renewPlus renewMinus hit falsePos scale reward cost high := by
  have lo := noisy_actor_cleared_delivery_gap renewPlus renewMinus hit falsePos scale reward cost low
  have hi := noisy_actor_cleared_delivery_gap renewPlus renewMinus hit falsePos scale reward cost high
  have wedge := Int.mul_lt_mul_of_pos_left order positive
  omega

/-- In a delivery pool both signals contain only delivery mass; discretion
therefore renews at each. A type valuing delivery below cost can drop
delivery without losing renewal under that fixed response rule. -/
theorem noisy_delivery_pool_deviation
    (renewPlus renewMinus : Bool) (plusMass minusMass hit falsePos scale reward cost value : Int)
    (posPlus : 0 < plusMass) (posMinus : 0 < minusMass)
    (crediblePlus : noisyDiscretionCredible renewPlus plusMass 0)
    (credibleMinus : noisyDiscretionCredible renewMinus minusMass 0)
    (positive : 0 < scale) (subcost : value < cost) :
    renewPlus = true ∧ renewMinus = true ∧
      noisyActorUtility true renewPlus renewMinus hit falsePos scale reward cost value <
        noisyActorUtility false renewPlus renewMinus hit falsePos scale reward cost value := by
  have rp : renewPlus = true := by
    cases renewPlus
    · have bad := (noisy_receiver_bayes_sign plusMass 0).2.1.mp crediblePlus
      omega
    · rfl
  have rm : renewMinus = true := by
    cases renewMinus
    · have bad := (noisy_receiver_bayes_sign minusMass 0).2.1.mp credibleMinus
      omega
    · rfl
  refine ⟨rp, rm, ?_⟩
  have h := noisy_actor_cleared_delivery_gap renewPlus renewMinus hit falsePos scale reward cost value
  have mass : noisyReceipts renewPlus renewMinus hit scale -
      noisyReceipts renewPlus renewMinus falsePos scale = 0 := by
    rw [noisy_policy_switch_gap, rp, rm]
    simp
  rw [mass, Int.mul_zero] at h
  have wedge := Int.mul_lt_mul_of_pos_left subcost positive
  omega

/-- In a no-delivery pool both signals contain only nondelivery mass;
discretion declines at each. For any type valuing delivery below cost,
deviating cannot create a return under that fixed response rule. -/
theorem noisy_nondelivery_pool_no_deviation
    (renewPlus renewMinus : Bool) (plusMass minusMass hit falsePos scale reward cost value : Int)
    (posPlus : 0 < plusMass) (posMinus : 0 < minusMass)
    (crediblePlus : noisyDiscretionCredible renewPlus 0 plusMass)
    (credibleMinus : noisyDiscretionCredible renewMinus 0 minusMass)
    (positive : 0 < scale) (subcost : value < cost) :
    renewPlus = false ∧ renewMinus = false ∧
      noisyActorUtility true renewPlus renewMinus hit falsePos scale reward cost value <
        noisyActorUtility false renewPlus renewMinus hit falsePos scale reward cost value := by
  have rp : renewPlus = false := by
    cases renewPlus
    · rfl
    · have bad := (noisy_receiver_bayes_sign 0 plusMass).1.mp crediblePlus
      omega
  have rm : renewMinus = false := by
    cases renewMinus
    · rfl
    · have bad := (noisy_receiver_bayes_sign 0 minusMass).1.mp credibleMinus
      omega
  refine ⟨rp, rm, ?_⟩
  have h := noisy_actor_cleared_delivery_gap renewPlus renewMinus hit falsePos scale reward cost value
  have mass : noisyReceipts renewPlus renewMinus hit scale -
      noisyReceipts renewPlus renewMinus falsePos scale = 0 := by
    rw [noisy_policy_switch_gap, rp, rm]
    simp
  rw [mass, Int.mul_zero] at h
  have wedge := Int.mul_lt_mul_of_pos_left subcost positive
  omega

end CompetitionPurpose
