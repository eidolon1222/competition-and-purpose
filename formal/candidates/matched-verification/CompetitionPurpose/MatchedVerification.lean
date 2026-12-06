import CompetitionPurpose.MixedRenewal

/-! Local arithmetic on the ordered sender path and receiver value.
The integer variables denote exact numerator units at common positive scales. -/
namespace CompetitionPurpose

def orderedSenderPath (aM aP scale : Int) : Prop :=
  (aM = 0 ∧ 0 ≤ aP ∧ aP ≤ scale) ∨ (aP = scale ∧ 0 ≤ aM ∧ aM ≤ scale)

def clearedPrevalence (aM aP prior total : Int) : Int :=
  (total-prior)*aM + prior*aP

/-- The CP007 best-response order puts the sender pair on the two
closed segments from (0,0) through (0,1) to (1,1). -/
theorem matched_ordered_sender_path (aM aP scale common units : Int)
    (hs : 0 < scale) (hu : 0 < units)
    (hm : mixedBinaryResponse aM scale (common-4*units))
    (hp : mixedBinaryResponse aP scale (common-units)) :
    orderedSenderPath aM aP scale := by
  have order := (mixed_actor_order aM aP scale common units hs hu hm hp).1
  unfold mixedBinaryResponse at hm hp
  unfold orderedSenderPath
  by_cases h : aM = 0
  · exact Or.inl ⟨h, hp.1, hp.2.1⟩
  · exact Or.inr ⟨order (by omega), hm.1, hm.2.1⟩

private theorem eq_of_pos_mul_eq (c a b : Int) (hc : 0 < c)
    (eq : c*a = c*b) : a = b := by
  by_cases h : a = b
  · exact h
  · by_cases less : a < b
    · have bad := Int.mul_lt_mul_of_pos_left less hc
      omega
    · have bad := Int.mul_lt_mul_of_pos_left (show b < a by omega) hc
      omega

/-- For a common interior prior, exact prevalence matching and exact
type-conditional delivery matching are equivalent on the ordered path. -/
theorem matched_prevalence_identifies_sender (aM aP bM bP scale prior total : Int)
    (hp : 0 < prior) (ht : prior < total)
    (ha : orderedSenderPath aM aP scale) (hb : orderedSenderPath bM bP scale) :
    clearedPrevalence aM aP prior total = clearedPrevalence bM bP prior total ↔
      aM = bM ∧ aP = bP := by
  have hc : 0 < total-prior := by omega
  constructor
  · intro eq
    unfold clearedPrevalence at eq
    rcases ha with ⟨hM, hP0, hP1⟩ | ⟨hP, hM0, hM1⟩ <;>
      rcases hb with ⟨kM, kP0, kP1⟩ | ⟨kP, kM0, kM1⟩
    · rw [hM, kM, Int.mul_zero, Int.zero_add, Int.zero_add] at eq
      exact ⟨hM.trans kM.symm, eq_of_pos_mul_eq _ _ _ hp eq⟩
    · rw [hM, kP, Int.mul_zero, Int.zero_add] at eq
      have lo := Int.mul_nonneg (show 0 ≤ total-prior by omega) kM0
      have hi := Int.mul_le_mul_of_nonneg_left hP1 (show 0 ≤ prior by omega)
      have x : (total-prior)*bM = (total-prior)*0 := by
        rw [Int.mul_zero]; omega
      exact ⟨hM.trans (eq_of_pos_mul_eq _ _ _ hc x).symm,
        (eq_of_pos_mul_eq _ _ _ hp (by omega : prior*aP = prior*scale)).trans kP.symm⟩
    · rw [hP, kM, Int.mul_zero, Int.zero_add] at eq
      have lo := Int.mul_nonneg (show 0 ≤ total-prior by omega) hM0
      have hi := Int.mul_le_mul_of_nonneg_left kP1 (show 0 ≤ prior by omega)
      have x : (total-prior)*aM = (total-prior)*0 := by
        rw [Int.mul_zero]; omega
      exact ⟨(eq_of_pos_mul_eq _ _ _ hc x).trans kM.symm,
        hP.trans (eq_of_pos_mul_eq _ _ _ hp (by omega : prior*bP = prior*scale)).symm⟩
    · rw [hP, kP] at eq
      exact ⟨eq_of_pos_mul_eq _ _ _ hc (by omega), hP.trans kP.symm⟩
  · rintro ⟨rfl, rfl⟩
    rfl

/-- Across receiver tie choices the realized term equals the same
positive-part value. It is scaled by the renewal probability denominator. -/
theorem matched_receiver_positive_part (q scale gap : Int)
    (hs : 0 < scale) (best : mixedBinaryResponse q scale gap) :
    q*gap = scale * max 0 gap := by
  rcases (mixed_response_closed_modes q scale gap hs).mp best with h | h | h
  · rw [h.1, Int.max_eq_left h.2, Int.zero_mul, Int.mul_zero]
  · rw [h.2.2, Int.max_self, Int.mul_zero, Int.mul_zero]
  · rw [h.1, Int.max_eq_right h.2]

/-- At fixed technology and prevalence the joint-mass gaps are fixed.
The sum of optimal receiver cash terms is consequently policy invariant. -/
theorem matched_receiver_cash_independent (qp qm rp rm scale plus minus : Int)
    (hs : 0 < scale)
    (hqp : mixedBinaryResponse qp scale plus) (hqm : mixedBinaryResponse qm scale minus)
    (hrp : mixedBinaryResponse rp scale plus) (hrm : mixedBinaryResponse rm scale minus) :
    qp*plus + qm*minus = rp*plus + rm*minus := by
  rw [matched_receiver_positive_part qp scale plus hs hqp,
    matched_receiver_positive_part qm scale minus hs hqm,
    matched_receiver_positive_part rp scale plus hs hrp,
    matched_receiver_positive_part rm scale minus hs hrm]

end CompetitionPurpose
