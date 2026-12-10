# CP142: Both incumbents eventually exit, but they need not exit at the same rate

**H2, fixed-rival stress test.** [PR 6's receipt argument][pr6] says both
original types eventually exit under its sequential-entry assumptions;
it does not order their exit dates. Keep the two owners on exactly the
same [CP126][design] calendar, funding, and menu. Against one fixed
floor-offer policy, solve their 32-date responses separately. The owner
who values a **costly** paid add-on has lower survival at dates 8 and
32 in all eight matched cap/phase settings. The free-add-on diagnostic
has identical survival bounds at all three readouts. Neither result
is an equilibrium or a real-world survival estimate.

## Matched rules and why the calculation is complete here

The original tag starts with 3, no kit, and the same publicly known
phase in each comparison. Dates cycle H1,H2,H3,L. On H a new founder
uses 1 of its own 3 to buy a kit and bids 3 for base work; it delivers
if selected. At L the fresh founder stays outside. Any surviving past
founder withdraws before it offers on its next date and still owes
that day's common charge. Its refund or payout is outside cash and
cannot reenter. This is feasible, but not presumed optimal for entrants.
It preserves CP126's common menu, funded escrow, one order, own money,
upkeep and fresh entry. It leaves exactly one fixed competing offer on
H, never a hidden offer from an older firm. The same tag or rival names
could be relabeled without changing a fair two-way ticket.

The tag can withdraw, idle, buy a kit when legal, bid 3 or 4 for
base or base-plus-add-on and, if selected, complete or fail. It may
not finance a bid from its prospective receipt. The rival's floor
blocks a premium, not an equal bid. A funded equal bid receives
exactly one half of the uniform tickets; if the tag then fails,
the order is not reoffered. Losing a bid is not an exit. Pay upkeep
after settlement, sweep only the excess over the cap, age the kit,
and then measure cash-financed capacity. No kit resale or end-of-test
liquidation. Payoffs from remaining in business after the horizon are
not included.

The tag's primary score is discounted capacity plus its own paid
add-ons weighted 0 or 3. Actual owner payout breaks primary ties
in both arms; both start with the same sunk seed 3. Discount is 3/4.
Exit includes both withdrawal and default. Reachable information for
this held rival reduces to date/phase, cash, kit life or an absorbing
exit. Earlier rival payouts cannot affect subsequent offers. At every
state subtract spending before booking receipts; solve every feasible
action and every ticket. Complete-or-fail contingencies are captured
before the draw because there is no further signal when its only
possible selected ticket occurs. Results include all choices tied on
both scores, not an arbitrary tie rule. Pointwise minima and maxima
over all optimal continuations enclose any mixture of optimal tied
choices. Distinct dates and paid-purpose bounds need not share one
extremizing policy.

## Worked case and adverse controls

At H1, both optimized tags buy a kit and bid 3. The material tag
offers only base, and the weight-3 tag offers the one-unit add-on.
On the tag's winning ticket, base leaves `3−1−1+3−1 = 3` retained,
and delivery with the add-on leaves 2. Both have measured capacity
2 at this close because the kit remains usable. On a lost ticket,
both end at cash 1 with the kit. The haircut comes from actually
paying for the add-on, not from making the initial menu unequal.

With unit add-on cost, the two caps return the same matched survival
bounds in this test:

| Initial phase | Weight 0, close 2 | Weight 3, close 2 | Weight 0, close 8 | Weight 3, close 8 |
| --- | ---: | ---: | ---: | ---: |
| H1 | 1 | 1 | 1/64 | 0 |
| H2 | 1 | 1 | 1/32 | 0 |
| H3 | [1/2, 1] | [0, 1/2] | 1/32 | 0 |
| L | 1 | 1 | [1/32, 1/16] | 0 |

At close 32, every material lower endpoint remains positive
(at H1 it is 1/16,777,216), and every purposeful costly upper
endpoint is zero. At close 2, H3 intervals touch: do not infer
uniform strict separation at every early date. The H1 costly
weight-3 discounted paid-add-on readout is 11/16, not zero
service or a 68.75% survival or first-sale rate. With zero add-on
cost, the two physically matched bundles can earn the same cash.
Across the eight free controls, the two motives have identical
survival bounds at all three dates, even though the work choices
can differ. The exact JSON retains their objectives and paid-work
bounds separately.

For any continuation, including outside this solved horizon, a
live tag has at most cap cash and needs one per date. If it gets no
receipt for cap+1 dates, the identity exits. In 5 dates there are at
most 4 H opportunities; in 9 at most 7. As long as the fixed floor
rival is present every H and tickets are conditionally uniform,
the probability of exit over a live block is at least 1/16 at cap 4
or 1/128 at cap 8. This follows by conditioning one date at a time,
not by assuming independent seller actions. Iteration gives an
almost-sure exit bound for either type under this **different,
held** rival premise. It is not a new endogenous exit proof.

## What was checked

Full coverage: 32 matched cells, 5,212 reached date/states in
the solver, 27,244 action evaluations and 34,772 ticket rows.
The import-free alternative evaluates the wider state rectangle
and matches all root objectives, support and pointwise bounds.
Separately, 2,480 branches from 364 reachable phase/states across
16 starts/costs/caps reconstruct the same one-date projection
with the actual [CP127 ledger][ledger]. The seven Lean statements
check the unit-charge and cash arithmetic, a two-branch bound and
the dyadic denominator ceiling. Lean does not prove a refinement,
the Bellman program, the conditional probability iteration, or the
reported survival comparison. The repeated hazard argument above
is mathematics under its stated premise.

**Strongest objection.** A permanently available funded floor rival
and immediate withdrawal by older founders suppress premium,
strategic waiting and reinvestment channels. An entrant avoiding or
delaying the floor could make repeated premium receipts feasible.
PR 6 proves a different eventual-exit statement without requiring
a perpetual floor; it cannot transfer this timing ranking to
strategic entry. The 32-date response horizon also matters. Nothing
here ranks unrestricted equilibria, shows that purpose disappears
after the firm closes, or estimates a competitive or empirical
survival process. [Hopenhayn][hop] and [Ericson–Pakes][ep] are
dynamic entry/exit and investment benchmarks, not novelty claims
for this finite matched stress test. Work's [pre-award kit finance
lane][pr8] is separate.

Reproduce with `python3 studies/verify.py python --archive-shard late`
and `python3 studies/verify.py lean`. The [exact archive][archive]
contains source, registration, reports, independent comparison, and
the [next bounded task][next]. No new empirical observations.

[design]: continuing-tender-design.md
[ledger]: continuing-tender-ledger.md
[pr6]: https://github.com/eidolon1222/competition-and-purpose/blob/e612ae5282075210595eba236938a4ce771aa225/docs/continuing-market-receipt-bound.md
[pr8]: https://github.com/eidolon1222/competition-and-purpose/blob/7e3a128ece585357686272426d273f55c9a06117/prompts/post-funded-input-credit.md
[archive]: ../studies/archives/competition-purpose-cp142-floor-exit-timing.zip
[next]: ../prompts/142-next-research-step.md
[hop]: https://doi.org/10.2307/2951541
[ep]: https://doi.org/10.2307/2297841
