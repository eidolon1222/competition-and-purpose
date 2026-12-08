# CP093: separate a second order from extra buyer cash

**Prospective design only.** [CP092](../studies/README.md#cp092-renewal-cost)
found cash parity with repeat purpose delivery in two high-cost cases
when the rival lost a profitable deviation. Does that result depend
on the rival having no separately funded order? This design changes
the number of offered orders, not the opening wealth of the buyer or
either supplier. The [machine-readable protocol](second-renewal-protocol.json)
pins the prior experiments. The
[hand-written fixture expectations](second-renewal-fixtures.json)
are arithmetic acceptance cases, not run results.

## The two arms share an opening balance of 14

The buyer starts with the existing **9-unit account plus a locked
5-unit reserve** in both arms. The existing account clears the two
2-unit pilot invoices and the original renewal (price 3 or 5).
The reserve may clear only the designated second renewal, at that
same price. It cannot cover a pilot or the first renewal, cannot
enter a vendor's wallet before delivery, and cannot be reassigned.
When the second slot is disabled, the reserve remains 5 at every
stage. Report both buyer accounts and their sum. Compare nominal
service value separately from cash and do not call it buyer welfare.

A valid one-slot trace projects exactly to the existing CP088
ledger when the restricted reserve and explicit second-slot fields
are removed. This comparison checks each phase, invoice, payment
and supplier field, not just terminal totals. If enabling the
second slot changes who is first offered the original order under
the same plan and tape, first award affordability, first delivery,
or the ordinary buyer account, stop: the implementation has changed
something besides availability of the second order.

## Exact policy and clock

1. **Opening and pilot.** Keep both vendor budgets, optional pilot
   add-on cost, plan menu, pilot cost, verification, reporting, and
   the early/late payment guards. Perform normal opening affordability
   checks before any pilot work. Record unavailable recipes as such;
   never infer refusal or zero profit from an infeasible opening.
2. **Before renewal (end of stage 3).** Freeze both vendors' spendable
   cash, capability and finalized reports after normal upgrades.
   The original buyer rule selects the first recipient from finalized
   report bits equal to true, then highest capability and the original
   fair tie ticket. A reported positive can be false about delivery. Do not retry the
   first offer if it is refused or cannot be funded by the vendor.
3. **Two offered slots (stage 4).** If enabled and the other vendor
   has a finalized report bit equal to true, offer it the second order. This depends
   on the first *offer*, not its acceptance, funding, or delivery.
   There is no second offer if there was no first award or if the
   other finalized bit is false, and no new ticket. At most one offer per
   supplier. The first would still be offered if the extra order were
   disabled. A second delivery while the first is declined is not
   the first order being reassigned.
4. **Each supplier's independent spending (stage 4).** Its same
   sealed recipe chooses decline, base, or prefer-add-on. Evaluate
   the offer against its own frozen stage-3 cash. Decline gives no
   service. Base costs `2-k` where `k` is the recorded capability
   bit. An unaffordable base cannot be delivered; an affordable base
   with unaffordable add-on is delivered and earns the same price.
   An add-on costs 1. No first or second renewal receipt finances
   either renewal action, and a delayed pilot receipt cannot do so.
5. **Clearance (stage 5).** Each delivered base earns a single
   renewal invoice at the same posted price regardless of add-on;
   declined or unfunded bases earn none. Keep the existing pilot
   and first-order keys and exact batch order. Give the second order
   the distinct key `renewal-second-{supplier}`. Validate both
   due batches and their separate funding before final posting.
   Record costs and realized base/add-on separately. Second-slot
   service credits the same buyer value units as first: 3 for base
   plus 2 if the add-on is delivered. Slot-one ordinary cash flows,
   events and per-vendor service must project unchanged even when
   the other vendor gains cash from slot two. With successful pilot
   openings the final account pair is
   `(5 - P × paid_slot1, 5 - P × paid_slot2)`;
   for invalid opening it stays `(9,5)`. Check each account as well
   as the total so cross-financing cannot hide in the sum.

**Worked hand case.** With opening 5, pilot add-on cost 2, early
settlement, accurate reports, disabled investment, price 5, and
both suppliers using plan 26, both spend 4 on the pilot and then
receive 2. They have 3 each to spend. If the tie ticket goes to A,
A spends 3 on base plus add-on and ends with 5 after clearance;
B ends with 3 under one slot. Under two slots B can also spend 3
and end with 5. The buyer starts with 14 in both, ending with 5
after one renewal or 0 after two. This holds particular plans fixed.
It is not a prediction that both suppliers choose those plans.
The hand fixtures also separate a declined first order, buyer
capacity versus vendor liquidity, partial add-on funding, noisy
reporting, mirrored order and opening infeasibility.

## Registered comparison after the literal fixture increment

Retain every CP089 cell in order for each of the CP091 pilot add-on
costs (1 and 2), with both arms on the CP091 **held common** recipe
menu: 36 original IDs at opening cash 4 and 48 at cash 5. Do not select
only the successful CP092 cells. The old H1 and H2 reports are
reference comparators, not new results. Preserve every tape and
weight. The swap check exchanges supplier IDs, plans and latent
flips and inverts the first ticket. The second offer follows the
non-first recipient rule without a new source of advantage.

- Pair the same recipes and tape within each cost and physical
  cell across arms. Report availability and actual clearance for
  both slots, terminal cash by account, true pilot/add-on delivery,
  and which fixed-pair changes come from a paid second order.
  Keep both no-order and non-delivery paths. Also compare cost
  sensitivity across arms, with the same held menus.
- Reoptimize both sellers with unchanged objectives. M evaluates
  cash; P evaluates cash plus 1 or 3 for each of its delivered
  add-ons. A recipient can deliver at most one renewal add-on,
  but both recipients may now recur on the same tape. Do not keep
  the one-slot invariant limiting the sum of their recurrence
  weights to 32. Report all weak pure mutual best responses
  including ties. Treat empty support as unresolved.
- Joint qualification remains one supported P/M pair with a
  positive chance of actual pilot add-on and paid renewal add-on
  and expected P cash at least M cash. Retain the joint event,
  gap, and qualifier together. If a cost-two case now loses all
  qualifiers despite nonempty pure support, record that sensitivity;
  if it persists, record where. Keep all new positives, negatives
  and unresolved cells. Distinguish changed cash at fixed behavior
  from changed best-response membership by recording each role's
  fixed-rival ceiling in both arms at common pairs. Copying is
  within one arm and the same rival, not switching both sides or
  claiming parity is a same-rival material advantage.

**Execution bounds, not completed work.** The next increment runs
only 10 pinned literal fixtures in both arms (20 total), verifies
the full disabled-slot projection and independently reviews the
implementation. It does not generate a payoff matrix. A later
locked strategic evaluation may reuse one CP088 base trajectory per
shared tape within the bound of 921,600 calls
(`2 × (16 × 36² + 16 × 48²) × 8`), with at most 921,600 new
second-slot evaluations, not a second base sweep. Reproduce the six
pinned one-slot moments at each held-menu pair. Report a six-uint16
matrix for the treatment only (1,382,400 bytes), 55,296 treatment
support bytes and 36,864 treatment qualification bytes in the
known global-ID row width. Bound that archive at 40 members and
4,000,000 uncompressed bytes; do not make room by discarding adverse
rows. Independently visit six prelisted plan-rank pairs per cell,
all eight tapes (3,072 matched tapes; 3,072 old references and
6,144 arm projections, with the frozen prefix reusable), and lex first qualifying pair per distinct
new P/M row (at most 1,024 further treatment paths). Do not use
unreviewed paths for prose examples.

**Strongest objection.** This is a fixed additional demand commitment
for the other reported-eligible supplier, not a new market with two
buyers or competitive procurement for each order. It may make one
rival's alternative artificially reliable. Equal reserves remove a
wealth change, not the assumed demand change. There is no price
bargaining, reimbursement of a failed order, third production date,
buyer optimization, mixed strategy, empirical calibration, or
evidence of long-run survival. No new Python, Lean, or strategic
claim is made in this design increment.
