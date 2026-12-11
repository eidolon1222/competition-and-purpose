# CP168: the final fresh seller sometimes would not make the held bid

**Exact terminal model.** Earlier runs held the fresh H5 seller to
either quote 3 or 4. We opened all its affordable H5 actions while
keeping the earlier history fixed: f2 was actually paid at H3 quote 3
after either base work (BB) or the paid extra (BA); both L charges and
all four L action profiles remain. Both original objectives for f2
are included. The fresh seller has the same material objective and
owner-payout weight as the material incumbent. It arrives with 3
cash and no kit, as before. It can sit out or retire under a funded
order; choosing to retire is **after** joining and paying any H5
charge, not a way to pocket the entire endowment. H5 demand is known
at the terminal decision. Dry H5 preserves the old fresh wait and
all focal no-order responses.

## Does the held quote survive?

Each entry below is a **two-focal-seller pure response with the
fresh action held fixed**. A held response survives only if the
fresh seller itself has no profitable unilateral deviation at the
same profile. We keep all best-response ties.

| Forced fresh bid | Held focal responses | Fresh strictly deviates | What it prefers |
|---|---:|---:|---|
| Kit and deliver at 3 | 40 | 12 | Retire in all 12 |
| Kit and deliver at 4 | 48 | 25 | Retire in 22; quote 3 in 3 |
| Both | 88 | 37 | Retire in 34; quote 3 in 3 |

The full simultaneous game has at least one pure response profile
in every case/objective cell: 124 funded profiles and 40 inherited
dry profiles across the tested cells, counted separately when the
objective differs. Profitable fresh deviations are a count of
conditional plans, not 37 markets or an estimated rate. Some held
quotes do survive. There is no single predicted fresh price from
this model.

## Worked case: keep competing or take the cash?

Take BA, zero L charge, f1 retires at L, and f2 waits. It opens
H5 with 3 cash and can afford a kit, base input and extra input at
one unit each. The fresh seller can afford the same menu, but its
score values only capacity plus four-fifths of an actual owner
payout.

- With f2 buying a kit, quoting 3 and delivering the extra,
  the fresh seller's held quote 3 ties. Its capacity is 2 on
  winning and 1 on losing, so it scores 3/2. If it retires after
  paying the charge, its owner gets 2 cash for score 8/5, a
  strict improvement of 1/10.
- Quote 4 against that same f2 offer loses for sure. The fresh
  seller already paid for the kit and scores 1, so retirement
  improves its score by 3/5. Against a rival also bidding 4 in
  a different held material case, cutting to 3 instead wins
  outright and raises fresh score from 3/2 to 2.
- When all three sellers can respond in the worked BA purpose
  case, the only pure profile is f1 inactive, f2 kit/floor/extra,
  and fresh retire. f2 is paid for the extra with certainty and
  scores 5; the fresh owner's payout score is 8/5. With material
  f2 under that same history, its retirement can instead leave
  the fresh seller the sole bidder at 3. That held floor is a
  best response and has fresh score 2.

Under the L charge of 1, the BA f2 seller has only 2 cash.
It can pay for a kit and base input, not a kit and the extra.
The fresh seller still arrives with 3. Equal action rules do not
make different cash histories equally feasible. A selected
failure returns the entire escrow and does not pay another seller;
an unselected promise to do extra never incurs paid extra costs.

## Reproduction and limits

The archive records all 2,370 action triples across 32 physical
cells and all 3,066 named settlement tickets (1,458 possible
selected failures), including 30 dry tickets. A funded cell can
also have no bidder after all choices; it is not the same state
as no funded order. Both absolute counts and ticket masses are
recorded. The native ledger matches 372 held focal matrix entries,
the original quoted receipts, and the relevant CP166/167 pure
conditional terminal choices. The direct independent wallet and
response solver matches every normalized ticket digest, complete
pure profiles, and all held deviation gains. Exactly 6,170 native
and charge-adjusted ledger replays, including prefix checks,
were reserved prospectively below the 16,000 cap.

**Lean:** Eight small declarations check exact worked margins,
the kit/extra cash guard and escrow arithmetic. They do not prove
the ledger implementation, identify behavior in data, or validate
the entire game.

**Strongest objection:** The endowment, arrival, and score remain
stipulated. The final score counts **payout**, not every unit of
retained cash, except through capacity. That is why some isolated
3 and 4 quotes can tie. This study does not allow skipping arrival
with the endowment intact, introduce a borrowing market, price
external demand, or re-solve L or H3. It tests a terminal best
response rather than Land's empirical or philosophical claim.
See [registered design](../configs/final-fresh-bid-response.json)
and [the next test](../prompts/168-next-research-step.md).
