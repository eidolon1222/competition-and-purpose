import CompetitionPurpose.Identification

/-!
# Identifying an intrinsic value with an unknown stable cost

All utility quantities are arbitrary integers in one supplied scale. The cost
band has a strictly positive lower endpoint and a common budget covering its
upper endpoint. Thus both actions are feasible in every candidate world. A
return observation is nonnegative, the known continuation gives D utility
`reward - cost + value`, and N gives zero. Ties retain both actions.

Theorems about finite lower/upper threshold bounds assume those bounds are
supplied; they do not implement finite-data extrema or infinite endpoints.
Universal invariance is algebra over every integer return, not a grid test.
No density of integer returns is assumed: a positive-width open probe window
need not contain an integer. Rational/real normalization and the Python
projection implementation remain outside the checked scope.
-/

namespace CompetitionPurpose

structure RobustCostBand where
  lower : Int
  upper : Int
  budget : Int
  positive : 0 < lower
  nonempty : lower ≤ upper
  funded : upper ≤ budget

structure RobustReturnObservation where
  reward : Nat
  deliver : Bool

def robustUtility (cost value reward : Int) (deliver : Bool) : Int :=
  if deliver then reward - cost + value else 0

def RobustBestChoice (cost value reward : Int) (deliver : Bool) : Prop :=
  ∀ alternative : Bool,
    robustUtility cost value reward alternative ≤ robustUtility cost value reward deliver

def RobustAdmissible (band : RobustCostBand) (value cost : Int) : Prop :=
  0 ≤ value ∧ band.lower ≤ cost ∧ cost ≤ band.upper ∧ cost ≤ band.budget

def RobustJointCompatible (band : RobustCostBand)
    (observations : List RobustReturnObservation) (value cost : Int) : Prop :=
  RobustAdmissible band value cost ∧
    ∀ observation ∈ observations,
      RobustBestChoice cost value observation.reward observation.deliver

/-- Every observed action imposes its inequality on the same cost and value.
The budget term follows from the funded cost band, so it is absent on the
right-hand side without having been discarded as an assumption. -/
theorem robust_joint_inversion (band : RobustCostBand)
    (observations : List RobustReturnObservation) (value cost : Int) :
    RobustJointCompatible band observations value cost ↔
      0 ≤ value ∧ band.lower ≤ cost ∧ cost ≤ band.upper ∧
        ∀ observation ∈ observations,
          if observation.deliver then cost - value ≤ observation.reward
          else (observation.reward : Int) ≤ cost - value := by
  have inverse (observation : RobustReturnObservation) :
      RobustBestChoice cost value observation.reward observation.deliver ↔
        if observation.deliver then cost - value ≤ observation.reward
        else (observation.reward : Int) ≤ cost - value := by
    cases h : observation.deliver <;>
      simp [RobustBestChoice, robustUtility, Bool.forall_bool, h] <;> omega
  simp only [RobustJointCompatible, RobustAdmissible, inverse]
  constructor
  · intro ⟨⟨nonnegative, lower, upper, _⟩, observations⟩
    exact ⟨nonnegative, lower, upper, observations⟩
  · intro ⟨nonnegative, lower, upper, observations⟩
    exact ⟨⟨nonnegative, lower, upper, Int.le_trans upper band.funded⟩, observations⟩

def RobustThresholdJoint (band : RobustCostBand)
    (lowerThreshold upperThreshold value cost : Int) : Prop :=
  RobustAdmissible band value cost ∧
    lowerThreshold ≤ cost - value ∧ cost - value ≤ upperThreshold

