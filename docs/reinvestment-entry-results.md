# When a receipt clears before the next tender

LR01 executes the [prospective two-tender design](reinvestment-entry-design.md), [frozen before calculation](https://github.com/eidolon1222/competition-and-purpose/commit/9adb1c6e43fa6c2c3d364328650db7db69d8f9ab). Both vendors can invest or retain cash, decline an order or deliver, and buy the add-on. The material competitor best-responds at every observed decision. The buyer has six cash units for two orders. The primary endpoint is A's probability of qualifying at the second award after its maintenance and investment decisions. Each result averages two equally likely public priority calendars.

| A's objective | Physical add-on cost | Eligibility, late / early | Expected actual add-ons by A, late / early | Expected terminal cash A, late / early |
| --- | ---: | --- | --- | --- |
| Cash | 0 | 1/2 / 1 | 0 / 0 | 3 / 3 |
| Cash | 1 | 1/2 / 1 | 0 / 0 | 3 / 3 |
| Cash plus 3 per add-on | 0 | 1/2 / 1 | 1 / 1 | 3 / 3 |
| Cash plus 3 per add-on | 1 | 1/2 / 1/2 | 1/2 / 1/2 | 3 / 5/2 |

B qualifies with probability 1/2 under late payment and 1 under early payment in every row. Each vendor wins exactly one order on every realized path. B's terminal cash is three throughout. Changing a qualification probability need not change allocation. Both sellers get to compete at both dates, but no seller wins both tenders on these paths. The actual add-on is delivered at most once by a given vendor.

**Worked adverse case.** Give A first priority, a value of three for the add-on and an add-on cost of one. A spends all three opening units to deliver it. Early clearance restores three before maintenance. Paying one leaves two. B upgrades and holds second-tender priority. A could spend one to upgrade and qualify too, but B would still win. A retains the two and falls short of the unupgraded input cost of three. It finishes with two while B has three. In the late arm A has no cash for maintenance, exits, and ultimately collects its three-unit invoice. Its terminal cash parity there partly reflects the rule that an exited vendor has no later maintenance recovery obligation. Qualifying, being able to buy qualification, winning and finally having money are different outcomes.

**Neutral and favorable comparisons.** With a zero-cost add-on, purpose changes actual service on every path without changing eligibility or cash. With a positive cost, a purpose vendor can act on its objective despite equal *final* cash in the late arm, but its use of one unfunded maintenance payment and a finite ordinal tie rule matters. The complete [decision records](../studies/two-tenders-results.json) retain alternatives, ties, actual work, both cash balances and the buyer's final balance. The fixed-response copying control permits material A to optimize against B's entire purpose-game contingent plan. Best cash was three in all 16 calendars, weakly above the copied policy on each.

The [backward-induction program](../studies/two_tenders.py) posts cash transfers and checks conservation. A [separate exhaustive checker](../studies/check_two_tenders.py) reconstructs terminal cash algebraically, then collapses the tree from its leaves. It agreed on 16 complete paths, all 284 decision nodes and all fixed-response bounds. The result file's SHA-256 is `7a30eac9f11d0eab09dd01012dc1f340d6b87c4b0bc430eaec76d09e9f3470a5`.

```sh
python studies/two_tenders.py --check studies/two-tenders-results.json
python studies/check_two_tenders.py studies/two-tenders-results.json
```

The strongest objection is that the buyer's fixed budget and public priority calendar jointly protect the division of awards. Purpose changes service and sometimes makes A poorer, yet the experiment contains no stationary market or flow of entrants. At a price of three, a nonreplenishing budget of six funds at most two completed orders. Indefinite **paid** recurrence in that budget is impossible by accounting. Neither this obstruction nor finite eligibility establishes a general survival result. See the [continuation review](../prompts/post-two-tenders-review.md).
