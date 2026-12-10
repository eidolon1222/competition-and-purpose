# CP130: The floor is supported in a two-bidder final tender

**H2, exact finite pure supports.** CP129 held the last entrant's
bid at 3. In the two cash states used there, both active decision
makers choose 3 in every pure mutual best response of the **last
tender alone**. They also always buy a kit in those supported openings.
The result holds for primary capacity alone and when actual
same-date net owner payouts break primary ties. It is not a solution
of the continuing market.

**Strongest objection.** This is a fixed-state last-period game with
other incumbents passive. A finite objective values immediately
affordable capacity and actual payouts, not next-day leverage.
Another live bidder or another date can change what counts as an
optimal response. Do not treat the screened floor as compulsory in
earlier tenders or apply a geometric exit bound to the full market
from this result.

## Held state and simultaneous choices

The [CP126 economics](continuing-tender-design.md) and
[CP127 physical ledger](continuing-tender-ledger.md) are unchanged.
From [CP129](continuing-tender-floor-screen.md), fix a kit-and-base H3
sale at 3 or 4, pay the charge on L and let that kit expire. At H1 the
now-incumbent A has cash 2 or 3 and no kit. A distinct newcomer B has
its independent seed of 3; if B stays outside it keeps the seed and
has no operating capacity. A can withdraw but cannot undo its
earlier admission or charge. Relabeling whether A was the initial
tag or that date's fresh entrant preserves participating opportunities;
A is an incumbent and B is new at H1 in either orientation.

At H1 A and B make the kit/bid or wait/exit decision simultaneously,
before the fair ticket. If selected, a firm may execute its funded
bid or fail before production. An award failure does not reoffer
the tender. The unselected firm's accounts are unaffected by this
choice. Compute expected closing capacity using every fair ticket,
with all own-score-maximizing work choices kept on and off path.
Enumerate every opening pair that is a mutual best response. In the
secondary analysis, break primary ties by only actual owner transfers
net of seed received at this date. For B, keeping the seed outside
nets zero; leaving with 2 after joining nets −1. A's seed is sunk
by this conditional date. Retained firm balance does not count as a
payout. One date uses a common positive discount multiplier and so
does not alter these rankings.

## Worked case and boundaries

With A opening at 2 and B at 3, both buy their own kit, post 3
and offer base work. If chosen, either executes and closes with
capacity 2. On the other ticket, A closes with 0 cash and capacity 0
after kit and upkeep; B closes with 1 cash and capacity 1. Expected
capacities are **1 and 3/2**. If A instead opens at 3, both scores are
3/2. For example, an unopposed price-4 bid seems attractive, but
against a funded floor offer it loses; replacing it with a floor bid
secures a fair chance at the higher capacity. When the rival offers
a kit-based floor bid, dropping out, buying and waiting, making an
ordinary bid, and losing with a higher price all score less than
a kit-floor bid. Enumeration checks the reverse direction too: no
other opening pair is jointly supported in the willing arms.

| Opening A cash | Add-on input cost | Pure pairs per willing arm | All supported prices |
| --- | ---: | ---: | --- |
| 2 | 1 | 2 | A and B both 3 |
| 2 | 0 | 4 | A and B both 3 |
| 3 | 1 or 0 | 4 | A and B both 3 |

At cost 1, an A with cash 2 cannot buy the kit, fund base work and
also fund the extra input before award. B with cash 3 can: if its
floor bid wins, adding the costly extra leaves cash 2 instead of 3
but still gives capacity 2 and no same-date owner payout. B has **zero
purpose weight** in both plans, so a paid costly add-on can occur in
a supported profile without establishing the seller's motivation or
sustainable ability to repeat it. The tiebreak does not equate
retained liquidity, and does not erase the real extra cost.

Counterfactual work ties are retained. For example, a 3-cash B
winning an ordinary base bid at 3 ends with cash 2, capacity 0 and
no payout whether it executes or fails. The customer outcome differs.
In contrast, every selected firm strictly prefers execution on all
supported willing-game tickets. Four no-order controls replace H1
by L after the held history (not a regular-calendar continuation).
All six pairs tie in primary capacity; actual payouts select A
withdrawing and B staying outside. This is not a willing-market exit.

## Evidence receipt

- **Exact finite computation:** 16 willing states and four no-order
  controls; 2,136 attempted opening pairs, 1,448 legal, 1,736 fair
  tickets, 3,256 physical dispositions, 56 willing pure openings
  across the matched arms under each score rule. Retained some
  voluntary failure ties in off-path continuations. No claim about
  mixed or long-run support.
- **Machine-checked:** Lean verifies selected cash/capacity examples,
  actual no-order payout comparisons, and invariance of the payoff
  pair to an equal-score selected disposition when the other seller's
  score is unaffected. It does not verify the transition code or the
  full matrix support classification.
- **Empirical:** No changed field evidence, no identified motive, no
  endogenous later-entry hazard, no theorem about Land's general claim.

[Archive](../studies/archives/competition-purpose-cp130-terminal-support.zip) ·
[Validation](validation.md) · [Next prompt](../prompts/130-next-research-step.md).
Reproduce via `python studies/verify.py python` and
`python studies/verify.py lean`.
