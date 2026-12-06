import CompetitionPurpose.PartnerRenewal

/-!
# Choice compatibility and a persistent unknown hypothesis

The preference value and the two material payoffs below are arbitrary integers
in a supplied common utility scale. A choice is compatible only if it is feasible
and weakly maximizes utility over the feasible menu. No delivery is always
feasible; delivery must be funded before any receipt. The inverse bounds retain
ties and restrict the preference to nonnegative values.

The generic quantifier result applies to any compatibility predicate. The
concrete example uses the two stipulated credible renewal hypotheses A and B
from CP-ID01, with all monetary amounts at scale four. Its value variable is
still an arbitrary integer, not a sampled finite grid. A bridge from these
integer statements to arbitrary rational or real preferences is not formalized
here. Nor are the Python interval algorithms or renewal-policy enumeration.
-/

namespace CompetitionPurpose

structure IdentificationObservation where
  liquid : Nat
  cost : Nat
  materialN : Int
  materialD : Int
  deliver : Bool

def identificationUtility (observation : IdentificationObservation)
    (action : Bool) (value : Int) : Int :=
  if action then observation.materialD + value else observation.materialN

def IdentificationFeasible (observation : IdentificationObservation)
    (action : Bool) : Prop :=
  action = false ∨ DeliveryAffordable observation.liquid observation.cost

/-- Observed choice, nonnegative preference, and all feasible deviations. -/
def IdentificationCompatible (observation : IdentificationObservation)
    (value : Int) : Prop :=
  0 ≤ value ∧ IdentificationFeasible observation observation.deliver ∧
    ∀ alternative : Bool, IdentificationFeasible observation alternative →
      identificationUtility observation alternative value ≤
        identificationUtility observation observation.deliver value

/-- Inverting utility optimality gives closed bounds. For N the upper bound
is conditional on D being feasible; for D feasibility is necessary. -/
theorem identification_choice_bounds (observation : IdentificationObservation)
    (value : Int) :
    IdentificationCompatible observation value ↔
      0 ≤ value ∧
        if observation.deliver then
          DeliveryAffordable observation.liquid observation.cost ∧
            -(observation.materialD - observation.materialN) ≤ value
        else
          DeliveryAffordable observation.liquid observation.cost →
            value ≤ -(observation.materialD - observation.materialN) := by
  by_cases funded : DeliveryAffordable observation.liquid observation.cost <;>
    cases h : observation.deliver <;>
    simp [IdentificationCompatible, IdentificationFeasible,
      identificationUtility, h, funded, Bool.forall_bool] <;> omega

/-- In the funded two-action menu, strict comparisons lie on opposite sides
of the inverse threshold; both observed actions are compatible exactly at a
nonnegative boundary value. -/
theorem identification_strict_and_tied_boundary
    (observation : IdentificationObservation) (value : Int)
    (funded : DeliveryAffordable observation.liquid observation.cost) :
    (identificationUtility observation false value <
        identificationUtility observation true value ↔
      -(observation.materialD - observation.materialN) < value) ∧
    (identificationUtility observation true value <
        identificationUtility observation false value ↔
      value < -(observation.materialD - observation.materialN)) ∧
    ((IdentificationCompatible { observation with deliver := false } value ∧
        IdentificationCompatible { observation with deliver := true } value) ↔
      0 ≤ value ∧ value = -(observation.materialD - observation.materialN)) := by
  rw [identification_choice_bounds, identification_choice_bounds]
  simp [identificationUtility, funded]
  omega

/-- An unaffordable delivery makes N compatible for every nonnegative value,
regardless of its counterfactual payoff. D itself is incompatible. -/
theorem identification_unaffordable_menu
    (observation : IdentificationObservation) (value : Int)
    (insufficient : observation.liquid < observation.cost) :
    (IdentificationCompatible { observation with deliver := false } value ↔
      0 ≤ value) ∧
    ¬ IdentificationCompatible { observation with deliver := true } value := by
  have unfunded : ¬ DeliveryAffordable observation.liquid observation.cost := by
    unfold DeliveryAffordable
    omega
  simp [identification_choice_bounds, unfunded]

def KnownIdentification (observations : List IdentificationObservation)
    (value : Int) : Prop :=
  0 ≤ value ∧
    ∀ observation ∈ observations, IdentificationCompatible observation value

/-- A fixed, fully specified dataset imposes all its feasible inverse bounds
on the same value. An empty dataset retains only the nonnegative domain. -/
theorem identification_known_constraints (observations : List IdentificationObservation)
    (value : Int) :
    KnownIdentification observations value ↔
      0 ≤ value ∧ ∀ observation ∈ observations,
        if observation.deliver then
          DeliveryAffordable observation.liquid observation.cost ∧
            -(observation.materialD - observation.materialN) ≤ value
        else
          DeliveryAffordable observation.liquid observation.cost →
            value ≤ -(observation.materialD - observation.materialN) := by
  simp only [KnownIdentification, identification_choice_bounds]
  constructor
  · intro ⟨nonnegative, allBounds⟩
    exact ⟨nonnegative, fun observation member => (allBounds observation member).2⟩
  · intro ⟨nonnegative, allBounds⟩
    exact ⟨nonnegative, fun observation member =>
      ⟨nonnegative, allBounds observation member⟩⟩