/-- Exact value, cost, and threshold projections when both threshold bounds
are finite. Inconsistent bounds stay empty; all displayed endpoints are closed.
The witnesses are integers in the same scale as the supplied parameters. -/
theorem robust_finite_projections (band : RobustCostBand)
    (lowerThreshold upperThreshold value cost threshold : Int) :
    ((∃ candidateCost,
      RobustThresholdJoint band lowerThreshold upperThreshold value candidateCost) ↔
      lowerThreshold ≤ upperThreshold ∧ 0 ≤ value ∧
        band.lower - upperThreshold ≤ value ∧ value ≤ band.upper - lowerThreshold) ∧
    ((∃ candidateValue,
      RobustThresholdJoint band lowerThreshold upperThreshold candidateValue cost) ↔
      lowerThreshold ≤ upperThreshold ∧ band.lower ≤ cost ∧ cost ≤ band.upper ∧
        lowerThreshold ≤ cost) ∧
    ((∃ candidateValue candidateCost,
      RobustThresholdJoint band lowerThreshold upperThreshold candidateValue candidateCost ∧
        candidateCost - candidateValue = threshold) ↔
      lowerThreshold ≤ threshold ∧ threshold ≤ upperThreshold ∧ threshold ≤ band.upper) := by
  have ordered := band.nonempty
  have funded := band.funded
  simp only [RobustThresholdJoint, RobustAdmissible]
  refine ⟨?_, ?_, ?_⟩
  · constructor
    · rintro ⟨candidateCost, ⟨nonnegative, lower, upper, _⟩, low, high⟩
      exact ⟨by omega, nonnegative, by omega, by omega⟩
    · rintro ⟨consistent, nonnegative, low, high⟩
      by_cases boundary : band.lower ≤ value + lowerThreshold
      · refine ⟨value + lowerThreshold, ⟨nonnegative, boundary, ?_, ?_⟩, ?_, ?_⟩ <;> omega
      · refine ⟨band.lower, ⟨nonnegative, by omega, ordered, ?_⟩, ?_, ?_⟩ <;> omega
  · constructor
    · rintro ⟨candidateValue, ⟨nonnegative, lower, upper, _⟩, low, high⟩
      exact ⟨by omega, lower, upper, by omega⟩
    · rintro ⟨consistent, lower, upper, low⟩
      refine ⟨cost - lowerThreshold, ⟨?_, lower, upper, ?_⟩, ?_, ?_⟩ <;> omega
  · constructor
    · rintro ⟨candidateValue, candidateCost,
        ⟨⟨nonnegative, _, upper, _⟩, low, high⟩, same⟩
      exact ⟨by omega, by omega, by omega⟩
    · rintro ⟨low, high, upper⟩
      refine ⟨band.upper - threshold, band.upper,
        ⟨⟨?_, ordered, by omega, funded⟩, ?_, ?_⟩, ?_⟩ <;> omega

/-- Shifting cost and value by the same amount preserves both action utilities
at every integer return, hence every choice support and finite record. Both
worlds are explicitly required to satisfy the same cost band and budget. -/
theorem robust_shift_invariance (band : RobustCostBand) (value cost shift : Int)
    (original : RobustAdmissible band value cost)
    (shifted : RobustAdmissible band (value + shift) (cost + shift)) :
    (∀ reward deliver,
      robustUtility (cost + shift) (value + shift) reward deliver =
        robustUtility cost value reward deliver) ∧
    (∀ reward deliver,
      RobustBestChoice (cost + shift) (value + shift) reward deliver ↔
        RobustBestChoice cost value reward deliver) ∧
    (∀ observations,
      RobustJointCompatible band observations (value + shift) (cost + shift) ↔
        RobustJointCompatible band observations value cost) := by
  have utilities : ∀ reward deliver,
      robustUtility (cost + shift) (value + shift) reward deliver =
        robustUtility cost value reward deliver := by
    intro reward deliver
    cases deliver <;> simp [robustUtility] <;> omega
  have choices : ∀ reward deliver,
      RobustBestChoice (cost + shift) (value + shift) reward deliver ↔
        RobustBestChoice cost value reward deliver := by
    intro reward deliver
    simp only [RobustBestChoice, utilities]
  refine ⟨utilities, choices, ?_⟩
  intro observations
  simp only [RobustJointCompatible, original, shifted, true_and, choices]

def RobustSharedCompatible (band : RobustCostBand)
    (observations : List RobustReturnObservation) (value : Int) : Prop :=
  ∃ cost, RobustJointCompatible band observations value cost

def RobustVaryingCompatible (band : RobustCostBand)
    (observations : List RobustReturnObservation) (value : Int) : Prop :=
  0 ≤ value ∧ ∀ observation ∈ observations,
    ∃ cost, RobustAdmissible band value cost ∧
      RobustBestChoice cost value observation.reward observation.deliver

/-- A common admissible cost supplies a cost witness in each context. -/
theorem robust_shared_implies_varying (band : RobustCostBand)
    (observations : List RobustReturnObservation) (value : Int) :
    RobustSharedCompatible band observations value →
      RobustVaryingCompatible band observations value := by
  rintro ⟨cost, admissible, compatible⟩
  exact ⟨admissible.1, fun observation member =>
    ⟨cost, admissible, compatible observation member⟩⟩

