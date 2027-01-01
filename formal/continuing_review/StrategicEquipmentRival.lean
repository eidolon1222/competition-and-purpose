import Std

/-! Local integer accounting for strategic entrant interruption under pre-award equipment credit.
The multi-stage lottery expectations and conditional survival product are proved in the report. -/
namespace StrategicEquipmentRival

/-- On a myopic one-date horizon at cap 4, an equipment-grant recipient (seed 3, free kit)
has identical date-1 closing capacity (2) and owner sweep (0) whether it abstains (closing cash 2)
or wins at the floor price of 3 (closing cash 4). -/
theorem one_date_grant_cap_tie (c_abstain c_win : Int)
    (ha : c_abstain = 3 - 1) (hw : c_win = 3 - 1 + 3 - 1) :
    min c_abstain 2 = 2 ∧ min c_win 2 = 2 ∧
    max 0 (c_abstain - 4) = 0 ∧ max 0 (c_win - 4) = 0 := by
  omega

/-- Without a competing entrant on date 2, a seller carrying cash 2 and a maturing 1-unit
equipment debt can win an uncontested premium order at 4 and close with cash 3 (capacity 1
after kit expiry), matching the date-2 closing capacity of a seller carrying cash 4 at cap 8. -/
theorem uncontested_monopoly_tie (c2_after_abstain c2_after_win : Int)
    (ha : c2_after_abstain = 2 - 1 + 4 - 1 - 1)
    (hw : c2_after_win = 4 - 1 + 4 - 1 - 1) :
    3 ≤ c2_after_abstain ∧ 3 ≤ c2_after_win ∧
    max 0 (c2_after_abstain - 8) = 0 ∧ max 0 (c2_after_win - 8) = 0 := by
  omega

/-- When date 2 has floor competition (any winning bid satisfies price ≤ 3) and the 1-unit
equipment grant matures, starting date 2 with cash 2 leaves closing cash at most 2 (< 3, zero
unequipped capacity, zero withdrawal payout), whereas starting with cash 4 yields closing cash
4 (≥ 3, unit unequipped capacity) on a floor win and net owner payout 2 on withdrawal. -/
theorem maturity_floor_breaks_tie (price c2_lose_or_abstain c2_win_from_two c2_win_from_four
    withdraw_from_two withdraw_from_four : Int)
    (hfloor : price ≤ 3)
    (hlose : c2_lose_or_abstain = 2 - 1 - 1)
    (hwin2 : c2_win_from_two = 2 - 1 + price - 1 - 1)
    (hwin4 : c2_win_from_four = 4 - 1 + 3 - 1 - 1)
    (hw2 : withdraw_from_two = 2 - 1 - 1)
    (hw4 : withdraw_from_four = 4 - 1 - 1) :
    c2_lose_or_abstain < 3 ∧ c2_win_from_two < 3 ∧ 3 ≤ c2_win_from_four ∧
    withdraw_from_two = 0 ∧ withdraw_from_four = 2 := by
  omega

/-- At H3, date 2 is a dry L date: an entrant carrying cash 2 with 1 maturing equipment debt
and 1 upkeep exhausts its cash (0), whereas winning at 3 on H3 carries cash 4 and leaves 2. -/
theorem dry_date_maturity_break (close_from_two close_from_four : Int)
    (h2 : close_from_two = 2 - 1 - 1) (h4 : close_from_four = 4 - 1 - 1) :
    close_from_two = 0 ∧ close_from_four = 2 := by
  omega

/-- Without an equipment grant, a fresh seed-3 entrant buying its own kit closes date 1 with
cash 1 (capacity 1) if it abstains or loses, versus cash 3 (capacity 2) if it wins at 3. -/
theorem self_funded_floor_gain (c_abstain c_win : Int)
    (ha : c_abstain = 3 - 1 - 1) (hw : c_win = 3 - 1 - 1 + 3 - 1) :
    min c_abstain 2 = 1 ∧ min c_win 2 = 2 ∧ c_abstain < c_win := by
  omega

/-- Induction over n consecutive live receipt-free dates: each live date without an own sale
drains closing cash by at least 1, so n = M + 1 receipt-free dates from opening cash ≤ M
is impossible for a solvent firm with nonnegative closing cash. -/
theorem receipt_free_drain_induction (cash : Nat → Int)
    (step : ∀ i, cash (i + 1) + 1 ≤ cash i) (n : Nat) :
    cash n + (n : Int) ≤ cash 0 := by
  induction n with
  | zero => simp
  | succ n ih =>
    have h := step n
    simp only [Int.natCast_succ]
    omega

theorem cap_window_exhaustion (cap open_cash close_cash : Int)
    (hcap : open_cash ≤ cap) (hsolvent : 0 ≤ close_cash)
    (hdrain : close_cash + (cap + 1) ≤ open_cash) : False := by
  omega

end StrategicEquipmentRival

#print axioms StrategicEquipmentRival.one_date_grant_cap_tie
#print axioms StrategicEquipmentRival.uncontested_monopoly_tie
#print axioms StrategicEquipmentRival.maturity_floor_breaks_tie
#print axioms StrategicEquipmentRival.dry_date_maturity_break
#print axioms StrategicEquipmentRival.self_funded_floor_gain
#print axioms StrategicEquipmentRival.receipt_free_drain_induction
#print axioms StrategicEquipmentRival.cap_window_exhaustion
