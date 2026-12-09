# CP108: Does repeat delivery survive a charge for the same advance?

**Prospective design; no priced outcomes.** [CP107](delivery-bridge-strategy.md)
kept opening cash and the available plans fixed. Free credit made
repeat delivery at cash parity possible under accurate records and
two of four buyer rules. Now freeze one change: a charge collected
out of the borrower's own cleared invoice. The [machine-readable
lock](priced-delivery-advance-protocol.json) names the published inputs,
bounds and witnesses before any priced ledger or strategy is run.

## Equal opportunities and one friction

Both vendors start with four. Keep cells 43 (raw report accuracy 3/4)
and 47 (accurate), the same 36 plans per role, the eight tapes and
weights, both advance caps, buyer rules, eligibility, timing, slot
faces (five and, when authorized, four), buyer balances and all five
objective profiles. The fee is known before choosing a sealed plan
and is the same for either role and invoice. Vary only the exact
rational fee **f from 0 through 1** per actual one-unit draw. One
unit at the endpoint is a stress case, not an observed market rate
or annual percentage. No-advance remains an explicit separate arm;
because draws are zero there, every fee label gives the same control.

The CP107 sealed plans mechanically use the least needed credit
for their prescribed service choice when eligible and financed. They
may decline work, choose base, or prefer the add-on as before. They
cannot independently reject the financing for a particular otherwise
identical service choice. This comparison therefore tests the effect
of charging for an unchanged menu, not voluntary credit adoption.
A symmetric opt-in borrowing dimension, endogenous lender pricing
or uncertain recovery would change the game and is not included.

## Cash authority and why fixed paths can be priced exactly

Phase 4 may advance at most one unit, only for the already
authorized vendor's own delivery work. No funds for pilot, upgrades,
other invoices, credit fees or buyer balances. No lender fee or
repayment is due without a draw; a paid undrawn invoice still
clears in full to the vendor. Declined, withheld or unfunded work
does not draw. An
actual draw on a paid base fallback is fee-bearing even when the
add-on cannot be delivered. Before funding, the named face held by
the buyer must cover principal plus fee. Before any phase 5
transfer, validate the entire due batch, identities, holds and
debit balances. Reconcile this split for an earned, paid invoice:

| Account | Phase 4 | Phase 5, of the same invoice face v |
| --- | ---: | ---: |
| Vendor (before subtracting work cost) | +d | v − d − f d |
| Buyer | 0 cash; holds v | −v |
| Own lender subaccount | −d | d + f d |

Here d is either zero or one and the lender begins with one in a
separate subaccount for each vendor. Principal is returned, the fee
is lender income, and neither is added to resource cost. The fee is
a transfer in the combined ledger, not net social value. No extra
charge to the buyer, no cross-subsidy between loans, no carryover
to another round. Only actual work consumes resources. Zero-cap
and cap-one zero-fee must reproduce the published controls.

For every authorized staffed path in the registered panel, an
invoice on which CP106/CP107 draw has face at least four, while
d + f d is at most two. This leaves collateral slack. The fee is
paid after all work; no fee enters a work quote, changes priority,
or changes a pre-work signal **except through the explicit collateral
guard**. Thus fixed recipes preserve awards, work, principal, vendor
cash through phase 4, buyer outlay and physical service, provided the
next literal audit confirms the asserted guard and clock. If they
fail, stop the affine strategy step; do not silently reuse the old
physical outcomes or change the registered fee interval after inspection.

## Recipient exposure, then exact strategic support

CP107 stored slot and capability draw totals, not the borrower behind
each draw. In CP109 obtain the extra receipt by replaying the pinned
literal ledger before any priced game is solved. In CP107 row order
(cell, cap, rule, A plan, B plan), store four unsigned bytes per row:
weighted drawn units A1, B1, A2, B2. Weight denominator is 32. Each
coordinate is in 0–32 and each role can draw in at most one slot per
tape. Check the CP107 slot totals, literal invoice-recipient identity,
phase ordering, both roles and their swap, and zero exposure when
cap is disabled. Slot sums do not license a guessed 50/50 split.

