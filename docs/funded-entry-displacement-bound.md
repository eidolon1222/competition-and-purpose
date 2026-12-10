# CP125: Stop before solving the funded-entry draft

**Decision: no-go on the early-clearing, no-credit single-franchise
design as a test of indefinite survival of the original firm.** Under
the explicit closure below, the original tag loses the franchise almost surely, through paid
replacement or earlier permanent exit. This holds for either incumbent
objective against best-responding, capacity-only entrants. A literal proof
and an adverse control suffice; no grid or equilibrium solver is needed.
The bound is conditional mathematics, not an observed displacement rate.

## Decision and source

[Work's funded-entry proposal][draft] called for an analytical stop
before a solver. [LR01][lr01] ended after two funded tenders: clearance
changed eligibility without changing the winners. [CP124](delivery-finance-joint-paid-purpose.md)
found an expected cash tie with actual paid purpose in one configuration
and its mirror, but no paid path with cash parity. Neither settles
replenished competition. This audit asks a different question: can a
particular tagged firm keep the exclusive franchise indefinitely when a
fresh, independently financed rival can take it on any date? A different
supplier with the same objective does not preserve the tag.

Pin the proposal at [Work’s exact revision][draft] (Git blob
`e8a155c73faeb7a294c60658a2b6602f4de7c5b2`) and CP124 at
[`1ce2890`][cp124]. The proposal is not an implemented game. It says
the buyer buys at zero margin but collects four when bids can be three
or four. For this audit, account for the difference as buyer cash,
not a hidden payment or a claim that the original draft specified it.

## Explicit early-clearing closure

1. Independently each date, the customer values the base service at
   two or six with equal probabilities. At six it orders at total price
   five: one to a clerk for its one-unit service expense, four to the
   buyer only on completion. At two it stays out. The household pays
   the clerk before production, from the household's own five units;
   the fee does not reduce a seller's working cash.
2. The buyer starts with four. It escrows the qualifying winning bid
   of three or four. Before any next tender, completion clears both
   the retail four and the wholesale bid, and failure refunds the
   escrow without collecting four. The buyer balance after settlement
   is its old balance plus four minus the completed bid, or its old
   balance on failure or no award. If a balance cap is imposed, it is
   at least four. Thus every willing household faces a funded buyer.
3. At each willing order a fresh challenger has three and ordinary
   equipment. Funding is independent of the incumbent's objective. It may keep its
   cash outside, or bid on the same
   prices and production options as the incumbent. A bid costs
   nothing unless selected; the lowest feasible bid wins, with a
   fair tie. A selected ordinary challenger can spend three and
   complete the base service without a kit or borrowing. Payment
   of at least three clears before the same date's capacity score.
4. Only paid completion installs the challenger, displacing the
   incumbent irreversibly. A challenger not installed on its entry
   date has no subsequent operating capacity as that firm. A new
   invitation belongs to a distinct founder. The ordinary winner
   owes no kit maintenance, inherits no incumbent debt and retains
   three spendable units after a bid of three, enough for one unit
   of capacity in the same-date score. Retired claims remain their
   owners' claims. No fee, incumbent debt, deadline or lien can
   interfere with that particular deviation in this arm.
5. The challenger first maximizes its own expected discounted
   operating capacity, scored after clearance, with discount
   three quarters and per-date capacity between zero and two.
   Discounted owner cash only breaks primary-score ties. Staying
   out earns zero capacity. Require a continuation best response in
   each reached funded state, including the minimum-bid deviation;
   no external operating-capacity opportunity is in the choice set. A permitted incumbent can invest,
   undercut a bid of four with three, match three, decline or
   randomize. Nothing about its particular objective is assumed.

These conditions intentionally make the funded deviation available at
every surviving history, not just at the initial cash state. If a
proposed rule loses that property, do not apply the bound by analogy.

## Proof: a positive-capacity deviation gives a hazard floor, not a bid prediction

Fix any surviving history just before a willing funded tender and any
incumbent policy. An ordinary no-credit bid of three cannot be underbid.
It wins with probability at least one half and can execute and settle
without another financing decision. On success the entrant gets at
least one unit of current capacity. On any failure to be installed,
it gets zero capacity; its future capacity is nonnegative otherwise.
Its expected primary score from this deviation is therefore at least
one half.

A best response may bid four, invest, or mix. We need only that its
expected score is at least one half. Let `r` be the probability of
successful paid takeover under that response at this funded tender.
If it is not installed, the entrant's own capacity stream is zero.
If installed, its stream has discounted value at most
`2 / (1 - 3/4) = 8`. Thus

```text
1/2 <= best-response score <= 8 r
r >= 1/16 given the willing, funded tender
P(tag loses franchise this date | live at start) >= (1/2)(1/16) = 1/32
```

At every live start-of-date history a willing household arrives with
probability one half. On that event the tag is either already lost by
the time of the tender, or the paid-takeover bound applies. Earlier
permanent exit cannot increase survival. Applying the *conditional*
retention bound at each date gives `P(tag survives n dates) <=
(31/32)^n`, so the franchise is eventually lost almost surely. This needs no independence of actions, past wins,
or displacement events, only the demand and per-history premises
above. Do not substitute the safe deviation's 1/4 unconditional win
floor for the best responder's 1/32 proved floor. No sharp hazard rate
is asserted. If best responses are examined as part of a larger game,
the argument applies to every admissible equilibrium satisfying these
premises; it neither constructs one nor checks completeness.

**Worked ledger.** A willing household of value six brings five, pays
the clerk one, and has four left. At a three-unit winning bid the buyer
locks three of its four, then collects the household's four on delivery
and releases its three-unit escrow, ending with five. It keeps the
one-unit difference. The ordinary entrant starts with three, pays three
for inputs, and clears three back: zero cash profit, but now holds the
franchise and can fund one unit of capacity. The old tag is displaced.
If bids tie at three, the stated coin gives the deviation one-half
success conditional on this demand; that doesn't tell us what every
best response must bid.

## Controls and what would reopen the question

- **Objective and cost control:** the bound uses neither the
  incumbent's weight on purpose nor its add-on cost. Zero purpose and
  free purpose produce the same zero probability of indefinite
  *identity* survival under these premises. That makes this endpoint
  nondiscriminating; finite tenure and paid service before exit could
  still differ and are not estimated.
- **No demand:** with customers always valuing service at two, the
  bound vanishes and there are no paid orders. An ordinary solvent
  firm with no maintenance obligation can remain by never trading;
  this is not success at recurrent paid purpose under competition.
- **Late, unfunded, or changed admission:** if settlement lands after
  scoring, the buyer loses available reserves, a losing/failed bidder
  can return with the same identity, or a single lost order does not
  remove the incumbent, rederive the deviation/payoff bounds with the
  exact timing. Late clearance alone is not proof of survival. Credit
  and strategic default are not solved. Introducing protected status,
  weakening rivals only in the purpose arm, or paying repeated seed
  money to the original firm would not repair the comparison.
- **Empirical boundary:** [E01's evidence assessment][evidence] does
  not connect clearance, investment, and later accepted deliveries at
  the supplier level, much less identify entry or displacement hazards.
  No empirical conclusion or result about Land's general thesis
  follows. The proof does not rule out enduring costly purpose under
  different institutions.

The appropriate next task is to [design or reject a
distinguishing replacement rule](../prompts/125-next-research-step.md).
Check the ledger and the hazard assumptions before designing a grid.
The model's arithmetic can be independently reproduced; this
increment adds no simulator, archive or new Lean theorem.

[draft]: https://github.com/eidolon1222/competition-and-purpose/blob/cc9cba7a288241125393b66af8bea496be2ce002/docs/funded-entry-decision.md
[lr01]: https://github.com/eidolon1222/competition-and-purpose/blob/1656cd5e5ca4e8928d666a66a34264080d489e43/docs/reinvestment-entry-results.md
[cp124]: https://github.com/eidolon1222/competition-and-purpose/commit/1ce2890edf45948e3dbe45d94fa104c274b92864
[evidence]: https://github.com/eidolon1222/competition-and-purpose/blob/cc9cba7a288241125393b66af8bea496be2ce002/docs/payment-linkage-and-literature.md
