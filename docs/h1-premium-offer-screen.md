# CP144: The losing premium is not rescued by two more tenders

**H2, one-window deviation certificate.** At the matched costly
[CP143 H1 opening](premium-phase-exit-timing.md), the original firm with
either objective buys a kit, offers 3, and completes if selected. CP143
holds the fresh material founder to a kit and an offer of 4. It loses
that tender. **Allow the founder to stay and bid on H2 and H3.** If both
later dates have at least one other funded floor bid, then even its best
favorable four-date primary score after that H1 premium is **41/32**.
It can guarantee **3/2** by buying a kit, offering 3 for base work,
delivering if selected, and withdrawing on H2. The strict gap **7/32**
rules out the prescribed premium opening in this window; owner cash
does not break a strict primary inequality.

This takes away CP143's forced immediate withdrawal, not the
requirement that later floor offers occur. It is not a replay of
[CP129's H3/L/H1 held-price cutoff](continuing-tender-floor-screen.md)
or [CP130's one-terminal-tender mutual support](continuing-tender-terminal-support.md).
It does not rely on [PR #6's premise for receipt-free paths][receipts]:
a new founder who lost H1 can **earn two later receipts** here.

## The paths by hand

Both H1 firms open with 3, no kit. All offers are simultaneous; a
cheaper funded bid wins, equal floors get fair tickets, and a failed
award is refunded without reoffer. Every kit costs 1 and lasts its
purchase date and the next date. Upkeep is charged after settlement,
including at withdrawal. The cash cap is 4, extra work costs 1, and
the H1 entrant values its financed capacity, with discount weights
1 on H1 and 3/4 of the preceding weight on each subsequent date. Nothing past L enters the score. Both H1 firms
have the same production menu and may keep bidding, regardless of
the motive assigned to the incumbent. Only the incumbent's H1 plan
is fixed for this deviation.

- **Buy the kit and lose at 4.** Close H1 with 1 cash and a usable kit,
  hence capacity 1. On H2 you can pay the 1 input with that kit.
  If you win a floor tie and are paid 3, close H2 with 2 cash after
  upkeep, no kit and zero financed capacity. If not paid, close with
  zero cash and no kit; you cannot finance an H3 bid. A live firm with
  zero cash is not automatically out: default occurs on a later
  uncovered charge.
- **Two later paid receipts are possible.** From the paid H2 close
  of 2, buy a new kit, fund base work and tie at 3 on H3. Capacity is
  2 if paid, zero otherwise. The H3 award probability is at most 1/2
  at every relevant history, just as on H2. By conditional probability,
  even an adaptive policy gets both payments with chance at most 1/4.
  Later rivals need not choose independently. L has no tender and
  gives zero capacity: the H3 kit expires and at most 1 cash remains
  after the charge. The best-case total is
  `1 + (3/4)^2 * (1/4) * 2 = 41/32`. Bidding the floor on both dates when feasible attains that expected
  bound in the reference continuation with exactly one other floor
  each date and no competing older offers.
- **Buy the kit and offer 3 instead.** Against either CP143 incumbent
  plan, the fair H1 tickets produce capacity 2 if this new seller
  supplies base and 1 if the tag gets the award. Withdrawing on H2
  makes all further own capacity zero, for exactly `(2+1)/2 = 3/2`.
  This complete policy needs no later bids to go its way. H1 ownership
  of the order really changes: the incumbent closes with 1 if it
  loses, or 3 for base vs 2 for the costly add-on if it delivers.
  These are cash and paid-delivery differences, not exit probabilities.

## Guardrails and controls

| Fresh opening | Required other floor H2 | Required other floor H3 | Upper own capacity score |
| --- | --- | --- | ---: |
| Kit and offer 4 | Yes | Yes | 41/32 |
| No kit, offer 4 | Yes | Yes | 57/64 |
| Wait without a kit | Yes | Yes | 57/64 |
| Kit and offer 4 | Yes | No | 25/16 |
| Kit and offer 4 | No | Yes | 83/32 |

“No” allows an uncontested funded offer, not guaranteed absence of
all bids. Against a compulsory floor an eligible own floor receives
a fair ticket with probability at most one half; other funded bids
can lower that probability. The maximum in the reference calculation
is an upper bound because it includes delivering on the fair tie
and obtaining no receipt (wait or fail). At any public history a
smaller receipt probability is a mixture of those two endpoints for
that action, evaluated with the upper envelope of later values. On an
open date the upper envelope allows either a sure win or no receipt.
This is a projection for bounding one agent's value, **not** a
claim that whole-market history can be discarded. The no-kit high
bid and waiting leave the same own physical state at H1, not the
same visible offer. Removing either later floor makes this specific
lower-versus-upper comparison inconclusive. An upper value above
3/2 is not evidence that the premium is supported.

**Strongest objection.** The short score stops at L and the two
rival floors are maintained, not derived as best responses. A real
continuing founder can value later dated capacity or face strategic
withdrawal and other bids. This does not exclude premium openings
when the incumbent itself also offers 4, solve mixed or pure
equilibrium, or overturn CP143's conditional simulation timing.
What it excludes is treating the original losing premium as
incentive-supported in this narrower, more permissive return-bid
experiment. No new empirical observations or general verdict on
Land. [Markov industry dynamics][ep] is context for why entry and
investment reactions would matter, not evidence for the floor premise.

- **Exact finite calculation:** five focal upper values; 68
  cached date/state nodes including stopping nodes and 172 continuation
  ticket branches. The import-free oracle reproduces all five values.
  A separate pinned CP127 book checks 362 reachable ledger dispositions
  across both incumbent motives, including 12 H2-paid and 34
  refunded/no-reoffer comparisons. Counts are checks, not frequencies.
- **Machine-checked:** seven Lean statements about funded options,
  cash, capacity and the strict scaled inequality. The conditional
  probability and upper-envelope arguments above are mathematical
  explanations, not Lean refinement of the Python solver or a
  theorem about the real market.

[Prospective registration](../configs/h1-premium-offer-screen.json) ·
[Exact source, tests and outputs](../studies/archives/competition-purpose-cp144-h1-offer-screen.zip) ·
[Next task](../prompts/144-next-research-step.md)

[receipts]: https://github.com/eidolon1222/competition-and-purpose/blob/e612ae5282075210595eba236938a4ce771aa225/docs/continuing-market-receipt-bound.md
[ep]: https://doi.org/10.2307/2297841