In the later strategy step, use exact integer numerators under the
common tape denominator. If a pair gives vendor i weighted terminal
cash C, weighted add-ons X and own weighted draws D, its objective
numerator at fee f is **U − fD**, where U = C + wX. For each of its
35 alternatives against the same rival recipe, require
**U − U′ ≥ f(D − D′)**. A positive slope gives an upper bound;
a negative slope gives a lower bound; zero slope is either no
restriction or an immediate failure. Intersect both vendors'
inequalities with the closed registered fee interval. For a purpose
qualifier additionally require positive same-pair pilot-plus-paid-
renewal recurrence and the pointwise cash inequality
**Cᵢ − Cⱼ ≥ f(Dᵢ − Dⱼ)** on that same support interval.

Retain exact rational endpoints, limiting deviations, empty
intervals, isolated ties, and all weak pure support for all 80 rows.
Include the material/material control (no designated qualifier).
Separate which zero-fee support pairs remain, which pairs enter at
positive fees, and whether *any* qualifying pair exists. No scoring
at a convenient positive fee in place of solving the interval.
If the support union covers the full range, verify that independently;
if it has gaps or only singleton endpoints, report them. A pure
support set is not a forecast of equilibrium selection.

## Prospective hand checks (not outputs)

- **Accurate, A26/B0, rising or disabled.** CP107's paid first add-on
  used one draw by A on each tape; B did not borrow. Same recipes
  give terminal cash **4−f versus 4**. At a positive fee that
  specific pair loses parity, even though its service and
  recurrence do not physically change. Do not infer the result
  for other pairs or even this pair's priced best replies.
- **Accurate, A26/B26, falling.** Both paid slots use a draw;
  each recipient pays once regardless of tie ticket. Expected
  terminal cash is 7/2−f each, but cash parity alone says nothing
  about best replies. Buyer second-slot net remains +1 on these
  held fee-bearing paths.
- **Accurate, A29/B29, rising.** Draws fund base-only work, so both
  lenders collect a fee with no paid renewal add-on and no
  recurrence. The held second-slot buyer net remains −1.
- **A26/B25 and its mirror.** Test recipient swaps at the same
  tariff, plus controls with the second grant withheld. Different
  principal exposure can change a relative payoff, not the
  contract face or buyer outlay on that path.
- **A0/B0 at accurate record** is a no-work/no-draw check; there
  is no fee. Separately exercise $v=2$, $d=f=1$ with exact face
  exhaustion and $v=1$, $d=f=1$ with rejection, outside the
  game faces as isolated guards. A quote must not authorize an
  undercollateralized draw. If a wrong invoice, duplicate charge,
  or short face nevertheless appears in a submitted clearance
  batch, reject the batch before posting either transfer.

## Budgets, review, and empirical boundary

One unchanged main physical replay: at most 20,736 pre-work keys and
165,888 cap/rule projections, including named probe controls.
Separately check the 224 named CP106 keys at f = 1/4, 1/2 and 1
with cap one, at most 2,688 positive-fee settlement projections
using the already cached pre-work. The zero controls are a subset
of the main replay rather than a second sweep. Recipient basis
20,736 × 4 bytes = 82,944 bytes, pinned by SHA-256. A separate
literal oracle checks those probes and the eight previously frozen
CP107 nonprobe recipe pairs per cell; it must not import the new
settlement implementation. Later strategy has at most 7,257,600
nonself deviation inequalities; retain endpoints and independent
certificates rather than dumping the full grid of inequalities.
Keep each new archive under 1.6 MB uncompressed (pinned upstream
artifacts supplied separately), at most four workers and a hosted
replay comfortably inside the 15-minute timeout. A breached guard
or budget requires a stop and a documented redesign, not a smaller
favorable menu.

For the next implementation, Lean may prove split conservation,
deadline/authority and affine-fee arithmetic under the stated
guards. A later proof can characterize pairwise interval feasibility
under exact fixed-path moments. No new proof or priced-game result
exists in this design increment. Strongest objection: an automatic,
perfectly collectible, exogenous loan with no voluntary acceptance
or lender opportunity costs is not a real market equilibrium. A
positive fee does not establish a viable provider.

[Klapper's factoring study](https://doi.org/10.1016/j.jbankfin.2006.05.001)
describes the sale of receivables. The instrument here lends against
a held purchase obligation before work is complete, not an outright
sale of an earned receivable. [Barrot and Nanda's QuickPay study](https://doi.org/10.1111/jofi.12955)
studies accelerated government payments and measured employment
effects, including displacement, not this instrument or its fee.
Neither calibrates the toy price range, borrower uptake or default.
There is no claim of novelty or result for Land's historical thesis.