/-- Combining known observations intersects compatibility sets; repeating
the same observations leaves the set unchanged. -/
theorem identification_known_intersection
    (first second : List IdentificationObservation) (value : Int) :
    (KnownIdentification (first ++ second) value ↔
      KnownIdentification first value ∧ KnownIdentification second value) ∧
    (KnownIdentification (first ++ first) value ↔ KnownIdentification first value) := by
  simp [KnownIdentification, List.mem_append, or_imp, forall_and,
    and_assoc, and_left_comm, and_comm]

def PersistentIdentification {Hypothesis Context Value : Type}
    (compatible : Hypothesis → Context → Value → Prop) (value : Value) : Prop :=
  ∃ hypothesis, ∀ context, compatible hypothesis context value

def IndependentIdentification {Hypothesis Context Value : Type}
    (compatible : Hypothesis → Context → Value → Prop) (value : Value) : Prop :=
  ∀ context, ∃ hypothesis, compatible hypothesis context value

/-- A single common explanation gives an explanation in each context.
The converse has no logical justification without further restrictions. -/
theorem identification_persistent_implies_independent
    {Hypothesis Context Value : Type}
    (compatible : Hypothesis → Context → Value → Prop) (value : Value) :
    PersistentIdentification compatible value →
      IndependentIdentification compatible value := by
  intro ⟨hypothesis, allContexts⟩ context
  exact ⟨hypothesis, allContexts context⟩

/-! In the example, `false` names hypothesis A and the first context;
`true` names hypothesis B and the second context. A declines an indifferent
partner's N continuation and renews its D continuation; B does the reverse.
Strictly favorable renewal overrides either convention. -/

def identificationExampleRenewN (hypothesis context : Bool) : Bool :=
  if context then true else hypothesis

def identificationExampleRenewD (hypothesis context : Bool) : Bool :=
  if context then !hypothesis else true

def identificationExampleObservation (hypothesis context : Bool) :
    IdentificationObservation :=
  { liquid := 4
    cost := 4
    materialN := deliveryCash false (identificationExampleRenewN hypothesis context)
      (if context then 1 else 3) 3 4
    materialD := deliveryCash true (identificationExampleRenewD hypothesis context)
      (if context then 1 else 3) 3 4
    deliver := !context }

def IdentificationExampleCompatible (hypothesis context : Bool) (value : Int) : Prop :=
  IdentificationCompatible (identificationExampleObservation hypothesis context) value

/-- Both stipulated policies are sequentially credible in both contexts,
and each agrees with the observed renewal after the observed actor action. -/
theorem identification_example_hypotheses_credible (hypothesis context : Bool) :
    RenewalCredible (identificationExampleRenewN hypothesis context)
        (if context then 4 else 0) ∧
    RenewalCredible (identificationExampleRenewD hypothesis context)
        (if context then 0 else 4) ∧
    (if (identificationExampleObservation hypothesis context).deliver then
      identificationExampleRenewD hypothesis context
    else identificationExampleRenewN hypothesis context) = true := by
  cases hypothesis <;> cases context <;>
    simp [RenewalCredible, renewalReceipt, identificationExampleRenewN,
      identificationExampleRenewD, identificationExampleObservation]

/-- At scale four, a persistent A or B gives the disconnected union [1,2]
or [4,5]. Allowing the hypothesis to change by context gives all [1,5].
Each equivalence is quantified over arbitrary integer preference values. -/
theorem identification_example_sets (value : Int) :
    (PersistentIdentification IdentificationExampleCompatible value ↔
      (1 ≤ value ∧ value ≤ 2) ∨ (4 ≤ value ∧ value ≤ 5)) ∧
    (IndependentIdentification IdentificationExampleCompatible value ↔
      1 ≤ value ∧ value ≤ 5) := by
  simp [PersistentIdentification, IndependentIdentification,
    Bool.exists_bool, Bool.forall_bool, IdentificationExampleCompatible,
    identification_choice_bounds, identificationExampleObservation,
    identificationExampleRenewN, identificationExampleRenewD,
    deliveryCash, renewalReceipt, DeliveryAffordable] <;> omega

/-- The midpoint 3 of 2 and 4 is admitted only by context-specific switching.
This witnesses strict inclusion and failure of the integer interval property;
no formal real-valued convexity or scaling claim is made. -/
theorem identification_example_gap :
    PersistentIdentification IdentificationExampleCompatible 2 ∧
    PersistentIdentification IdentificationExampleCompatible 4 ∧
    ¬ PersistentIdentification IdentificationExampleCompatible 3 ∧
    IndependentIdentification IdentificationExampleCompatible 3 := by
  rw [(identification_example_sets 2).1, (identification_example_sets 4).1,
    (identification_example_sets 3).1, (identification_example_sets 3).2]
  decide

end CompetitionPurpose