def robustTwoObservations (returnN returnD : Nat) : List RobustReturnObservation :=
  [⟨returnN, false⟩, ⟨returnD, true⟩]

/-- One N and one D give the same outer value bounds in either model. A
shared cost additionally requires returnN <= returnD. Order-consistent
records therefore have identical value projections in the two models. -/
theorem robust_two_observation_models (band : RobustCostBand)
    (returnN returnD : Nat) (value : Int) :
    (RobustSharedCompatible band (robustTwoObservations returnN returnD) value ↔
      (returnN : Int) ≤ returnD ∧ 0 ≤ value ∧
        band.lower - returnD ≤ value ∧ value ≤ band.upper - returnN) ∧
    (RobustVaryingCompatible band (robustTwoObservations returnN returnD) value ↔
      0 ≤ value ∧ band.lower - returnD ≤ value ∧ value ≤ band.upper - returnN) := by
  have common : RobustSharedCompatible band (robustTwoObservations returnN returnD) value ↔
      ∃ cost, RobustThresholdJoint band returnN returnD value cost := by
    unfold RobustSharedCompatible
    apply exists_congr
    intro cost
    simp [RobustJointCompatible, robustTwoObservations, RobustThresholdJoint,
      RobustAdmissible, RobustBestChoice, robustUtility, Bool.forall_bool] <;> omega
  constructor
  · exact common.trans (robust_finite_projections band returnN returnD value 0 0).1
  · have ordered := band.nonempty
    have funded := band.funded
    simp [RobustVaryingCompatible, robustTwoObservations]
    intro nonnegative
    constructor
    · rintro ⟨⟨costN, admissibleN, choiceN⟩,
        ⟨costD, admissibleD, choiceD⟩⟩
      have lower := admissibleD.2.1
      have upper := admissibleN.2.2.1
      simp [RobustBestChoice, robustUtility, Bool.forall_bool] at choiceN choiceD
      exact ⟨by omega, by omega⟩
    · rintro ⟨low, high⟩
      refine ⟨⟨band.upper, ?_, ?_⟩, ⟨band.lower, ?_, ?_⟩⟩
      · exact ⟨nonnegative, ordered, by omega, funded⟩
      · simp [RobustBestChoice, robustUtility, Bool.forall_bool]
        omega
      · exact ⟨nonnegative, by omega, ordered, by omega⟩
      · simp [RobustBestChoice, robustUtility, Bool.forall_bool]
        omega

/-- The protocol's cost band [1/4,1] and budget 2 at scale twenty. -/
def robustIdentificationReferenceBand : RobustCostBand :=
  ⟨5, 20, 40, by decide, by decide, by decide⟩

/-- D at 1/5 and N at 3/10 are inconsistent with any shared cost.
Context-specific costs instead allow exactly the scaled values [1,14]. -/
theorem robust_reversed_record (value : Int) :
    ¬ RobustSharedCompatible robustIdentificationReferenceBand
      (robustTwoObservations 6 4) value ∧
    (RobustVaryingCompatible robustIdentificationReferenceBand
      (robustTwoObservations 6 4) value ↔ 1 ≤ value ∧ value ≤ 14) := by
  have models := robust_two_observation_models robustIdentificationReferenceBand 6 4 value
  rw [models.1, models.2]
  simp [robustIdentificationReferenceBand] <;> omega

def RobustStrictSeparation (band : RobustCostBand) (purpose reward : Int) : Prop :=
  0 ≤ reward ∧
    (∀ cost, band.lower ≤ cost → cost ≤ band.upper →
      robustUtility cost 0 reward true < robustUtility cost 0 reward false) ∧
    (∀ cost, band.lower ≤ cost → cost ≤ band.upper →
      robustUtility cost purpose reward false < robustUtility cost purpose reward true)

