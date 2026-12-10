# CP149: both entrants respond at H3

**Exact finite result, December 10, 2026.** The first entrant's H3 value
after the second entrant was paid at H2 falls from **1** under the stipulated
retirement in [CP147](h3-return-reversal.md) to **2/3** when both entrants
respond. If the incumbent was paid instead, the first entrant's H3 value is
**1/2 to 2/3**, depending on how the second entrant breaks a primary tie.
The earlier gap of 1/3 between these two histories shrinks to **0 to 1/6**
in these conditional pure responses. The optional cash tiebreak selects
the 1/6 gap. This does not re-rank the opening bids.

## What was held fixed

The [prospective registration](../configs/h3-mutual-response.json) pins
CP127, CP146, CP147 and CP148. It keeps both inherited original-incumbent
H1 declarations, conditional on f1 receiving the actual H1 floor/base
payment. On H2, all three tied floor bids complete if selected. Keep each
recipient: first entrant f1, second entrant f2, or old incumbent tag.
At H3, the new f3 enters, buys a kit, offers 3 and completes base if
selected. Tag does the same only on its own paid H2 ticket; otherwise it
withdraws. On L, demand is absent, new entry is declined and other live
sellers wait. Cash cap 4, prices 3/4, kit cost 1, use for two dates
including purchase, add-on cost 1 and common live-date charge 1.
No credit. Ties use equal tickets; selected failure returns escrow
without paying the runner-up.

Each entrant independently chooses a simultaneously submitted H3 plan
from its own financially feasible menu, identical across its two weights.
This includes all affordable quotes, base and add-on delivery, or failure
if selected; wait, withdraw and kit purchase alone when feasible. Each
uses expected close capacity at H3 plus 3/4 of its best attainable close
capacity on L, plus weight 0 or 3 for its **own** paid H3 add-on. Where
these primary scores tie, separately test whether each entrant maximizing
its own actual discounted payouts refines the pure response set. Payouts
are not retained capital. Both entrants get the same cash refinement when
enabled; it does not change affordable menus or primary objectives.

## Conditional support, not a forecast

Each row holds for both choices of the other entrant's weight when that
entrant cannot afford a paid add-on on any feasible H3 path.
Ranges are minima and maxima over supported **pairs**; there is no
probability law over policy pairs.

| H2 recipient | Primary pairs per weight profile | f1 expected capacity score | Purpose at H3 |
| --- | ---: | --- | --- |
| f1 | 6 | w1=0: 9/4 to 19/8; w1=3: 2 | f1 add-on only under w1=3 |
| f2 | 1 | 2/3 | f2 add-on only under w2=3 |
| tag | 6 | 1/2 to 2/3 | Neither entrant can afford it |

All 12 history/weight cells have primary pure support. Applying the optional
symmetric cash tiebreak leaves one pair per cell, never creates a pair,
and selects floor delivery by both entrants (with the same add-on choices
shown above). In the tied rows, f2's six primary actions include waiting,
withdrawal, and a floor quote with selected failure. The cash rule is an
assumption, not a reason to delete the other five primary choices.

On the f1-paid history, w1=3 earns its own paid add-on with probability
1/3 to 1/2, but reduces f1's discounted capacity score by 1/4 to 3/8
relative to the capacity-only support. The corresponding goal-weighted
score is 3 to 7/2, not a material gain. On the f2-paid history, the
capacity-only f2 scores 7/12; at w2=3 it scores 1/3 on capacity and
4/3 including its goal. Only the entrant paid at H2 can express its
costly purpose in these tested response pairs. Changing the other
entrant's weight is exactly silent, not evidence that it has no purpose.

## Worked case and strongest objection

After tag got paid at H2, tag and f3 both stand at price 3. f1 has two
cash and no kit, so buys the one-unit kit and bids 3 for base work.
If f2 withdraws there are three tied bids. If f2 instead offers 3
there are four, even when f2 says it would fail if selected. On f1's
own paid ticket f1 closes H3 with 2 capacity, then closes L with zero;
otherwise its capacity is zero. Its score falls from 2/3 to 1/2 when
f2 enters. f2's own score is zero either way. On an f2 paid ticket,
its kit expires and it has 2 cash at H3, zero capacity, and can
distribute 1 by retiring after paying L's charge. One-quarter chance
times 3/4 discount gives an expected owner payout of 3/16. That
is why the optional cash criterion changes the supported pair even
though the capacity-only f2 score did not move. This example separates
cash, production capacity, retirement and default.

Earlier play is still imposed and tag and f3 do not solve their own
responses. This is a pure best-response solution for two entrants
**conditional on that H3 subgame**, not an equilibrium for the market,
a ranking of H1 quotes, a later exit hazard, or an empirical result.
A zero capacity score is not a recorded exit. The model's inability
to distinguish motives in a cash-constrained history is not proof
that observed sellers lack purpose. No new claims about Land or
the literature are made here.

## How to verify

- **Finite model:** keep 226 joint pairs per H1 declaration, all 856
  literal H3 tickets (160 refunded), and 3,080 joint L continuations
  (3,032 support both primary L optima on their respective tickets).
  All 4,076 full CP127 book calls are bounded. The single-ticket
  trace joins both owners' states at H3 and L, not separate maxima.
  The independent exact wallet oracle matches all pair payoffs and
  sets. All f2 values and one-sided responses replicate CP148.
- **Formal:** six audited Lean 4.19.0 declarations check local funding,
  motive-neutral zero add-on, ticket dilution and exact scaled bounds.
  They do not prove the Python strategy enumeration or any
  historical/empirical inference.

Run `python3 studies/verify.py manifest`, both Python archive shards
(`python3 studies/verify.py python --archive-shard early` and
`python3 studies/verify.py python --archive-shard late`),
`python3 formal/verify.py`, and `python3 studies/verify.py lean`.
[Next task](../prompts/149-next-research-step.md).
