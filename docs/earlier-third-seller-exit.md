# CP175: The added bidder only stays if demand is likely enough

**Exact finite result.** CP174 showed that a third earlier seller (f3)
could lower the price of a final order when it was held in the market.
When it can retire *before* learning whether that order is funded,
the lower-price result is conditional. After f3 was actually paid at
H3 and the low-date charge is zero, f3 waits only above a funding
probability of **41/45** and is indifferent at that boundary, on the
registered supported continuations. The original two sellers retain
the same supported choices and all five of their previous interior
cutoff occurrences. No result here estimates an actual market's odds.

## Matched question

[CP174](fourth-funded-settlement.md) compared a fixed-passive f3 with
one that can bid on a funded final date. The
[CP175 registration](../configs/earlier-third-seller-exit.json)
keeps the early bids, three possible actual payees, charges 0 and 1,
both focal objectives, and the fresh f5 wallet. It adds one choice:
f3 can wait or retire at the low-demand date L, at the same time as
f1 and f2 and before the funding draw. Dry H5 f3 is still passive
when it waits; funded H5 f3 has the full feasible menu. The settlement,
retained cash coefficient 1/4, owner payout coefficient 4/5, and
discount 3/4 are unchanged. Only a paid add-on earns the purpose score.

For each of eight L profiles, a complete continuation chooses one
pure joint H5 reply profile in each demand branch, including branches
not reached by the chosen L profile. A deviation flips one L action
while keeping that same full continuation specification. The earlier
payoff adds L productive capacity, the value of the actual L owner
payout, and discounted expected H5 value. Retired cash pays out
once, at L, and is not scored again at H5. H5 responds after funding
is observed; L does not. No action is picked using advance knowledge
of the draw.

## Worked case: f3 was paid, the L charge is zero

Use BA, material or purpose f2, and hold both focal sellers' L actions
at retirement. F3 then has 3 cash and no surviving kit. Retiring at L
pays 3 out immediately, for a score of **12/5**. Waiting earns 1 unit
of current capability. If H5 is dry, f3 keeps 2 cash after the active
charge, with score **1/2**. If funded, f3 and f5 tie at price 3; f3's
expected terminal score is **2**. Thus, for funding probability p,

```text
wait score = 1 + (3/4)((1 - p)(1/2) + 2p) = 11/8 + (9/8)p
wait minus retire = -41/40 + (9/8)p
```

At p = 3/4, waiting is worth **71/32**, so retirement leads by **29/160**.
On the funded branch, f5 now wins alone at price 4 and the buyer keeps
nothing. If f3 had waited, the two sellers would split the award at
price 3 and the buyer would keep 1. This is a distinction between the
conditional price and the probability of reaching that branch: with
funding probability 3/4, the forced-wait comparison paid each seller
with unconditional probability 3/8. With retirement, the sole payee
f5 is paid with probability 3/4. The dry probability remains 1/4.

The analogous charged case is a negative control. With f3 paid, both
focal firms retiring, and charge 1, the f3 waiting margin is
`-113/80 + (3/4)p`; it is still **-53/80** at certain funding.
For the zero-charge worked case, the two focal profiles are WR and RR
on both sides of 41/45 (the W/R notation refers to f1 then f2). At
the cutoff, both f3 moves are supported with each of those two profiles.

## Verification and limitations

- We covered 96 L prefixes and 192 dry/funded cases: 31,584 joint
  final action profiles, 43,392 named settlement tickets, and 20,712
  refund tickets. Refund-ticket counts are not observed refund rates.
- All waiting cases regenerate the CP174 digests. All 7,500 retired
  final tickets match the CP172 projection on the other sellers,
  including ties, failure flags, and buyer flows. The original and
  charge-amended native ledgers made 15,202 calls including setup and
  retired prefixes. At charge 1 their complete replay matches; at
  charge 0 the original-charge engine is a pre-L control, not a second
  valid final replay with the same affordability constraints.
- A separate direct wallet replay matched all 192 case digests, the
  96 L prefixes, and the exact terminal pure replies. Both L solvers
  matched at the named roots and intervals, with no missing H5 pure
  continuation or empty L support. All 24 arms reduce to one exact
  affine-score group each; the 107,584,964 complete labeled selectors
  across arms are multiplicities, not selection probabilities.
  The original five focal cutoffs persist; the four additional
  occurrences of 41/45 are one value repeated across BB/BA and two
  objectives in the paid-f3, zero-charge slice.
- Eight Lean declarations check exact cash, score, cutoff, and award
  arithmetic. They do not prove the Python replay, completeness of
  markets, or a philosophical or empirical claim. The combined
  explicit operation tally is 1,080,213 against the two-million cap.
  See the [archived reproduction entry](../studies/archives.json).

**Strongest objection.** Once f3 waits through L, the unfunded H5
branch still forces it to stay active. It cannot retire there to
recover its remaining cash. That could systematically lower the
value of waiting. Early H3 behavior is held too, and the owner weights,
funding odds and cash constraints are stipulated rather than estimated.
This is a finite conditional pure-game result, not a survival forecast,
full-game equilibrium, empirical validation, or a verdict on Land.
[Next: let f3 choose after a dry H5](../prompts/175-next-research-step.md).
