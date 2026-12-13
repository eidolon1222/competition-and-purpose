# CP217: who will buy a public confirmation?

**Claim CP217-C (exact finite model):** The material middle seller
buys the public confirmation after its base-service win when free,
is indifferent at a score toll of 17/240, and declines at 17/120.
At the indifference point the same opening score supports three
different joint outcomes. Positive tolls shut off all purchases on
the purpose opening. Neither change alters the strictly supported
opening bids or total chance of late payment in the six arms.

## Registered comparison

[CP215](blank-confirmation.md) compared externally set notice laws.
Now let the actual paid opening winner opt in to a truthful public
report before L, only if the initial notice is blank. The same
right follows the actual winner, regardless of seat; an unpaid
receipt or a timely notice grants no purchase option. Whoever
decides still does not know actual funding. Declining preserves
the unresolved blank, not the unrelated draw. Buying publicly
reveals G to everyone, not just the purchaser. Both continuation
games are held to their CP215 outcomes under pure play. Opening
bidders observe neither G nor later signals when choosing a bid.

The [registration](../configs/voluntary-public-confirmation.json)
keeps grant odds 17/24, delay 1/4 independent of funding, timely
accuracy 3/4, continuation discount 3/4, charge 1, and explicit
B1 dry tender and exit fee 1/14. The blank-and-dry joint chance
7/96 is not a fee. The toll c is a subtraction from the
purchaser's blank-conditional L score only. It is not a
settlement fee, expense in the cash ledger, income to any
seller, or hurdle on working cash.

At each paid blank receipt we check a pure L continuation
for declining and one for each truthful label. The purchaser
compares its own expected scores, without observing the true
state, over every compatible pair of branch continuations.
Retain both modes at equality. Weighted outcome bundles tie
each supported opening score vector to its own settlements,
purchase probabilities and expected score charges. No coordinate
range is substituted for these joint outcomes.

## Worked case

At the material f2 base-service win, the unresolved blank gives
the seller a continuation score of 12/5. With truthful information
the seller retires in the dry state at score 12/5 and waits in
the funded state at score 5/2. Their expectation is 593/240;
subtract 12/5 to get the conditional gain of 17/240. This is
the relevant threshold after a blank, not the smaller
opening-price effect. Multiplying by the one-in-three award
and one-in-four blank gives a 1/12 purchase probability for
this seat if it buys. At a toll of 17/240, the unconditional
expected score charge before discount is 17/2880; after the
3/4 H3-to-L discount it is 17/3840 in the opening score, which
exactly offsets the improvement from information.

At that toll the following are joint outcomes, each with
material f2 opening score 10291/7680 and total H5 paid
chance 17/24. The fees and owner cash refer to the physical B1
exit accounting, not the information toll.

| Response at the named material f2 blank | Confirmation chance | Fresh f5 paid | B1 exit fee | B1 exit owner cash |
|---|---:|---:|---:|---:|
| Decline, wait | 0 | 1411/2304 | 55/2304 | 165/256 |
| Decline, retire | 0 | 493/768 | 17/768 | 153/256 |
| Buy, retire dry and wait funded | 1/12 | 1411/2304 | 17/768 | 153/256 |

Thus payment to the fresh seller can match one refusal outcome
while the exit fee matches the other. The joint buy outcome is
not reproduced by either unresolved pure choice. At zero toll
the material f2 wins buy strictly, while the other two winners
can buy or decline without changing the sale or exit accounting.
Four joint per-seat patterns give total use 1/12, 1/6 or 1/4.
At 17/120 all named paid receipts decline in both objectives.

## Purpose and off-opening alternatives

All three owners are indifferent to free confirmation at the
purpose opening. All eight pure buy/refuse combinations there
give the same score and physical settlement; use can be 0,
1/12, 1/6 or 1/4. Both positive tolls strictly shut off every
purchase on that opening. At 17/240, eight off-opening
purpose f2-win receipts still buy strictly: gross value 7/80,
net value 1/60. Other receipts tie or decline; the zero-toll
gross gain is never negative in the named cases. This does
not establish nonnegative private value of public information
in general.

Both weights have one strictly supported H3 profile at all
three tolls. All sellers bid 3; material f2 offers base, purpose
f2 offers extra and delivers paid extra with probability 1/3.
H5 total paid is 17/24 and paid H5 extra is zero in every
supported outcome. Minimum losses from a best unilateral H3
deviation over admissible continuations are at least 529/2560
(material) and 1883/3072 (purpose).

## Evidence and limits

- **Finite computation:** 69 named receipts, 68 paid and one
  without an award. There are 343 applicable continuation games
  per objective before applying the three tolls. There is a pure
  continuation in every applicable game. Joint-mass and independent
  literal normalized-posterior replays agree on the receipt
  strategy menus, purchase comparisons, 270 H3 profile
  evaluations and joint supported outcomes. The two downstream
  CP215 controls are checked for every arm.
- **Machine-checked:** Lean 4.19.0 verifies eight arithmetic
  statements, including the conditional threshold, toll scaling,
  and worked cash identities. It does not verify the whole game.
- **Empirical:** none. A perfectly accurate public report and
  separable scoring toll are assumptions. We did not observe
  creation costs, willingness to pay, access, credit, or market
  survival, and we did not solve mixed strategies or welfare.
  [Bergemann and Morris (2016)](https://www.econtheory.org/ojs/index.php/te/article/viewArticle/20160487)
  distinguish the game from its information structure; their
  correlated equilibrium concept differs from this public pure
  comparison. This result is not a general test of Land's historical
  selection thesis.

[Replay archive](../studies/archives/competition-purpose-cp217-voluntary-public-confirmation.zip) ·
[Validation](validation.md#cp217-voluntary-public-confirmation-13-december-2026) ·
[Next experiment](../prompts/217-next-research-step.md).
