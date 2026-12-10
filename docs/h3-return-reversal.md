# CP147: A funded incumbent return strengthens the opening price reversal

**H2, exact conditional comparison.** [CP145](h1-continuation-coupling.md)
showed how the same two opening offers can reverse their ranking if an H1
receipt draws more rivals into H2. It had the original incumbent retire
at H3 even if it won and got paid on H2. [CP146](incumbent-reentry-incentive.md)
checked that the original incumbent actually wants the H2 base sale
when H3 is funded. Here, it returns to H3 **only after receiving H2
payment**, and we recompute the entrant's best continuation.

The premium still beats the floor among the two otherwise identical
H1 offers. The floor-minus-premium gap moves from **−29/256 to −37/256**
in discounted capacity units. The change is **−1/32**; the premium
value itself does not move. This is the same result under both
registered H1 incumbent motives.

| H3 incumbent policy | H1 paid to entrant | H1 paid to incumbent | H1 floor value | H1 premium value | Floor minus premium |
| --- | ---: | ---: | ---: | ---: | ---: |
| Retire (CP145 control) | 393/128 | 211/64 | 815/256 | 211/64 | −29/256 |
| Return after actual H2 payment | 385/128 | 211/64 | 807/256 | 211/64 | −37/256 |

The entrant buys a kit, offers 3 or 4 on H1 and completes base when
selected. The incumbent's H1 3 quote holds either base or the costly
add-on. If the incumbent gets the first receipt, it retires at H2 and
neither later founder enters. If the entrant gets the first receipt,
the old incumbent and a new funded founder offer 3 and would deliver
base on H2. The H2 founder retires on H3, and a fresh H3 founder
separately makes a funded floor offer. The entrant gets its complete
funded H2 and H3 menus in both arms. After a paid H1 win, its
floor-and-base-deliver is the unique H2 optimum in both; after an H1
loss, its H2 premium-and-deliver is the unique optimum.

## Same cash, different opponent

At H2, the fair three-way tie can pay the entrant, the H2 founder,
or the original incumbent. If either rival is paid, the entrant
arrives at H3 with the very same **2 cash and no kit**. If the H2
founder was paid, it retires as stipulated, and the entrant faces
one H3 floor, getting 2 units of close capacity in half the tickets.
If the original incumbent was paid, it can also buy a kit and bid 3.
The entrant then gets those 2 units in only one third of the tickets.

| H2 recipient after the entrant was paid H1 | Entrant's H3-origin optimum (including L), retire | With paid incumbent return |
| --- | ---: | ---: |
| Entrant | 19/8 | 19/8 |
| H2 founder | 1 | 1 |
| Original incumbent | 1 | 2/3 |

Only the last row changes. The additional competitive cost is
`(1/2) × (1/3) × (3/4)^2 × (1/3) = 1/32` at H1: the floor's
chance of winning the H1 tie, followed by the incumbent's H2 payment
ticket, H3 discounting and the H3 score loss. The premium already
loses H1 and never enters that branch. Selecting the incumbent at H2
without paying it does not suffice: the exact refund control leaves
zero incumbent cash, no paid replacement, no H3 return, and entrant
H3 value 1.

## Which part is supported?

After its paid H2 result, the incumbent's kit-plus-base costs 2, its
whole budget; a costly add-on is unavailable. The incumbent strictly
prefers the H3 floor-and-deliver against **all seven** feasible
simultaneous H3 replies of the entrant, given the H3 founder's floor.
Its H3 score is 2/3 if the entrant also offers 3, or 1 otherwise.
Alternative bids at 4 cannot win against the held founder, and waiting,
retirement, kit-only investment, or selection followed by failure
cannot recover positive capacity in this final window. This supports
one proposed action, not the behavior of all players at all histories.

- **Exact finite computation:** 1,890 calls to the pinned CP127 book,
  with 228 refund branches retained in the audit. Same-state reuse
  is only for the final low date, without offers or receipts; H2
  payment identities and H3 opportunities stay separate. Both
  profiles and all seven contingent reply values agree exactly
  with independently written arithmetic.
- **Lean:** six declarations check financing, scaled ticket and payoff
  arithmetic, and strict inequalities in the recorded comparison.
  They do not prove the joint market model or code refinement.
- **Strongest objection:** both founders' competitive choices are
  still imposed. In particular, the H2 founder always retires, even
  after its own paid order. The incumbent's best response cannot
  validate that premise. No market equilibrium, full-menu H1
  ranking, relative exit timing, empirical evidence, or adjudication
  of Land's broader claim follows.

[Prospective registration](../configs/h3-return-reversal.json) ·
[Exact source, tests and outputs](../studies/archives/competition-purpose-cp147-h3-return-reversal.zip) ·
[Next task](../prompts/147-next-research-step.md)
