# Independent prospective design review: CP093

The scope reviewed is the separate-account design, the preserved
CP088 rules, the hand-written fixture expectations, and the later
held-menu calculation's budgets. No new path or payoff matrix ran.

- **Matched reserves.** Both arms hold 9 ordinary and 5 restricted.
  The two pilots and first order spend at most 9, and the extra
  order at most 5. There is no shortage even if late pilot invoices
  clear in the same terminal stage as both orders. The placebo is
  stronger than terminal cash parity: all legacy seller choices,
  clocks and transaction keys must project exactly after removing
  the new reserve and explicit second-slot fields. Buyer cash can
  reconcile in total while hiding a cross-transfer; independently
  check final accounts `(5-P×paid_slot1, 5-P×paid_slot2)` after
  valid pilots, and `(9,5)` after an infeasible opening.
- **Eligibility is reported, not actual.** A positive finalized
  bit, including a false positive, makes the non-first supplier
  eligible for the second order. Actual pilot and renewal add-ons
  still determine recurrence. A refused, unfunded, or failed first
  order is never reoffered or converted into the second one. The
  supply codes keep reasons and actual clearance separately.
- **Ten literal expectations pass the manual arithmetic.** On
  the accurate early high-cost anchor, each supplier's spendable
  cash is 3 before renewal. One pays base and add-on, the other
  doesn't, and their terminal cash is 5 and 3. Under the second
  order both end with 5. Late settlement gives each spendable
  cash 1 at the decision, so even two awards do not finance two
  deliveries. The price-3 late base-only fixture leaves 2 at the
  decision, enough for base but not the add-on. The verification
  and noise examples separate reported eligibility from actual
  pilot service. Supplier lists are in canonical A/B order even
  when B wins first. No outcome is simulated by this check.
- **Future bounded scope.** The 36/48 menus give 57,600 recipe
  pairs per pilot cost. Two costs and eight tapes give 921,600
  shared base situations and at most that many added-slot
  continuations. Treatment storage checks: 1,382,400 matrix,
  55,296 support and 36,864 qualification bytes. The 3,072
  independently prescribed matched tapes correspond to up to
  6,144 arm projections and 3,072 old references, separate from
  up to 1,024 treatment qualifiers. No new solve is authorized
  before the independent literal ledger fixture gate.

The stronger remaining objection is not unequal starting balances:
a guaranteed offer to the other reported-eligible vendor is a
specific form of demand allocation. Neither menu-matching nor
literal ledger verification can establish that such an offer exists
in actual procurement or predicts persistence.
