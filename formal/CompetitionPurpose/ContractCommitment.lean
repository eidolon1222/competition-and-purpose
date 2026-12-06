import Std

/-! Local arithmetic of the finite escrow project. All utility and cash
scores are multiplied by a common denominator. The theorems do not assert
that any specified continuation is credible or exhaust the game's equilibria. -/

namespace CompetitionPurpose

/-- True means contribute. Payoffs are from the focal role's perspective. -/
def projectMaterialPayoff (own partner : Bool) : Int :=
  if own then (if partner then 3 else 0) else (if partner then 5 else 1)

def projectTemptation (partner : Bool) : Int := if partner then 2 else 1

/-- Hit and false-positive probabilities are numerators over scale; the
contribution value and sunk fees are already expressed in scaled units. -/
def contractProjectScore (active own partner : Bool)
    (scale hit falsePos deposit contribution sunk : Int) : Int :=
  scale * projectMaterialPayoff own partner +
    (if own then contribution else 0) - sunk -
    (if active then (if own then falsePos else hit) * deposit else 0)

def contractEffectiveIncentive (active : Bool)
    (hit falsePos deposit contribution : Int) : Int :=
  contribution + (if active then (hit - falsePos) * deposit else 0)

/-- At the action stage, the contribution advantage is intrinsic contribution
value plus the differential expected forfeiture minus the temptation payoff.
The common sunk fees cancel. -/
theorem contract_contribution_gap (active partner : Bool)
    (scale hit falsePos deposit contribution sunk : Int) :
    contractProjectScore active true partner scale hit falsePos deposit contribution sunk -
      contractProjectScore active false partner scale hit falsePos deposit contribution sunk =
      contractEffectiveIncentive active hit falsePos deposit contribution -
        projectTemptation partner * scale := by
  cases active <;> cases partner <;>
    simp [contractProjectScore, projectMaterialPayoff, contractEffectiveIncentive,
      projectTemptation, Int.sub_mul, Int.mul_comm scale] <;> omega

/-- For either partner action, a positive scale preserves utility ordering:
strict contribution and a tie occur at the exact cleared thresholds.
Project temptation is twice scale against C and once scale against D. -/
theorem contract_strict_and_tied_contribution (active partner : Bool)
    (scale hit falsePos deposit contribution sunk : Int) (_hs : 0 < scale) :
    ((contractProjectScore active false partner scale hit falsePos deposit contribution sunk <
        contractProjectScore active true partner scale hit falsePos deposit contribution sunk) ↔
      projectTemptation partner * scale <
        contractEffectiveIncentive active hit falsePos deposit contribution) ∧
    ((contractProjectScore active true partner scale hit falsePos deposit contribution sunk =
        contractProjectScore active false partner scale hit falsePos deposit contribution sunk) ↔
      contractEffectiveIncentive active hit falsePos deposit contribution =
        projectTemptation partner * scale) := by
  have h := contract_contribution_gap active partner scale hit falsePos deposit contribution sunk
  constructor <;> omega

/-- Endowments are before project income and before the reservation fees. -/
def ContractActivation (hasMenu offer1 offer2 : Bool)
    (budget1 budget2 reservation fee deposit : Nat) : Prop :=
  hasMenu = true ∧ offer1 = true ∧ offer2 = true ∧
    reservation + fee + deposit ≤ budget1 ∧ reservation + fee + deposit ≤ budget2

def ContractOfferLegal (hasMenu offer : Bool) (budget reservation : Nat) : Prop :=
  offer = true → hasMenu = true ∧ reservation ≤ budget

/-- Activation implies valid submission by both and enough left after
reservation to charge the activation fee and hold the full deposit. -/
theorem contract_activation_covers_both_escrows
    (hasMenu offer1 offer2 : Bool) (budget1 budget2 reservation fee deposit : Nat)
    (active : ContractActivation hasMenu offer1 offer2 budget1 budget2 reservation fee deposit) :
    ContractOfferLegal hasMenu offer1 budget1 reservation ∧
      ContractOfferLegal hasMenu offer2 budget2 reservation ∧
      fee + deposit ≤ budget1 - reservation ∧ fee + deposit ≤ budget2 - reservation := by
  obtain ⟨menu, _, _, h1, h2⟩ := active
  exact ⟨fun _ => ⟨menu, by omega⟩, fun _ => ⟨menu, by omega⟩, by omega, by omega⟩

/-- No unilateral offer can activate a contract, regardless of available
money. This is a gate statement, not an equilibrium claim. -/
theorem contract_decline_blocks_activation
    (hasMenu offer1 offer2 : Bool) (budget1 budget2 reservation fee deposit : Nat)
    (decline : offer1 = false ∨ offer2 = false) :
    ¬ ContractActivation hasMenu offer1 offer2 budget1 budget2 reservation fee deposit := by
  intro active
  obtain ⟨_, h1, h2, _, _⟩ := active
  cases decline with
  | inl bad => simp [bad] at h1
  | inr bad => simp [bad] at h2

/-- On a specified active CC versus inactive DD comparison, the material
gain is positive exactly when two units exceed the scaled fees plus false
positive loss. This compares two stated outcomes, not a unilateral offer in
an unspecified continuation. The inactive DD comparison pays no reservation. -/
theorem contract_mutual_project_cash_gain (scale falsePos deposit sunk : Int) :
    (contractProjectScore false false false scale 0 falsePos deposit 0 0 <
      contractProjectScore true true true scale 0 falsePos deposit 0 sunk) ↔
      sunk + falsePos * deposit < 2 * scale := by
  simp [contractProjectScore, projectMaterialPayoff]
  omega

/-- If the partner declines, an otherwise legal lone offer has no material
gain when the same uncontracted project continuation is selected. With a
positive reservation fee and scale the lone offer makes cash strictly worse.
This inequality does not select continuation equilibria. -/
theorem contract_lone_offer_no_cash_gain (own partner : Bool)
    (scale reservation : Int) (nonnegative : 0 ≤ scale * reservation) :
    (contractProjectScore false own partner scale 0 0 0 0 (scale * reservation) ≤
      contractProjectScore false own partner scale 0 0 0 0 0) ∧
    ((contractProjectScore false own partner scale 0 0 0 0 (scale * reservation) <
      contractProjectScore false own partner scale 0 0 0 0 0) ↔ 0 < scale * reservation) := by
  simp [contractProjectScore]
  omega

/-- The extra delivery always costs its producer one unit of material cash.
Its intrinsic value is separate from project cash and other decisions. -/
theorem contract_delivery_cash_and_utility (scale value cash : Int) (positive : 0 < scale) :
    cash - scale < cash ∧
      ((cash < cash - scale + value) ↔ scale < value) ∧
      ((cash - scale + value = cash) ↔ value = scale) := by
  omega

end CompetitionPurpose
