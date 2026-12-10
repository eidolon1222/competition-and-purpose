# CP146: An expiring kit can make a losing incumbent bid again

**H2, exact conditional best response.** [CP145](h1-continuation-coupling.md)
showed that an extra H2 bidder can reverse two H1 offers, but did not
ask whether that bidder wants the order. Reopen the exact H1 history in
which the fresh entrant won a floor tie and was paid. The original tag
has 1 cash and the last day of a kit, whether it filed base or a costly
add-on on H1. Nothing was paid to the tag on H1. Hold the entrant and
the H2 founder to funded base offers at 3. Let the tag choose all its
feasible actions, including retiring and failing after selection, then
reoptimize at H3 and the final low date L.

**Result:** when H3 is funded, the tag strictly prefers bidding 3 and
completing base, under both the material score and the score that adds
three points for each own paid add-on. At the CP145 H3 reference (only
the new founder offers 3), offering and delivering is worth **1/4**
versus **0** for immediate retirement, in H2-origin score units.
The same strict decision survives both older competitors filing funded
floors as well, at a lower value of **1/8**. The tag is not assumed to
want unprofitable work merely for the sake of activity; an actual
receipt finances another chance to produce.

## Worked example: zero capacity is not zero opportunity

Bidding 3 makes three equal H2 tickets. On the incumbent's ticket, it
spends 1, collects 3, and pays the common charge of 1. This leaves 2
cash and no kit, so ordinary close capacity is **zero**. But 2 at the
start of H3 buys a new kit for 1 and equips a base bid for the other 1.
With one other floor bidder, the tag wins that tender in half the
tickets and closes with kit capacity 2. At discount 3/4, the expected
gain as of H2 is `(1/3) × (3/4) × (1/2) × 2 = 1/4`. No later capacity
is available at the final low date. A lost or failed H2 bid leaves
0 cash, a fully paid H2 charge and the kit expired. Waiting does the
same. The zero balance remains active at H2 close, then defaults at
the next unpaid charge. Withdrawal now is a different status, even
though it has the same primary score.

| H3 funded bids from other firms | H2 floor and deliver | Each other H2 opening | Discounted cash to tag owner, range among best continuations |
| --- | ---: | ---: | ---: |
| 0 | 1/2 | 0 | 0 to 3/8 |
| 1 (CP145 uses the new founder) | 1/4 | 0 | 0 to 3/32 |
| 2 | 1/6 | 0 | 0 to 1/16 |
| 3 | 1/8 | 0 | 0 to 3/64 |
| No H3 tender | 0 | 0 | 0 to 1/4 after floor-and-deliver; 0 otherwise |

The other five openings are wait, retire, 3 with selected failure,
and 4 with either selected action (never selected at H2). Failure is
a refund and no one else gets the order that date. H3 runs every
subset of the old entrant, H2 founder and fresh H3 founder: after
the tag wins H2, the old entrant can buy a kit with its 2 cash, the
H2 founder retains a kit and has 1 cash, and the fresh founder has
seed 3. The same floor actions are funded in the other H2 tickets
too. The tag cannot afford an add-on on H2 or H3, so score agreement
does not identify the motive. Owner cash reports actual sweeps or
withdrawal distributions, discounted from H2; there is no imputed
salvage and no cash tiebreak. With no H3 demand and the same H2
orders, every H2 opening is primary-optimal, even though H2 delivery
can finance a later owner payout.

## Evidence and limits

- **Argument:** With a funded H3 tender and at most these three
  opponents posting simultaneous admissible quotes, a financed
  floor offer has at least one of four fair tickets. This gives
  the executing H2 floor deviation at least 1/8 if the tag gets
  paid whenever it is selected and delivers. If H3 availability
  is only known to occur with probability at least `q` conditional
  on the tag's paid H2 ticket, the same feasible policy guarantees
  `q/8`. The bound does not require the other sellers to choose to
  bid, and does not apply if those tickets, funding or payment
  assumptions fail.
- **Exact finite computation:** 18 cases, six H2 openings each.
  The pinned CP127 book is replayed 1,494 times, including 18
  rejected over-budget offers and 36 selected-failure branches.
  The independently written arithmetic program agrees on all
  108 score and cash-range triples.
- **Lean:** seven standalone declarations check cash after
  expiry, base/add-on affordability, close capacity in the
  funded and dry cases, and scaled ticket arithmetic. They do
  not verify the ledger or prove any market equilibrium.
- **Strongest objection:** allowing this incumbent to compete
  on H3 after it is paid on H2 changes the continuation CP145
  used to compute the entrant's H1 reversal. The incumbent's
  incentive does not establish that the entrant still prefers
  premium, or that the H2 founder wants to bid. No long-run
  ranking, calibration, empirical observation, or new verdict
  on Land follows from this result.

[Prospective registration](../configs/incumbent-reentry-incentive.json) ·
[Exact source, tests and outputs](../studies/archives/competition-purpose-cp146-incumbent-reentry.zip) ·
[Next task](../prompts/146-next-research-step.md)
