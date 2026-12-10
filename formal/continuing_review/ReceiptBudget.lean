import Std

/-! Integer accounting implications used by the continuing-market receipt proof.
The conditional probabilities and strategic steps are justified in the paper. -/
namespace ContinuingReceipt

theorem two_other_sales (own rival : Nat) (slots : own + rival ≤ 3) (both : 2 ≤ rival) :
    own ≤ 1 := by omega

theorem one_sale_cash (opening closing inputs revenue extra : Int)
    (accounts : closing + inputs + 4 + extra ≤ opening + revenue)
    (gross : revenue ≤ inputs + 2) (cost : 0 ≤ extra) : closing + 2 ≤ opening := by omega

theorem loss_telescope (cash : Nat → Int) (loss : ∀ i, cash (i + 1) + 2 ≤ cash i)
    (n : Nat) : cash n + 2 * (n : Int) ≤ cash 0 := by
  induction n with
  | zero => simp
  | succ n ih =>
    have step := loss n
    simp only [Int.natCast_succ]
    omega

theorem cap_four_exit (closing : Int) (solvent : 0 ≤ closing) :
    ¬ (closing + 2 * 2 ≤ 3) := by omega

theorem cap_eight_exit (closing : Int) (solvent : 0 ≤ closing) :
    ¬ (closing + 2 * 4 ≤ 7) := by omega

#print axioms two_other_sales
#print axioms one_sale_cash
#print axioms loss_telescope
#print axioms cap_four_exit
#print axioms cap_eight_exit

end ContinuingReceipt
