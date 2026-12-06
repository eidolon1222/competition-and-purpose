import CompetitionPurpose.NoisyRenewal
namespace CompetitionPurpose

/-- An endpoint commits to a single action; interior mixing requires indifference. -/
def mixedBinaryResponse (a scale gap : Int) : Prop :=
  0 ≤ a ∧ a ≤ scale ∧ (a = 0 → gap ≤ 0) ∧
    (a = scale → 0 ≤ gap) ∧ (0 < a → a < scale → gap = 0)

theorem mixed_response_closed_modes (a scale gap : Int) (hs : 0 < scale) :
    mixedBinaryResponse a scale gap ↔
      (a = 0 ∧ gap ≤ 0) ∨ (0 ≤ a ∧ a ≤ scale ∧ gap = 0) ∨
        (a = scale ∧ 0 ≤ gap) := by
  unfold mixedBinaryResponse
  omega

/-- Posterior-half comparisons written as prevalence/cutoff comparisons. -/
theorem mixed_cutoff_receiver_sign (m mass h f s : Int) :
    (m*h - (mass-m)*f = m*(h+f) - mass*f) ∧
    (m*(s-h) - (mass-m)*(s-f) = m*(2*s-h-f) - mass*(s-f)) := by
  simp only [Int.sub_mul, Int.mul_sub, Int.mul_add]
  have hs : m * (2*s) = 2*(m*s) := by
    rw [← Int.mul_assoc, Int.mul_comm m 2, Int.mul_assoc]
  rw [hs]
  omega

/-- The two positive cutoff denominators preserve cross-product order. -/
theorem mixed_cutoff_order (h f s : Int)
    (hh : 0 < h) (hf : 0 < f) (hhs : h < s) (hfs : f < s) :
    let a := f*(2*s-h-f)
    let b := (s-f)*(h+f)
    0 < h+f ∧ 0 < 2*s-h-f ∧
      (a < b ↔ f < h) ∧ (a = b ↔ h = f) ∧ (b < a ↔ h < f) := by
  dsimp only
  have pos : 0 < s := by omega
  have identity : (s-f)*(h+f) - f*(2*s-h-f) = s*(h-f) := by
    simp only [Int.sub_mul, Int.mul_sub, Int.mul_add]
    have hs : f * (2*s) = 2*(f*s) := by
      rw [← Int.mul_assoc, Int.mul_comm f 2, Int.mul_assoc]
    rw [hs, Int.mul_comm f s]
    omega
  rw [Int.mul_sub s h f] at identity
  have order (x y : Int) : s*x < s*y ↔ x < y := by
    constructor
    · intro lt
      by_cases h : x < y
      · exact h
      · have g := Int.mul_le_mul_of_nonneg_left (show y ≤ x by omega) (show 0 ≤ s by omega)
        omega
    · exact fun lt => Int.mul_lt_mul_of_pos_left lt pos
  have forward := order f h
  have reverse := order h f
  omega

/-- The common term is in quarter-utility units. Both types cannot mix
strictly, and delivery by M with positive probability forces P to deliver. -/
theorem mixed_actor_order (aM aP scale common units : Int)
    (hs : 0 < scale) (hu : 0 < units)
    (hm : mixedBinaryResponse aM scale (common-4*units))
    (hp : mixedBinaryResponse aP scale (common-units)) :
    (0 < aM → aP = scale) ∧ (aP < scale → aM = 0) ∧
      ¬ (0 < aM ∧ aM < scale ∧ 0 < aP ∧ aP < scale) := by
  rw [mixed_response_closed_modes _ _ _ hs] at hm hp
  omega

/-- Clear signal, response, and quarter-utility denominators. -/
def mixedActorGap (h f signalScale qPlus qMinus responseScale reward4 value4 : Int) : Int :=
  reward4*(h-f)*(qPlus-qMinus) - signalScale*responseScale*(4-value4)

/-- The gap really is the difference of the expected renewal masses
times reward, minus the delivery price net of intrinsic value. -/
theorem mixed_actor_gap_from_joint_mass (h f s qp qm t r v : Int) :
    r*(h*qp + (s-h)*qm) - s*t*(4-v) - r*(f*qp + (s-f)*qm) =
      mixedActorGap h f s qp qm t r v := by
  unfold mixedActorGap
  simp only [Int.sub_mul, Int.mul_sub, Int.mul_add, Int.mul_assoc]
  omega

/-- Apply the order result to the common reward and any in-range signal
and response policy represented at positive scales. -/
theorem mixed_actor_order_cleared (aM aP aScale h f s qp qm t r : Int)
    (ha : 0 < aScale) (hs : 0 < s) (ht : 0 < t)
    (hm : mixedBinaryResponse aM aScale (mixedActorGap h f s qp qm t r 0))
    (hp : mixedBinaryResponse aP aScale (mixedActorGap h f s qp qm t r 3)) :
    (0 < aM → aP = aScale) ∧ (aP < aScale → aM = 0) ∧
      ¬ (0 < aM ∧ aM < aScale ∧ 0 < aP ∧ aP < aScale) := by
  have hu := Int.mul_pos hs ht
  simp only [mixedActorGap, Int.sub_zero] at hm
  rw [Int.mul_comm (s*t) 4] at hm
  have he : (4 : Int)-3 = 1 := by omega
  simp only [mixedActorGap, he, Int.mul_one] at hp
  exact mixed_actor_order aM aP aScale (r*(h-f)*(qp-qm)) (s*t) ha hu hm (by simpa using hp)

/-- At r=4 both the partial-delivery profile and the no-delivery profile
satisfy all four local best responses. Each type has weight 1/2. -/
theorem mixed_r4_two_witnesses :
    let m := (1 : Int) + 2
    let no := 4-m
    let dPlus := m*3
    let nPlus := no*1
    let dMinus := m*1
    let nMinus := no*3
    (dPlus = 9 ∧ dPlus+nPlus = 10 ∧ dMinus = 3 ∧ dMinus+nMinus = 6) ∧
    mixedActorGap 3 1 4 2 1 2 16 0 = 0 ∧
    0 < mixedActorGap 3 1 4 2 1 2 16 3 ∧
    mixedBinaryResponse 1 2 (mixedActorGap 3 1 4 2 1 2 16 0) ∧
    mixedBinaryResponse 2 2 (mixedActorGap 3 1 4 2 1 2 16 3) ∧
    mixedBinaryResponse 2 2 (dPlus-nPlus) ∧
    mixedBinaryResponse 1 2 (dMinus-nMinus) ∧
    mixedBinaryResponse 0 2 (mixedActorGap 3 1 4 0 0 2 16 0) ∧
    mixedBinaryResponse 0 2 (mixedActorGap 3 1 4 0 0 2 16 3) ∧
    mixedBinaryResponse 0 2 (0*3-4*1) ∧
    mixedBinaryResponse 0 2 (0*1-4*3) := by
  unfold mixedBinaryResponse mixedActorGap
  omega

end CompetitionPurpose
