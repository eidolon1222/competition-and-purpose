# CP126 design: losing a tender need not end the business

**Register a ledger diagnostic, not an economic solve.** Test H2 in
one continuing market where firm identity is lost only by unpaid
common obligations or voluntary exit. The first contrast holds the
marginal order probability at three quarters but changes whether
orders can be absent for many consecutive dates. One arm fails the
infinite-survival test by accounting. The other removes that
particular failure mechanism; it does not demonstrate survival.

[CP125](funded-entry-displacement-bound.md) ruled out the earlier
single-franchise variant under its early-payment assumptions. Here
winning gives a sale, not a rival's firm. [LR01][lr01] used two
tenders with a fixed buyer budget; this design replenishes willing
customers and admits a new independently financed founder every date.
[Work's design][work] informs the payment clocks. The [machine
registration](../configs/continuing-tender-design.json) pins those
versions and the parameters below. All numbers are experimental.

**Strongest objection.** A scheduled market may hide risk by giving
suppliers predictable payments or too little effective competition.
Every willing order is open to competition on the same terms;
scheduled demand promises an opportunity, not an award. An entrant
may undercut or tie the tag at the minimum price. A positive history
is insufficient unless the same tag remains solvent with repeated
costly paid work in a *closed* class under responding rivals. We do
not soften the threshold after seeing a solver result.

## Closed accounts and within-date order

1. **Open.** One household brings five from outside and sees value
   two (L) or six (H) for the base service. It orders only at H at
   the same total charge of five whether or not it will get an
   add-on. The household pays an independent clerk one on opening
   the order; the clerk spends one on verification/escrow operation.
   The household owes the other four only if the order completes.
   Record the unused household balance outside at close. A new,
   independently funded entrant arrives each date with three of
   opening cash. After the demand state is disclosed it may keep
   this outside or start a distinct
   entity. The original, tagged entity also starts with three,
   ordinary equipment and no claim. No firm receives fresh seed
   capital twice. Admission uses no capacity ceiling or seniority.
2. **Choose and compete.** All admitted firms see the same demand
   state, balances and kit lives. Each can withdraw, abstain, or
   offer at three or four, with or without the add-on. On an order
   date, it may first buy a kit for one if it has no usable kit.
   A kit lasts the purchase date and the next date, whether idle
   or used. Base work costs three without a kit or one with a kit.
   The add-on costs one extra (zero in the free control) and earns
   no extra revenue. A bid is feasible only if the indicated work
   can be funded from the pre-award balance after any kit purchase.
   All offers are simultaneous; the lowest feasible bid wins, with
   a uniform draw among equal bids. The tag and fresh firms face the
   same menu and price floor. Losing does not trigger a transfer or
   prevent a later bid. No order means no kit purchase, bid, or
   production; an existing kit still ages.
3. **Complete or fail.** The buyer starts and closes with four.
   It escrows the winning bid. The selected firm either buys the
   stated inputs and delivers the stated package or stops before
   paying the inputs, producing nothing. There is no payment on
   failure, and the buyer's escrow is refunded. Kit purchases are
   not refunded. On completion the household transfers four to
   the buyer and the escrow goes to the seller on the same date,
   before the common charge. The buyer distributes anything above
   four to its owner; this cannot be reinvested. Consumer value for
   completed base service and total payment are separate observations.
4. **Charge, close, and record.** Every firm active at opening
   or newly admitted owes the same one unit for that date, even
   if idle, losing, or voluntarily leaving. Post before distributions,
   after settlement. Use all available spendable cash up to the
   charge; if unpaid, write the shortfall to the provider and
   close the firm permanently. Voluntary withdrawal also closes the
   firm even if the charge is paid. For either exit, the kit has
   no salvage; any balance after the charge belongs to its owner
   and cannot return. There is no borrowing, subsidy or pending
   receivable in this closure. A still-open firm that paid its
   charge may finish with zero and must meet the next charge
   normally. Sweep retained cash above the cap to that owner
   outside the market. Age kits once at close. Report opening,
   escrow, direct costs, failed attempts, paid work, fixed charges,
   distributions, default and surviving identity separately.

Capacity is computed after settlement, charge, sweep and kit aging,
for the next date with current retained cash and equipment, before any
new investment: affordable base units, capped at one for ordinary and
two for upgraded. Exited/never-admitted identities have zero. The
material type maximizes expected discounted capacity. The purpose
type also adds three per completed *paid* add-on by that identity;
its weight is unchanged in the free-add-on diagnostic. Both use discount three quarters. Discounted own cash
returns net of seed capital only break primary-score ties, with any
remaining ties retained. Report cash, customer delivery, capacity and
paid purpose distinct from this objective. The comparison does not
assume that opponents bid myopically.

## Matched demand and pre-solver stopping screen

Primary demand repeats H,H,H,L with an independently uniform public
initial phase. The adverse arm uses independent H probability three
quarters each date; the public current draw is known, but its future
is not. These have the same marginal H probability and different
dry spell lengths and predictability. This is a package comparison,
not an isolated predictability effect. Preserve the same prices,
entry, funds and actions. Other controls use zero preference weight,
zero add-on cost, no demand, a doubled seller cap (eight), and swapped
labels for equally funded starting firms. The primary cap is four.

