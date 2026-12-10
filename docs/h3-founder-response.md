# CP148: the second founder would not retire after being paid

**Exact finite result, December 10, 2026.** The retirement imposed in
[CP147](h3-return-reversal.md) is not a best response for the second
founder on its paid H2 ticket. Against every tested simultaneous H3
reply, both objective types submit a floor bid and deliver if selected.
The material type uniquely delivers base; the costly-purpose type
uniquely buys the one-unit add-on. If the founder lost H2, all six of
its feasible H3 choices tie on the primary objective. Only adding the
separate owner-cash tiebreak selects floor-and-deliver on these losses.

## What was held fixed

This fills **Prompt 147** without reopening the equipment-credit or
supplier-data work. The [prospective registration](../configs/h3-founder-response.json)
pins CP127, CP146 and CP147. Start at CP147's H1 floor tie in which
the focal first entrant (f1) was paid for base work; keep both CP147
declarations for the original incumbent (tag). At H2, f1, the new
founder f2 and tag offer 3 and complete base if selected. Keep each
of the three paid tickets with equal conditional probability. The H3
new founder f3 buys a kit, offers 3 and completes base if selected.
Tag does likewise only after its own actual H2 payment; otherwise
it withdraws. H3 quotes are simultaneous. On L, demand is absent,
new entry is declined and other firms wait.

The H2 founder f2 begins H3 with one usable kit date and either 3
cash (paid) or 1 cash (lost). It can wait, retire, or bid 3 or 4,
with every affordable work choice and a selected failure branch.
The same physical menu applies to both objectives. All f1 actions
are included as held rivals, not selected on their optimality.
Retain all minimum-price tickets, equal probability within each
tie, and no new award after a refund. Keep both L continuations
(wait or retire if f2 is live). No credit, cash cap 4, kit cost 1,
add-on cost 1, common charge 1 and discount 3/4. The inherited
primary objective is K(H3) + (3/4)K(L) + w times f2's own paid H3
add-on indicator, with w = 0 or 3. Settlement to tag or f1 does
not earn f2 any goal credit. Discounted owner payouts are reported
as a range over primary-optimal L continuations, not as retained
cash or as part of the primary score.

| H2 paid seller | f1/f2 H3 menu sizes | f2 primary material | f2 primary costly purpose |
| --- | ---: | --- | --- |
| f1 | 19 / 6 | All six tie | All six tie |
| f2 | 7 / 10 | Only floor base | Only floor add-on |
| tag | 7 / 6 | All six tie | All six tie |

Every row is identical across the two H1 incumbent declarations.
There are 33 history/reply cells, 226 action pairs per H1 declaration,
856 H3 tickets (160 refunded) and 2,604 calls to the pinned CP127
book across both declarations. The compact ticket trace preserves
the H3 selected and paid identities, own paid-add-on indicator and
f2 state, owner receipts and shortfalls at H3 and on both L controls.

## Worked example: why one extra unit matters

After f2 was paid at H2, let f1 wait at H3. A floor offer ties
only with f3. If f2 wins, its kit is still usable for base work
(cost 1). When its quote of 3 clears and the charge is collected,
f2 has 4 cash after base or 3 after base plus add-on. The kit
expires. Both have close capacity 1 at H3. After the L charge
only base still has the 3 cash needed for capacity 1. Conditional
on its own paid ticket, base scores 1 + 3/4 while add-on scores
1 + w. Therefore the primary preference changes at w = 3/4
in this matched comparison. At w = 0 or 3 the expected advantage
of the unique best action over quitting is respectively 7/8 or 2.
If f1 also offers 3, the same winning balances apply with probability
1/3 rather than 1/2, reducing those advantages to 7/12 and 4/3.
Even if the competing f1 selected ticket is refunded, there is no
runner-up payment. A premium quote cannot be selected while f3
posts a funded floor.

If f2 instead starts H3 with 1 cash, winning base closes at
2 after the kit expires. That is insufficient for positive
capacity, but retiring on L can distribute 1 after the charge.
With the tag returning and f1 also at the floor, winning has
probability 1/4 and the discounted owner cash can reach 3/16.
This is the cash-maximizing member of a six-way primary tie,
not evidence that f2 would definitely enter or exit. For paid f2,
retiring at H3 delivers 2 to its owner and zero primary score; the
tested primary objectives both strictly reject it despite that receipt.

## Evidence and limits

- **Finite computation:** pinned CP127 transaction replay and a
  separate, import-free exact wallet calculation match every f2
  action metric and response set. Both H1 declarations and the
  full H3 ticket support are retained; all six focused regressions
  and byte-exact archive replays check scope and key controls.
- **Formal:** six audited Lean 4.19.0 declarations verify local
  affordability, expiry/charge arithmetic, the conditional
  threshold and scaled differences. They do not prove the
  software complete, a game equilibrium, or a historical claim.
- **Empirical and textual:** no new observation, empirical estimate,
  motive identification, novelty claim or verdict on Land.

The strongest objection remains that earlier play and two H3
rivals are held fixed; a response to each f1 plan is not a
mutual-response solution for the whole market. This rejects the
imposed paid-f2 retirement **as supported behavior in the tested H3
subgames**, not the arithmetic of CP147 under its stated holds.
It does not re-rank H1, identify long-run relative exit, or treat
owner payout as investment. The [next task](../prompts/148-next-research-step.md)
carries this distinction forward.

Reproduce with `python3 studies/verify.py manifest`, with both
`python3 studies/verify.py python --archive-shard early` and
`python3 studies/verify.py python --archive-shard late`, and with
`python3 formal/verify.py` and `python3 studies/verify.py lean`.