/-- A supplied nonnegative integer probe strictly separates value zero from
value purpose at every admissible cost exactly inside the open cutoff window.
The width inequality is necessary; no integer-density converse is asserted. -/
theorem robust_strict_separation_bounds (band : RobustCostBand) (purpose reward : Int) :
    (RobustStrictSeparation band purpose reward ↔
      0 ≤ reward ∧ band.upper - purpose < reward ∧ reward < band.lower) ∧
    (RobustStrictSeparation band purpose reward → band.upper - band.lower < purpose) := by
  have ordered := band.nonempty
  have bounds : RobustStrictSeparation band purpose reward ↔
      0 ≤ reward ∧ band.upper - purpose < reward ∧ reward < band.lower := by
    constructor
    · rintro ⟨nonnegative, material, intrinsic⟩
      have materialEnd := material band.lower (by omega) ordered
      have intrinsicEnd := intrinsic band.upper ordered (by omega)
      simp only [robustUtility, if_true, Bool.false_eq_true, if_false] at materialEnd intrinsicEnd
      exact ⟨nonnegative, by omega, by omega⟩
    · rintro ⟨nonnegative, purposeBound, materialBound⟩
      refine ⟨nonnegative, ?_, ?_⟩
      · intro cost lower upper
        simp only [robustUtility, if_true, Bool.false_eq_true, if_false]
        omega
      · intro cost lower upper
        simp only [robustUtility, if_true, Bool.false_eq_true, if_false]
        omega
  refine ⟨bounds, ?_⟩
  intro separated
  have window := bounds.mp separated
  omega

/-- If the band is wide enough for a positive value gap, two distinct,
affordable costs give identical utilities/choice supports at every return.
They also explain exactly the same finite records. -/
theorem robust_equivalent_worlds (band : RobustCostBand) (purpose : Int)
    (positive : 0 < purpose) (wide : purpose ≤ band.upper - band.lower) :
    ∃ materialCost purposeCost,
      RobustAdmissible band 0 materialCost ∧ RobustAdmissible band purpose purposeCost ∧
      materialCost ≠ purposeCost ∧
      (∀ reward deliver,
        RobustBestChoice purposeCost purpose reward deliver ↔
          RobustBestChoice materialCost 0 reward deliver) ∧
      (∀ observations,
        RobustJointCompatible band observations purpose purposeCost ↔
          RobustJointCompatible band observations 0 materialCost) := by
  have ordered := band.nonempty
  have funded := band.funded
  have material : RobustAdmissible band 0 band.lower := by
    unfold RobustAdmissible
    omega
  have intrinsic : RobustAdmissible band purpose (band.lower + purpose) := by
    unfold RobustAdmissible
    omega
  have invariance := robust_shift_invariance band 0 band.lower purpose material (by
    simpa only [Int.zero_add] using intrinsic)
  refine ⟨band.lower, band.lower + purpose, material, intrinsic, ?_, ?_, ?_⟩
  · omega
  · simpa only [Int.zero_add] using invariance.2.1
  · simpa only [Int.zero_add] using invariance.2.2

/-- Even a nondegenerate cost band can point-identify value zero: N at the
upper cost endpoint forces that cost and zero intrinsic value. -/
theorem robust_singleton_at_upper_cost (band : RobustCostBand) (value cost : Int) :
    RobustJointCompatible band [⟨band.upper.toNat, false⟩] value cost ↔
      value = 0 ∧ cost = band.upper := by
  have ordered := band.nonempty
  have positive := band.positive
  have endpoint : (band.upper.toNat : Int) = band.upper :=
    Int.toNat_of_nonneg (by omega)
  rw [robust_joint_inversion]
  simp [endpoint]
  omega

/-- Nonnegative returns cannot distinguish strictly negative thresholds:
each such world has strict-D support everywhere. At threshold zero, return
zero instead retains both actions; the boundary is not silently discarded. -/
theorem robust_nonnegative_return_support (band : RobustCostBand) (value cost : Int)
    (admissible : RobustAdmissible band value cost) :
    (cost - value < 0 → ∀ reward : Nat,
      robustUtility cost value reward false < robustUtility cost value reward true ∧
      RobustJointCompatible band [⟨reward, true⟩] value cost ∧
      ¬ RobustJointCompatible band [⟨reward, false⟩] value cost) ∧
    (cost - value = 0 →
      RobustJointCompatible band [⟨0, false⟩] value cost ∧
      RobustJointCompatible band [⟨0, true⟩] value cost) := by
  constructor
  · intro negative reward
    simp [RobustJointCompatible, admissible, RobustBestChoice, robustUtility,
      Bool.forall_bool]
    omega
  · intro zero
    simp [RobustJointCompatible, admissible, RobustBestChoice, robustUtility,
      Bool.forall_bool]
    omega

end CompetitionPurpose