**Conditional analytical exclusion for the IID arm.** If the tag has
spendable cash at most M at a block start, M+1 consecutive L dates
inevitably end that identity: no order brings cash, no recapitalization
or salvage is allowed, and a live firm owes one per date. These
disjoint blocks are all L with probability `(1/4)^(M+1)` conditional
on every live history before each block. Hence survival through n
dates is at most `(1 - (1/4)^(M+1))^floor(n/(M+1))`. For M=4,
the all-low probability in a five-date block is 1/1024; for M=8
the nine-date probability is 1/262144. Indefinite original-tag
survival is zero in this arm, even if a different firm with the
same preferences later thrives. No solver is required for that
exclusion. The argument does not show the bound is tight or that a
regular calendar protects the tag from lost bids, poor investment,
or voluntary exit. Do not compare the bound to a history with a
different opportunity rate.

**Open entry without an imposed firm limit.** A live firm observed
after a close had a seed or paid receipt within the last M+1
completed dates; otherwise more than M one-unit charges would
have exceeded even cap cash. There is at most one ordinary seed
and one own paid supplier receipt per date. A conservative bound
is 2(M+1)+1 after close, counting the one initial tagged seed,
and 2(M+1)+2 including a newly admitted entrant before the next
close. Thus at M=4 there are at most 12 firms before close for
this bookkeeping bound, not an externally imposed eligibility cap.
A finite population does not ensure tractable equilibrium coverage.

## Literal tests fixed before implementation

Consider phase H,H,H,L and an early-clearing tag winning at four on
each H, starting at three. These are prescribed actions and draws,
not optimization results. At the first H an equally funded rival
may tie at four, so the tagged win can be contested.

| Date | Tag spends before settlement | Tag receives | Tag charge | Close spendable cash |
| --- | --- | ---: | ---: | ---: |
| H1 | Kit 1, upgraded base 1, add-on 1 | 4 | 1 | 3 |
| H2 | Upgraded base 1 using same kit | 4 | 1 | 4 (distribute 1) |
| H3 | Ordinary base 3, no new kit | 4 | 1 | 4 |
| L | Nothing | 0 | 1 | 3 |

At the first H, the household pays one to the clerk and four to the
buyer, who passes four to the tag. Buyer's clearing balance remains
four; the provider is paid one from the seller. The tag's zero
pre-clear balance is permitted because the charge is due afterward.
At H2 the kit is usable during production and expires before
closing capacity is scored. A one-period-timing error would make
H1 infeasible or overstated. A tag at three that loses an H tender
without buying a kit finishes at two and remains open, though the
next ordinary bid may be infeasible. A firm opening at four with
five L dates pays four charges, then defaults on the fifth. Under
no demand there is no contested paid purpose. If a funded winner
stops before input use at a bid of three, the household pays the
clerk one but retains four, the buyer's escrow returns, the seller
earns zero and still owes the common charge.

For the adverse copying check, a fresh material rival with three
can buy the same kit, drop the add-on and bid three for base work.
When only it and the tag submit offers at three and four
respectively, it wins; it ends with three
(`3 - 1 - 1 + 3 - 1`). Against a fixed rival bid of four, a
material tag may instead copy the bundle plan or omit the add-on
and keep one extra unit at the first close; equality of current
capacity does not imply equality of cash. These checks show
feasible responses, not which offer any optimal player would submit.

## What must be established before a strategic study

Score the original tag's first permanent exit dates (2, 8, 32 as
diagnostics) and reachability of closed recurrent classes with
positive long-run frequency of paid, costly add-ons on genuinely
contested orders, while that same tag is solvent. Contested means a
different independently financed firm actually made a feasible
bid at the same tender. No unchallenged successes or successor
identities count. Interpret neutral/free-cost controls separately.
Hold a rival's complete contingent strategy fixed for the copying
test, then compute the rival's best response separately. Compare the
same starting funds and all action availability. Report ties, nulls
and exits; the outcome cannot be inferred by conditioning away
unfunded or losing paths.

Before a strategic implementation, check every live regular-calendar
state for a uniform endogenous exit hazard. If that still imposes
exclusion for both motives, stop. Otherwise lock a finite public-state
stationary class and an independent checker for admissible deviations
and all selected-policy recurrent classes. Start with pure stationary
policies only if the coverage is feasible; do not make an all-policy
claim from that restriction. If mixed equilibria or reachable states
remain uncovered, keep them indeterminate. Use no artificial cap on
admitted firms or favored label to regain tractability. The next
task is [ledger implementation and the coverage gate](../prompts/126-next-research-step.md),
not a direct market solver. No strategic results, calibrated survival
rates, new Lean results or evidence about Land's general claim are
reported. [E01][evidence] supplies payer-quarter observations, not the
supplier-linked receipt and reinvestment history needed to estimate
these hazards.

[lr01]: https://github.com/eidolon1222/competition-and-purpose/blob/1656cd5e5ca4e8928d666a66a34264080d489e43/docs/reinvestment-entry-results.md
[work]: https://github.com/eidolon1222/competition-and-purpose/blob/cc9cba7a288241125393b66af8bea496be2ce002/docs/funded-entry-decision.md
[evidence]: https://github.com/eidolon1222/competition-and-purpose/blob/cc9cba7a288241125393b66af8bea496be2ce002/docs/payment-linkage-and-literature.md
