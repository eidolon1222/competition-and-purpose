import Std

/-! Local arithmetic for the posted one-unit equipment loan. -/
namespace PreAwardEquipment

theorem single_unit_ration (a b : Nat) (budget : a + b ≤ 1) (awarded : a = 1) : b = 0 := by
  omega

theorem no_cash_while_due (cash claim loss : Nat)
    (conserved : cash + claim + loss = 1) (due : claim = 1) : cash = 0 ∧ loss = 0 := by
  omega

theorem written_off_principal (cash claim loss : Nat)
    (conserved : cash + claim + loss = 1) (lost : loss = 1) : cash = 0 ∧ claim = 0 := by
  omega

theorem seed_after_one_losing_date (seed grant : Int) (s : seed = 3)
    (g : grant = 0 ∨ grant = 1) :
    seed - (1 - grant) - 1 = 1 + grant ∧
    (seed - (1 - grant) - 1 = 1 ∨ seed - (1 - grant) - 1 = 2) := by
  omega

theorem named_maturity_threshold (debt : Int) (h : debt = 0 ∨ debt = 1) :
    (3 ≤ 1 - 1 + 4 - debt - 1 ↔ debt = 0) := by
  omega

theorem no_early_policy_exceeds_old_floor (bidders : Int) (h : bidders ≥ 3) :
    2 * (bidders + 1) < 3 * bidders := by omega

theorem dry_date_drain (opening closing kit fee principal : Int)
    (k : 0 ≤ kit) (f : 0 ≤ fee) (p : 0 ≤ principal)
    (account : closing = opening - kit - fee - principal - 1) :
    closing + 1 ≤ opening := by omega

end PreAwardEquipment

#print axioms PreAwardEquipment.single_unit_ration
#print axioms PreAwardEquipment.no_cash_while_due
#print axioms PreAwardEquipment.written_off_principal
#print axioms PreAwardEquipment.seed_after_one_losing_date
#print axioms PreAwardEquipment.named_maturity_threshold
#print axioms PreAwardEquipment.no_early_policy_exceeds_old_floor
#print axioms PreAwardEquipment.dry_date_drain
