# CP145: Winning today can change who competes tomorrow

**H2, conditional proof and exact finite boundary.** CP144's
[short-window comparison](h1-premium-offer-screen.md) held two later
funded floor bids in place. Compare the same two opening offers here.
A fresh material seller buys equipment and offers either 3 or 4
against the funded incumbent's 3. It delivers base if selected.
Both incumbents tested, material base and costly-purpose add-on,
use their exact CP143 opening. A floor offer ties; a premium loses.
The fresh entrant closes with cash 3 and a live kit and capacity 2
if it wins the tie. If it loses, it closes with cash 1 and the same
kit life and capacity 1.

## Matching the future makes the floor incentive persist

For any positive-length horizon where the two alternatives face
**the same exogenous future opportunity and ticket law**, the
floor's capacity advantage is at least **1/2** in expectation,
including the current date. This is a handwritten policy-copy
argument, not an extrapolation from a long simulation.

Run the poorer policy internally from its virtual cash/kit state,
using only the opportunities and award information available at
the relevant decision time. At each date the richer seller can
copy a poorer seller's purchase, bid, work or withdrawal. The
copied bid faces the same other offers, award ticket and recourse
conditions; the proof cannot reuse the same random number if it
is applied to a different menu of competing bids. Nonnegative
common expenditures and identical receipt permit ordered balances.
Subtracting the common charge and capping cash preserves order.
A richer state can replicate the kit age; if the poorer seller
defaults it has zero capacity thereafter. Copied voluntary
withdrawal also leaves zero capacity. Thus the richer state can
secure at least the poorer policy's remaining discounted capacity.
The losing floor ticket starts exactly where the losing premium
does. The winning floor ticket gains one H1 unit with chance 1/2
and has no smaller best continuation capacity. The proof covers
any finite horizon, or an infinite one with summable nonnegative
discount weights and H1 unit weight. It does not rank distinct
withdrawal times or prove equal owner payouts or shared
continuation from equal motives.

## A real funded response reverses the two tested openings

Keep the same four dates, cap 4, extra cost 1 and discount 3/4.
Now let rivals react to **who was actually paid** on H1. If the entrant was
paid, the H1 loser (the incumbent) has 1 cash and the last
day of its kit, enough to fund base; the H2 founder separately
buys a kit with its seed. Both offer 3 and would deliver, making
a three-way H2 tie. They withdraw on H3, when the new founder
offers 3. If the incumbent instead received H1 payment, it
withdraws and the next two founders stand out. An H1 failure
would be treated as no entrant receipt, not as paid; no H1
failure occurs in the two committed opening plans. No credit,
guaranteed replacement or special type-specific action.

| Continuation | Entrant H1 wins | Entrant H1 loses | Floor minus premium |
| --- | ---: | ---: | ---: |
| Shared future: one other floor on H2 and H3 | 851/256 | 41/32 | **523/512** |
| Paid-winner response: one H2 rival, one H3 rival after entrant wins | 851/256 | 211/64 | **7/512** |
| Paid-winner response: two H2 rivals, one H3 rival after entrant wins | 393/128 | 211/64 | **−29/256** |

All totals include H1. After an H1 loss under the response
rule, the entrant's capacity path is **1, 1, 2, 1**: use the
old kit to sell at 4 on H2, buy a new kit to sell at 4 on H3,
then have 3 cash with no kit after L. After an H1 win, the
focal H2 floor wins at probability (p=1/3), versus (1/2)
if the incumbent abstains. Its close cash is 4 on a win and
2 otherwise. The H3 best capacity is then 2 or 1 in expectation,
respectively. L capacity is 1 only if the H2 winner also wins
the last fair tie. The H1 winning branch is therefore
`2 + (3/4)p + (3/4)^2(1+p) + (3/4)^3 p/2`.
On the new strong-response path it is worth **less** to win
H1. Premium avoids that branch: it scores 211/64 versus the
floor's 815/256. This is not a ranking of all H1 opportunities,
and neither reacting bidder's behavior is derived as its own
optimal strategy. The same receipt-conditioned policies apply
under either tested incumbent motive.

## Evidence and limits

- **Mathematical:** the common-environment coupling holds under the
  declared exogenous opportunities and information. The response
  example breaks that assumption without changing the bid or finance
  rules. A response can also depend on earlier offers, payoff types
  or cash; this test does not estimate which responses occur.
- **Exact finite computation:** 1,466 step/order comparisons,
  1,046 reachable book dispositions against the pinned CP127 ledger,
  including 24 three-ticket branches; the other implementation
  matches all three profiles and 15 fractions. The two incumbent
  motives match for these values but have different H1 add-on
  deliveries. Counts are checks, not observations.
- **Machine-checked:** six Lean declarations check affordability,
  matched cash and financed capacity arithmetic and scaled gaps.
  Lean does not verify the full policy-coupling argument, code
  refinement, or the choice of strategic rivals.
- **Strongest objection:** exact post-win competition is stipulated.
  Cash still helps under truly matched opportunities. This is a
  case where tomorrow's competitors differ, not a result that cash
  is harmful. The witness ends at L; no equilibrium, population
  exit rate, empirical calibration, or general verdict on Land.

[Prospective registration](../configs/h1-continuation-coupling.json) ·
[Exact source, tests and outputs](../studies/archives/competition-purpose-cp145-continuation-coupling.zip) ·
[Next task](../prompts/145-next-research-step.md)
