# CP096: hold the second order open and vary its price

**Prospective design only.** [CP095](../studies/README.md#cp095-slot-comparison)
found that an additional same-price order let the material rival deviate
profitably, ending cash parity on pure support in two cells. The old
plans themselves still paid 5 and 5. This protocol asks whether it was
the **availability** of another order or its **margin** that turned the
rival's alternative into a better response. It produces no new payoffs.

## Matched prices, accounts and opportunities

Retain every CP095 physical setting (both pilot costs, then all 32 CP089
cells in their existing order) and the original common affordable menu
(36 original recipe IDs at opening supplier cash 4; 48 at cash 5).
There are 64 cells, eight shared tapes with weights
`[9,9,3,3,3,3,1,1]/32`, and the same supplier symmetry and objectives.
Do not start with the two previously favorable cells. Both roles know
both posted prices before sealing their recipes and may choose any of the
same recipes. There is no new price-contingent decision after sealing.

- **Quantity control:** one order, legacy first price `P1 ∈ {3,5}`.
  Restricted reserve stays locked at 5. This control has **no P2**,
  not a zero-price second order. Reproduce the exact CP095 one-slot
  moments and held support.
- **Price comparison:** two orders, same first price and reserve. The
  separate second price `P2 ∈ {1,2,3,4,5}` is the only new axis.
  Both posted prices are integer monetary units. The per-cell
  `P2=P1` is the exact CP095 two-slot control; 256 other enabled
  price cells are prospective. The quantity contrast at equal prices
  remains CP095; the price contrast compares *two enabled prices*.
- The buyer always opens with ordinary 9 and independently restricted 5.
  Pilots and the first order use the ordinary account. The same
  non-first report-positive supplier is offered the second order
  regardless of first acceptance. No fallback or extra tie ticket.
  The second supplier pays the same base cost `2-k` and optional
  add-on cost 1 using frozen stage-3 cash. Both receipts clear only
  at stage 5; price cannot fund work before delivery or make an
  otherwise eligible offer disappear. If the second base is not
  delivered there is no invoice. On valid openings the closing
  buyer accounts are `(5-P1*I1, 5-P2*I2)`, where each indicator is
  for a cleared renewal, not a report or offer.
- Price 1 may make a sealed delivery loss-making, and 2 or 3 can be
  break-even depending on capability and add-on. Keep these controls.
  Contracting parties can choose decline, base, or prefer-add-on when
  sealing; do not silently add an ex-post participation veto when a
  chosen action has a negative margin. Affordability depends on prior
  cash, not profit or objective. Price 0 is excluded (not a positive
  invoice), as is any price above 5. The separately committed order
  remains available even if it is unprofitable at the posted terms.

**Hand examples, not executions.** If the second supplier has cash 2
and capability 0, a base costs 2. At price 1 it can deliver and lose
one unit relative to no second sale; at price 2 the base breaks even.
Prefer-add-on cannot turn the future price into the third spendable
unit. On another path, a false-positive pilot report can lead to a paid
second base or add-on; without the real pilot add-on this is still not
repeat purpose delivery. In a deliberately abstract deviation check,
holding A fixed leaves B a choice between terminal cash 5 and
`2 + P2`. Price 3 is a weak tie, 4 makes the second recipe strictly
preferable, and 2 leaves the first better. This hand calculation is
not the old A26/B0 contest and does not establish a strategic threshold
there. The [hand cases](second-renewal-price-fixtures.json) declare
these acceptance examples before coding.

## Exact receipt reduction, then reoptimize

For fixed cell, recipes and tape, positive prices at most 5 cannot
change either award, production, add-on, sealed decision, or clearance
eligibility. Only the second seller's paid amount and the restricted
buyer balance can change. One-slot projections, ordinary buyer flows,
distinct invoice keys and complete production traces must match exactly.
The receipt event amount is the only replacement in each second
invoice's earn and clear entries. Check the seller ending balance and
the reserve separately, as their sum would conceal a cross-financing bug.

Let `C_r` be the CP095 two-slot cash numerator over 32 and `W_r` the
sum of tape weights **where role r is actually paid for slot two**.
Then the candidate cash numerator at price `p` is
`C_r + (p-P1)*W_r`. The add-on and joint recurrence numerators do not
change at fixed recipes. Base-only payments count in `W_r`, even when
both add-on indicators are zero. CP095 saves the six moments for each
pair and aggregate paid-slot counts, not these two per-pair
role-specific slopes. Do not recover them from recurrence. A later
run must obtain them by one bounded equal-price replay, with both
legacy and equal-price moments checked. Validate exact nonnegative
terminal cash; the incremental return relative to one slot can be
negative. With opposite roles swapped, weights swap as well.

For each price and profile M/M, P1/M or P3/M, reoptimize both
suppliers over the common menu. Here the profile labels P1/M and
P3/M denote purpose weights 1 and 3, not invoice face amounts.
Retain all weak mutual best-response pairs. Purpose qualification
is a supported pair, positive joint real pilot and paid renewal
add-on for focal A, and expected A cash at least B cash. Evaluate
exact integer numerators, no tolerance. Record `qualifies`,
`nonempty_no_qualifier`, and `empty_unresolved` distinctly;
M/M reports support without qualification. Test transposed M/P
profiles by symmetry. A strictly better same-rival deviation must
hold the opposing recipe fixed. For the predeclared CP095 cells
29 and 31 at pilot cost 2, track (A26,B0) and rival alternative B25
across the whole grid, but compute the rival ceiling over **all**
available alternatives. A pairwise tie need not be a best-response
tie. Do not extrapolate in between tested integer prices.

Report these three comparisons separately:

1. Same recipe and tape: preserve production; report paid status,
   signed cash change, and reserve spending. Separate a price change
   with no paid sale from an unchanged strategic result.
2. Same rival: ceiling, best-response ties and regrets, including
   the pinned former qualifying pairs and the initial B25 alternative.
   A purpose payoff gain is not a same-rival cash advantage over a
   material supplier free to copy the recipe.
3. Reoptimized support: retain all masks, including no-pure and
   nonempty adverse rows, and distinguish unchanged support,
   unchanged qualifier count with different membership, and identical
   payoff matrices. A case is not robust merely because one support
   survives. Treat purposes at both weights and prices symmetrically.

## Staging and bounded verification

The next increment is **literal fixtures only**. Build a separately
priced sidecar, keep old ledgers as immutable comparators, execute
only the declared chronology/interface fixtures and the scalar
best-response hand fixture, and show exact equal-price and disabled
projections. Use a separate arithmetic oracle and scoped Lean. Do
not generate the strategic matrix in that increment.

A later locked execution may make one equal-price traversal with at
most 921,600 shared legacy and 921,600 equal-price continuations. Use
only the frozen support and these base trajectories to generate the
two slopes per pair (230,400 bytes at two uint8s) and exact affine
moments. Reuse the published one-slot and two-slot input archives
by pin; do not embed five full price matrices. All 320 enabled price
cells are scored. A later strategic archive can preserve the 276,480
support and 184,320 qualifier bytes (price-major, then profile-major,
64 cells, global-ID 288-byte rows), per-pair signed changes derivable
from slopes and pinned moments, and reproducible ceilings. Limit
that archive to 40 members and 4,000,000 uncompressed bytes.

Independently verify slope and cross-price reconstruction on six
CP095 rank pairs × eight tapes × 64 cells (3,072 matched base
tapes), at all five second prices (15,360 literal repricings);
replay those base tapes once in the separate oracle. Across
changed-price P/M rows, verify the first lex
new qualifier per weight, price and cell (at most 512 candidates,
4,096 additional matched tapes); exclude equal-price duplicates
and record the exact selection and denominator, including zero.
The word **new** means not qualifying in the same cell at equal
price, not a change in a single aggregate count. In the first
literal gate explicitly test a true positive, false positive,
no offer, decline, loss, break-even, cash cutoff, both invoices
clearing at equal price, and prices out of range; the hand
deviation tests the exact weak tie. Stop on any order dependence,
affordability drift, missing adverse row, invalid moment, or
unreconciled predecessor. Full repository checks are regressions
only for the design.

**Strongest objection.** This is a fixed posted price for a second
order the buyer is assumed to fund. Fixed opening wealth does not
fix eventual buyer spending, and sealed recipes are not bargaining
or unrestricted spot responses. Lowering the price can change
reoptimized take-up, but it does not make demand endogenous.
No market incidence, welfare ranking, competitive survival, novel
theorem, or verdict on Land follows from this design.
