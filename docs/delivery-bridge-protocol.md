# CP105: a delivery advance that has to go back

**Prospective design; no new model execution, proof or empirical result.**
[CP104](../studies/README.md#cp104-matched-liquidity-and-record) found
repeat delivery with cash parity on pure support only at starting cash
five with an accurate record, under disabled and rising. More opening
wealth can pay for many things. This test asks a narrower question:
can one **repayable** unit, usable only after assignment of a specific
order, relax the delivery-stage bottleneck at opening cash four? Credit
may also help a material rival complete base and take a profitable
deviation. Neither the favorable nor unfavorable direction is assumed.

## Frozen comparison

Use CP104 cells 43 (noisy) and 47 (accurate), CP103 common IDs 0–35
for each vendor, early pilot clearance, pilot add-on cost 2, upgrades
enabled, first face 5, second face 4 when enabled, and buyer openings
9 ordinary and 5 restricted. Preserve the eight tapes, CP104 tape
order and integer weights over 32. Neither labels nor true pilot
delivery enter the buyer rule beyond the existing permitted public
record; accurate and verified records ignore the relevant flip but keep
the tape's weight. Compare bridge cap 0 versus 1 in **each** cell and
each of disabled, fixed, rising and falling; their masks on k0,k1
remain 00, 11, 01 and 10. Only CP104's **common-menu** results for
cells 59/63 are a descriptive benchmark. Do not treat their higher
wealth, full menus or outcomes as financing controls.

Same plans, public clocks, invoices, base cost `2−k` and add-on cost
one in both arms. Policies know the whole rule and facilities exist
before plans are sealed, but principal is not accessible then. No new
mode, new information, strategic application, creditor choice,
conditional renegotiation, buyer veto or capacity. Keep plan decline,
base and prefer-add-on. The same facilitation rule is available to
either role on either authorized order; an applicant can receive at
most one order in this frozen world. No new cash for pilots, record
verification, upgrades, future rounds or another vendor.

## Fixed timing, draw guard and ledger

1. Preserve phases 0–3 byte for byte on the incumbent projection.
   Freeze first award, eligibility for the distinct second recipient
   and the buyer's issue/withhold rule from the existing end-of-phase-3
   state, **before both work decisions**. The preannounced buyer score
   and its public inputs are unchanged even if actual delivery changes.
   Facility access, collateral holds, draws, cash need and expected
   repayment never enter that score. Reserve the named face in
   its own buyer account for the original phase-5 clearance, not as
   vendor cash; underlying buyer outlay occurs only on completed base.
   A declined or unfunded contract releases any logical face hold.
   There is no reassignment and no retry. If the assigned price is not
   independently backed by the named original buyer account when
   required, stop rather than lending against it.
2. In work phase 4 determine the documented candidate costs in the
   sealed mode: decline has none; base tries base only; prefer-add-on
   tries base plus add-on, then base only. For each candidate
   `c`, check the strictly needed integer draw
   `d = max(0,c−opening_work_cash)`. A candidate is feasible if
   `d` is zero or within the vendor's unused advance reserve, backed
   by the correct funded order, no larger than face and known due at
   phase 5. The first feasible candidate is selected. No money changes
   hands for a rejected bundle, and a rejected quote is not a lender
   event; if base alone is affordable with a
   legitimate draw, that **distinct** fallback may draw. If no candidate
   is feasible, record a cash shortfall. No order, withholding, decline
   and no useful finance have different reason codes, even when all draw
   zero. In malformed negative controls, an unauthorized, wrong-account
   or wrong-phase actual draw is rejected; a legitimate requested
   bundle that cannot cover a proposed draw from its invoice is not
   funded (but self-funded fallback, if otherwise valid, can proceed).
3. At phase 0 the outside lender has a segregated account per role of
   one unit in **both** arms; in cap 0 it stays inert. No shared first-
   come pool, start-of-round vendor transfer or lending fee. Draw in
   phase 4 **only after** selection for the matching order, before its
   cost, no unrelated spend. Log the role, order/slot, invoice ID,
   buyer funding account, lender subaccount, exact principal and
   changes to lender available cash and outstanding principal separately.
   Principal is a liability, not income.
   Debit costs, then earn the named invoice. Neither earning it nor
   recording a late reference gives the vendor spendable cash. The
   after-clearance-only variant is a **nonspendable reference control**
   for the receipt checker, not a third strategic arm or an ex-post loan.
4. At phase 5 settlement splits the original one buyer debit: lender
   receives `d`, vendor receives `face−d`, atomically on the same
   invoice. Preserve gross invoice and outlay fields; split entries
   must not double-count expenditure or record a free unit of income.
   Repay only against that invoice. Pre-work cash `x` becomes
   `x+d−c` after work, and `x+face−c` after clearance. Real costs
   are the only sink of combined vendor, buyer and lender cash.
   Outstanding principal ends at zero and both lender accounts return
   to one in each valid trace. Unexpected nonclearance, insufficient
   named cash, or an incomplete, mismatched or late repayment after a
   drawn contract invalidates the run
   pending review; do not make a branch pass by deleting paths,
   forgiving principal, raiding seller cash, netting unrelated invoices
   or crediting a bridge after failed work.

## Hand targets to verify in the literal implementation

These are fixed-path ledger arithmetic, not computed best replies.

- Cell 47, A26/B26, clean tape, A tie: both start renewal work with
  two, both k0. Under fixed or falling, B has face four; with no
  bridge it pays two and ends at four, gross service three, net
  buyer service minus outlay −1. With the bridge it pays three,
  repays one directly on clearance, ends at three, and gives gross
  service five, net +1. The buyer's original four debit is unchanged.
  Check the first order independently and symmetrically: A has face
  five, and the same mode and cash allow the same draw. Rising
  withholds B; B pays, draws and earns nothing while A's ordinary
  order remains eligible for the bridge. Mirror both roles and tie.
- Cell 47, A29/B29, clean tape, A tie, rising: both have zero
  work cash after upgrading and k1. B's base costs one. Prefer-add-on
  cannot finance cost two, but base can use one and clear face four.
  No bridge means no paid second work; with it B ends at three,
  second buyer net changes 0→−1, and B has no paid renewal add-on.
  A's simultaneous first base may draw on **A**'s separate reserve;
  B's repayment cannot cover A. A two-person draw in one phase is
  reachable, but a second draw to the same person is not in this panel.
- Cell 47 A26/B0, clean tape: B never qualifies for the second
  order. Holding rivalry and plans fixed, A's ordinary order has face
  5. It pays 2/3 and ends at 5/4 in cap 0/1; B ends at four in
  both. The advance changes affordability and real add-on delivery,
  not starting cash or first award. Replay all tapes and reverse roles;
  also freeze the B25 unilateral comparator and its reverse. On this
  clean A-ticket path B25 ends at four under fixed/falling (self-funds
  base) and two under rising/disabled, with no B draw in either case.
  This is not a complete weighted deviation test.
- Kernel-only guard cases (not additional market cells): enough cash
  three for cost three draws zero; withhold/decline and a late
  nonspendable reference draw zero; a zero-face synthetic kernel
  quote cannot back a positive draw. That quote is unreachable at
  the held prices. More than one short rejects the
  bundle (and checks base separately); duplicate/wrong invoice,
  wrong payer, wrong tick and simulated default must fail. Use first-award
  tie and false-report controls from the CP104 probe list.

## Receipts and limits on inference

First **literal only**: use both lower cells, all 14 registered CP104
ordered probe pairs, eight tapes, four buyer rules and both caps:
224 shared keys, 1,792 arm-policy trace projections and 896 paired
contrasts; 112 no-bridge weighted pair/rule aggregates to reconcile
with CP104. Check 112 role-transposed key pairs (count each once),
retaining all named gate rows. Hand checks and malformed kernel rows
are separate, not added to these products. Immutable pin upstream
bytes and their named member receipts. CP106 should produce an
independent path reconciliation plus scoped Lean identities, not an
optimizer or a full new grid. Store expandable exact traces or their
reproducible digest and checked summaries. Do not call a design an
executed experiment.

Only after the literal gate: a separate scoped game can compare
`2 cells × 36² pairs × 8 tapes × 4 rules × 2 caps` (maximum
165,888 projections, 20,736 shared keys) and 80 logical strategy rows
(5 profiles: M/M, P1/M, P3/M, M/P1, M/P3). Use CP104 material cash
objectives and purposeful cash plus weight 1 or 3 per own real add-on.
Retain all weak best replies, ties, losses, infeasible and empty pure
support; M/M has no purpose qualifier. The **same** pair and purposeful
role must have positive weighted joint pilot and paid renewal add-on
and expected cash ≥ rival. Present fixed-pair changes separately from
reoptimized masks. Report actual paid/outlay, gross service, signed net
by slot, first/second eligibility and authorization flags, principal
and costs separately. Do not infer substitution, bargaining, survival
or who would borrow voluntarily. A null result is informative. Hold
the same rules, caps, opposing objectives and clocks even if a plot
would look cleaner without an unfavorable arm.

## Evidence boundary

[Barrot and Nanda's QuickPay study](https://doi.org/10.1111/jofi.12955)
studies accelerated payment and employment, not a preperformance loan
tied to an individual delivery. It supplies neither a buyer response
rate nor an estimate of whether this delivery bridge changes support.
The [SBA Working Capital Pilot](https://www.sba.gov/about-sba/priorities/american-manufacturers/increasing-access-capital/)
illustrates asset- and transaction-based credit; the
[FAR assignment-of-claims clause](https://www.acquisition.gov/far/52.232-23)
illustrates assigning conditional contract proceeds, not instant
approval or full repayment. Neither supplies our terms or rates.
This is no originality claim about contract finance and no causal
or philosophical result about [Land's argument](research-agenda.md).

**Strongest objection:** fee-free segregated capital and predictable
collection are expensive institutional assumptions even when the vendor
returns every unit. Buyer and lender entry, rival liquidity markets,
credit rationing, underwriting, exposure costs and selective default
are not modeled. A result would be conditional removal of one
cash-timing constraint, not evidence that credit improves purpose,
buyers, employment or long-run competitive selection.
