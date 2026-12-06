import Std

/-! Local arithmetic of observable delivery and type-blind renewal.
All cash and utility amounts within a comparison are cleared to a common
positive denominator. Normalizing does not change order. The formal layer
does not enumerate strategies, estimate conditional returns, or infer motives. -/

namespace CompetitionPurpose

def renewalReceipt (renew : Bool) (value : Int) : Int :=
  if renew then value else 0

def RenewalCredible (renew : Bool) (partnerSurplus : Int) : Prop :=
  renewalReceipt (!renew) partnerSurplus ≤ renewalReceipt renew partnerSurplus

def DeliveryAffordable (liquid cost : Nat) : Prop := cost ≤ liquid

/-- Cash and objective utility are separate even when behavior coincides. -/
def deliveryCash (deliver renew : Bool) (returnN returnD cost : Int) : Int :=
  renewalReceipt renew (if deliver then returnD else returnN) -
    (if deliver then cost else 0)

def deliveryUtility (deliver renew : Bool) (returnN returnD cost value : Int) : Int :=
  deliveryCash deliver renew returnN returnD cost + (if deliver then value else 0)

def deliveryRewardGap (renewN renewD : Bool) (returnN returnD : Int) : Int :=
  renewalReceipt renewD returnD - renewalReceipt renewN returnN

/-- Renewal is credible iff its surplus is nonnegative; declining is
credible iff it is nonpositive. Both, and only both, are credible at zero. -/
theorem renewal_partner_response_sign (surplus : Int) :
    (RenewalCredible true surplus ↔ 0 ≤ surplus) ∧
    (RenewalCredible false surplus ↔ surplus ≤ 0) ∧
    ((RenewalCredible true surplus ∧ RenewalCredible false surplus) ↔ surplus = 0) := by
  simp [RenewalCredible, renewalReceipt]
  omega

/-- Fixed partner responses yield the same cash increment for both objectives;
intrinsic value only shifts the focal actor's utility increment. -/
theorem renewal_delivery_gap (renewN renewD : Bool) (returnN returnD cost value : Int) :
    deliveryUtility true renewD returnN returnD cost value -
      deliveryUtility false renewN returnN returnD cost value =
      deliveryRewardGap renewN renewD returnN returnD - cost + value := by
  simp [deliveryUtility, deliveryCash, deliveryRewardGap]
  omega

/-- When both actions are feasible, a positive gap strictly favors delivery,
an exact zero makes both best, and a negative gap strictly favors no delivery. -/
theorem renewal_delivery_strict_and_tie (renewN renewD : Bool)
    (returnN returnD cost value : Int) :
    let gain := deliveryRewardGap renewN renewD returnN returnD
    let uN := deliveryUtility false renewN returnN returnD cost value
    let uD := deliveryUtility true renewD returnN returnD cost value
    (uN < uD ↔ cost < gain + value) ∧ (uN = uD ↔ cost = gain + value) ∧
      (uD < uN ↔ gain + value < cost) := by
  dsimp only
  have h := renewal_delivery_gap renewN renewD returnN returnD cost value
  constructor
  · omega
  · constructor <;> omega

/-- If the partner strictly prefers renewing only after delivery, and the
return clears the full delivery price, both a material-only and a weakly
positive intrinsic-value actor strictly deliver; both generate D/R.
The comparison requires the delivery price to be affordable before renewal. -/
theorem renewal_profitable_delivery_shared_history
    (liquid cost : Nat) (surplusN surplusD returnN returnD purposeValue : Int)
    (funded : DeliveryAffordable liquid cost)
    (declineN : surplusN < 0) (renewD : 0 < surplusD)
    (profit : (cost : Int) < returnD) (purpose : 0 ≤ purposeValue) :
    DeliveryAffordable liquid cost ∧ RenewalCredible false surplusN ∧
      RenewalCredible true surplusD ∧
      deliveryUtility false false returnN returnD (cost : Int) 0 <
        deliveryUtility true true returnN returnD (cost : Int) 0 ∧
      deliveryUtility false false returnN returnD (cost : Int) purposeValue <
        deliveryUtility true true returnN returnD (cost : Int) purposeValue := by
  have partnerN := (renewal_partner_response_sign surplusN).2.1.mpr (by omega)
  have partnerD := (renewal_partner_response_sign surplusD).1.mpr (by omega)
  refine ⟨funded, partnerN, partnerD, ?_, ?_⟩ <;>
    simp [deliveryUtility, deliveryCash, renewalReceipt] <;> omega

/-- Identical renewal receipts cannot recoup delivery: no renewal after
either history, or renewal after each with the same focal return, are both
instances of this statement. -/
theorem renewal_equal_receipts_delivery_cash_cost (renewN renewD : Bool)
    (returnN returnD cost : Int) (positive : 0 < cost)
    (same : renewalReceipt renewD returnD = renewalReceipt renewN returnN) :
    deliveryCash true renewD returnN returnD cost <
      deliveryCash false renewN returnN returnD cost := by
  simp only [deliveryCash, if_true, Bool.false_eq_true, if_false]
  omega

/-- A later reward does not enter the pre-delivery budget guard. -/
theorem renewal_insufficient_liquidity_blocks_delivery (liquid cost : Nat)
    (insufficient : liquid < cost) : ¬ DeliveryAffordable liquid cost := by
  unfold DeliveryAffordable
  omega

/-- At scale four, the two types' threshold ties are distinct: a quarter-unit
return ties the 3/4-purpose type, and one unit ties the material type.
This is the conditional-renewal case (decline N, renew D). -/
theorem renewal_quarter_and_one_ties :
    deliveryUtility true true 0 1 4 3 = deliveryUtility false false 0 1 4 3 ∧
    deliveryUtility true true 0 1 4 0 < deliveryUtility false false 0 1 4 0 ∧
    deliveryUtility true true 0 4 4 0 = deliveryUtility false false 0 4 4 0 ∧
    deliveryUtility false false 0 4 4 3 < deliveryUtility true true 0 4 4 3 := by
  decide

end CompetitionPurpose
