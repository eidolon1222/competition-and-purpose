import CompetitionPurpose.MixedRenewal

/-! Exact payoff comparisons conditional on given continuation supports.
All prices, budgets and payoffs share an integer scale. -/

namespace CompetitionPurpose

/-- Bounds are valid and each endpoint actually belongs to the support.
This does not require the support to be an interval. -/
def verificationAttainedBounds (support : Int → Prop) (lo hi : Int) : Prop :=
  support lo ∧ support hi ∧ ∀ x, support x → lo ≤ x ∧ x ≤ hi

def verificationGap (basic confirm fee : Int) : Int := confirm - fee - basic

/-- Purchase feasibility is prior to and conjunctive with a favorable
continuation comparison; a favorable comparison cannot fund the fee. -/
def verificationSupportedBuy (basic confirm : Int → Prop) (budget fee : Int) : Prop :=
  fee ≤ budget ∧ ∃ x y, basic x ∧ confirm y ∧ 0 ≤ verificationGap x y fee

theorem verification_positive_fee_pool_obstruction
    (basic confirm : Int → Prop) (fee : Int)
    (baseZero : basic 0) (reportZero : confirm 0) (positive : 0 < fee) :
    (∃ x y, basic x ∧ confirm y ∧ verificationGap x y fee < 0) ∧
    ¬ (∀ x y, basic x → confirm y → 0 < verificationGap x y fee) := by
  constructor
  · exact ⟨0, 0, baseZero, reportZero, by unfold verificationGap; omega⟩
  · intro robust
    have bad := robust 0 0 baseZero reportZero
    unfold verificationGap at bad
    omega

/-- The gap has attained outer endpoints, even if its support has holes. -/
theorem verification_gap_attained_bounds (basic confirm : Int → Prop)
    (bLo bHi cLo cHi fee : Int)
    (hb : verificationAttainedBounds basic bLo bHi)
    (hc : verificationAttainedBounds confirm cLo cHi) :
    verificationAttainedBounds
      (fun z => ∃ x y, basic x ∧ confirm y ∧ z = verificationGap x y fee)
      (verificationGap bHi cLo fee) (verificationGap bLo cHi fee) := by
  rcases hb with ⟨hbl, hbh, hb⟩
  rcases hc with ⟨hcl, hch, hc⟩
  refine ⟨⟨bHi, cLo, hbh, hcl, rfl⟩, ⟨bLo, cHi, hbl, hch, rfl⟩, ?_⟩
  rintro _ ⟨x, y, hx, hy, rfl⟩
  obtain ⟨_, _⟩ := hb x hx
  obtain ⟨_, _⟩ := hc y hy
  unfold verificationGap
  omega

/-- Strict guarantees and existential strict/weak options use the
attained minimum and maximum. Opposite signs alone do not imply a tie. -/
theorem verification_endpoint_choice_tests (gaps : Int → Prop) (lo hi : Int)
    (bounds : verificationAttainedBounds gaps lo hi) :
    ((∀ z, gaps z → 0 < z) ↔ 0 < lo) ∧
    ((∀ z, gaps z → z < 0) ↔ hi < 0) ∧
    ((∃ z, gaps z ∧ 0 < z) ↔ 0 < hi) ∧
    ((∃ z, gaps z ∧ 0 ≤ z) ↔ 0 ≤ hi) ∧
    ((∃ z, gaps z ∧ z < 0) ↔ lo < 0) ∧
    ((∃ z, gaps z ∧ z ≤ 0) ↔ lo ≤ 0) := by
  rcases bounds with ⟨hl, hh, inside⟩
  refine ⟨⟨fun h => h lo hl, ?_⟩, ⟨fun h => h hi hh, ?_⟩,
    ⟨?_, fun h => ⟨hi, hh, h⟩⟩, ⟨?_, fun h => ⟨hi, hh, h⟩⟩,
    ⟨?_, fun h => ⟨lo, hl, h⟩⟩, ⟨?_, fun h => ⟨lo, hl, h⟩⟩⟩
  · intro a z hz; have b := (inside z hz).1; omega
  · intro a z hz; have b := (inside z hz).2; omega
  · rintro ⟨z, hz, a⟩; have b := (inside z hz).2; omega
  · rintro ⟨z, hz, a⟩; have b := (inside z hz).2; omega
  · rintro ⟨z, hz, a⟩; have b := (inside z hz).1; omega
  · rintro ⟨z, hz, a⟩; have b := (inside z hz).1; omega

/-- Ties require exact membership in the signed gap support, equivalently
intersection after translating basic cash by the fee. -/
theorem verification_tie_support (basic confirm : Int → Prop) (fee : Int) :
    (∃ x y, basic x ∧ confirm y ∧ verificationGap x y fee = 0) ↔
      ∃ x, basic x ∧ confirm (x+fee) := by
  constructor
  · rintro ⟨x, y, hx, hy, gap⟩
    unfold verificationGap at gap
    have eq : y = x+fee := by omega
    exact ⟨x, hx, eq ▸ hy⟩
  · rintro ⟨x, hx, hy⟩
    exact ⟨x, x+fee, hx, hy, by unfold verificationGap; omega⟩

theorem verification_insufficient_budget_blocks_buy
    (basic confirm : Int → Prop) (budget fee : Int) (short : budget < fee) :
    ¬ verificationSupportedBuy basic confirm budget fee := by
  intro h
  have affordable := h.1
  omega

/-- Reference arithmetic at quarter-units: the actual cash witnesses
0 and 1/2 against basic cash 0 give both signs at price 1/4. The
lemma intentionally does not assume these witnesses exhaust support. -/
theorem verification_reference_selection_sensitive (basic confirm : Int → Prop)
    (b0 : basic 0) (c0 : confirm 0) (cHalf : confirm 2) :
    (∃ x y, basic x ∧ confirm y ∧ verificationGap x y 1 = -1) ∧
    (∃ x y, basic x ∧ confirm y ∧ verificationGap x y 1 = 1) ∧
    verificationSupportedBuy basic confirm 1 1 ∧
    ¬ verificationSupportedBuy basic confirm 0 1 := by
  refine ⟨⟨0, 0, b0, c0, rfl⟩, ⟨0, 2, b0, cHalf, rfl⟩,
    ⟨by omega, 0, 2, b0, cHalf, by unfold verificationGap; omega⟩, ?_⟩
  exact verification_insufficient_budget_blocks_buy basic confirm 0 1 (by omega)

end CompetitionPurpose
