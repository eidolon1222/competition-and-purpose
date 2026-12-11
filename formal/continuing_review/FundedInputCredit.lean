import Std

/-! Local cash implications for the reserved input-credit contract. The strategic
incentive, survival probabilities and exhaustiveness are treated separately. -/
namespace FundedInputCredit

theorem principal_secured (draw price : Int) (line : draw ≤ 3) (floor : 3 ≤ price) :
    draw ≤ price := by omega

theorem principal_cancels (opening kit fee cost price draw kept : Int)
    (accounts : kept = opening - kit - fee - (cost - draw) + price - draw) :
    kept = opening - kit - fee - cost + price := by omega

theorem third_date_cannot_fund_costly_extra (cash draw : Int)
    (after_two_charges : cash ≤ 1) (line : draw ≤ 3) : cash - 1 + draw < 4 := by omega

theorem late_seller_has_no_retained_cash (opening price closing : Int)
    (cash : opening ≤ 1) (premium : price ≤ 4)
    (all_paid : closing = opening - 1 - 3 + price - 1) : closing ≤ 0 := by omega

theorem one_sale_and_fees (opening closing margin fees : Int)
    (books : closing + 4 + fees ≤ opening + margin) (one_sale : margin ≤ 2) :
    closing + fees + 2 ≤ opening := by omega

#print axioms principal_secured
#print axioms principal_cancels
#print axioms third_date_cannot_fund_costly_extra
#print axioms late_seller_has_no_retained_cash
#print axioms one_sale_and_fees

end FundedInputCredit
