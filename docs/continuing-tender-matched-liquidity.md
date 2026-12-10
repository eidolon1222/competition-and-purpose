# CP131: One retained unit can determine the next funded bid

**H2, exact held continuation.** In [CP130](continuing-tender-terminal-support.md),
a neutral bidder with 3 cash could pay for an extra deliverable and
end with the same closing capability and owner payout as a base-only
sale. It kept 2 instead of 3 cash. Under an identical next losing
ticket and maintained tender calendar, the difference can determine
whether that **same firm** can fund the next bid. It need not exit.

**Strongest objection.** This is a feasibility contrast holding rival
plans, entry, demand and decision rules fixed. The previous terminal
support result does not certify those plans when the firms can look
ahead. The original firm might decline the add-on, change the bid,
get another receipt, or wait. There is no estimate of the prevalence
of these paths or proof of recurrent selection against purpose.

## Design

[CP126](continuing-tender-design.md) and its
[CP127 ledger](continuing-tender-ledger.md) supply the resources and
settlement clocks. CP130's literal H3,L prefix gives A (the original
tag or that day's new firm) opening cash 2 or 3 at H1 with an expired
kit. New B joins once with an independent 3-cash seed. At H1, both use
CP130's kit-plus-floor bids with cost 0 or 1 for B's chosen add-on.
For each pairing and fair ticket, replay checks the exact CP130
support and selected execution row under both scoring rules. Those
supports apply to H1 in isolation, not to the full extended horizon.

H2 and H3 are willing dates in the prescribed calendar. On each,
a distinct independently funded rival enters with a kit and bids 3.
Other incumbents wait. B bids 3 with its existing kit on H2; on H3
the kit has expired. On H3 either buy a new kit only when both inputs
are funded (*guard*) or buy if the kit alone is affordable and check
the bid (*probe*). The latter can burn cash; an unfunded request is
not an offered bid. Nobody is prioritized. Both selection ranks are
retained at each date, and only the funded rival wins a singleton
menu. Those replicated singleton tape rows do not create a second
distinct award. Receipt, cost, cap 4/8, A-origin and the H1 losing
ticket all remain in the output.

## Worked case and controls

Select B's winning floor ticket on H1 and the rival's winning ticket
on H2. Both histories settle the same base price, have the same H1
owner payout of zero, and pay the same H2 upkeep. No new seed goes to
B on either later date.

| B path | Cash after H1 | Cash after H2; kit expired | H3 floor with new kit |
| --- | ---: | ---: | --- |
| H1 base only, no H2 receipt | 3 | 2 | Funded; ties the rival |
| H1 paid add-on, no H2 receipt | 2 | 1 | Cannot fund both inputs |
| H1 base only, B wins H2 | 3 | 4 | Funded |
| H1 paid add-on, B wins H2 | 2 | 3 | Funded |

When B cannot fund both inputs, guarding pays its one-unit H3 charge
and ends active at zero. Probing spends that unit on the kit, receives
no funded offer, misses the charge and defaults. The rival executes
the buyer's order either way. When B *can* fund the bundle, it wins
only on one of the two H3 ranks. The observed funded entry difference
is not itself equivalent to exit, household harm, repeated paid
purpose, or an equilibrium.

With no add-on cost the funding contrast vanishes. On H1's losing
ticket no add-on is paid, so it is not a paid comparison. In a separate
off-support liquidity control, both H1 bids are 4, not 3. If B wins
and pays cost 1, its extra wholesale unit restores the same cash as
floor-price base delivery. The subsequent B ledger and H2/H3 tender
outcomes match under held tickets. H1 buyer payout is **0 instead of
1**, so this is not constant price, unchanged buyer economics, or
evidence that a premium can clear against a floor bidder. No borrowed
or outside replenishment is supplied to B.

## Evidence receipt

- **Exact finite computation:** 512 floor rows and 64 premium control
  rows, at five dated ledger steps each; archived projections cover
  the final 1,728 dated records. Among 256 floor base/add pairs, 32
  paid costly H1/no-receipt H2 pairs have the H3 funding contrast,
  and 32 paid costly H1/receipt H2 pairs do not. In the 32 funding
  contrast cells, 16 guard and 16 probe records distinguish zero cash
  from default. There are also 128 H1 loser controls, 64 free-paid
  control pairs, and 32 paid premium paths matched to a floor base
  path. These counts describe the registered grid, not population
  frequencies.
- **Machine-checked:** eight Lean statements check the relevant
  arithmetic gates, premium cash match, buyer payout distinction and
  kit/charge budget. They do not certify the transition implementation
  or solve any continuation strategy.
- **Empirical:** no new field evidence, identified motive, estimated
  failure risk, or general verdict on Land's thesis.

[Archive](../studies/archives/competition-purpose-cp131-matched-liquidity.zip) ·
[Validation](validation.md) · [Next prompt](../prompts/131-next-research-step.md).
Run `python studies/verify.py python` and `python studies/verify.py lean`.
After extraction, `python matched131.py --out replay.json --literal-out /tmp/cp131-ledger.json`
emits a compact report and optionally the complete dated postings;
`python oracle131.py` independently checks the compact report.
