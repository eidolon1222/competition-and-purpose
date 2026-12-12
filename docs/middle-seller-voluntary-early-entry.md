# CP186: the middle seller can abstain but still bids at the tested points

**Result (exact computation at the registered probes).** Giving the middle
seller a genuine choice to stay active without bidding did not change the
supported early outcome in any of the twelve comparisons. At both
objective weights, **both** of its bids strictly beat waiting against all
four pairs of outer-seller actions. The material seller chooses base;
the purpose seller chooses paid extra. The two outer sellers still
strictly prefer bidding, including in the new counterfactual where the
middle seller waits. These are three fee/funding probes with both
intermediate charges and both objectives, not a continuous result.

| Middle seller's objective | Smallest base-over-wait gain | Smallest extra-over-wait gain |
| --- | ---: | ---: |
| Material | 11/15 | 8/15 |
| Purpose | 11/15 | 23/15 |

The minima are over the registered points, the rivals' four possible
action combinations, and compatible complete pure continuation
selections. Being willing to bid for extra work is not the same as
preferring it over base: under the material objective, the extra bid
still beats abstaining but loses to the base bid.

## What changes when the last compulsory bidder can wait?

[CP185](continuous-three-seller-early-support.md) closed the whole
fee/funding square with the first and third sellers free to stay active
without bidding, but the middle seller still had to make one of two
price-3 bids. CP186 adds the same middle-seller wait action for both
types. It pays the same service charge, doesn't buy anything or place a
bid, doesn't produce or get paid, and remains active. Its inherited kit
expires on the usual clock: it enters L with 2 cash and no kit if it
waited. Neither the price, the cost of the extra, the other players'
options, nor financing changes.

In particular, when all three wait there is **no early award**. The
buyer has 4 cash at the start and end, with no escrow, wholesale
payment, retail proceeds, refund, or payout. Each seller remains
active, with cash (1, 2, 2). A later order is still possible. In the
paid cases, the buyer reserves and pays 3, then receives 4 retail and
sweeps 1, ending at 4. A no-award history is neither an unpaid failed
sale nor a named payment to the middle seller.

**Worked example.** With later funding 3/4, exit fee 1/6 and no
intermediate charge, let both outer sellers bid. The material middle
seller receives a model score of 17/5 when paid for base and 6/5 on
either of the two losing tickets. Its three equally likely tickets
average 29/15. If it waits, only the two outer sellers can be paid;
the middle seller gets 6/5 in either history. Base gains 11/15.
The extra bid earns 14/5 when paid under the same material objective
and 6/5 on either loss. It averages 26/15, still 8/15 above waiting
even though the extra costs something and earns no purpose score.

## Exact scope and independent checks

- The study has twelve early profiles and 21 public histories: sixteen
  unchanged and five new, including the no-award history. Eighty
  new intermediate charge/action prefixes retain both final demand
  arms even at zero probability. The funded feasibility census holds
  33,600 joint terminal action profiles and 48,456 named tickets,
  including 23,412 failed awards. These are count occurrences, not
  observed frequencies. There are 522 dry tickets at each fee anchor.
- Native buyer, seller, service, kit, and payout conservation checks
  match a separately booked direct wallet. 1,336 genuine first-cover
  native witnesses check all 1,312 seat classes and 608 buyer classes
  of the actual new cases. Equal menus can share search schedules
  (39 distinct). Receipts can share replay work only after matching
  the actual component and buyer maps (43 distinct); 40,812
  exact funded tickets are scored and digest equality expanded to
  the original 48,456. Reusing the CP184 terminal code does not infer a
  sale from the buyer having funds. Native calls are 4,929 against a
  raw unreduced count of 99,169.
- Both strategy algorithms agree on all 252 local history witnesses and
  counts, 144 early profile correspondences and 576 directed gain
  comparisons. All twelve CP184 finite cases are recovered with the
  middle wait action removed, including support and exact payoffs;
  eight held CP185 endpoint controls match as well. A complete plan
  covers both of the middle seller's possible deviations at a profile,
  not just one neighbor. It preserves all payee histories and both
  demand branches, including zero-weight branches. No tested complete
  correspondence lacks pure support. At each probe there is one
  score-distinct early join, not one underlying continuation label.
- The [archive](../studies/archives/competition-purpose-cp186-middle-seller-voluntary-entry.zip)
  gives both physical and strategy recurrences, the original ledger
  data and separate counters. The canonical replay uses 1,053,903
  counted operations; including the separate raw independent
  feasibility survey gives 1,345,401. Ten focused Python checks and
  eight audited Lean 4.19.0 declarations verify selected budgets,
  conservation identities and arithmetic. Lean does not prove the
  simulation or the result for all parameters.

**Strongest remaining objection:** the full fee/funding square has
not been closed in the new twelve-profile game. Sharing other-seller
winner wallets between bidding and waiting does not authorize assuming
the same continuation after different public offers. The model
still fixes technology, price, buyer and no-credit rules and takes a
finite horizon. It does not show real market motives, mixed
equilibria, or long-run survival.

[Next experiment: check the whole square with the middle seller free to wait](../prompts/186-next-research-step.md).
