# CP134: Letting the final rival respond did not move the seller's score

**H2, exact finite pure support.** In the [preregistered CP133 test](continuing-tender-terminal-response-design.md),
entrant D could choose whether to join, what to bid and whether to finish
selected work at H3. This changed which behaviors and cash outcomes could be
supported. It did **not** change B's optimized score at any of the 288
registered histories, at either tested weight (0 or 3 for paid add-ons).
Every history had at least one pure supported opening. No equilibrium
selection assumption is needed to recover B's score *within this screen*.

**Strongest objection.** C at H2 and other older firms still follow held
plans. H3 capacity puts no value on cash once the same kit-based capacity
cap is reached. The unchanged value is specific to the last-date score,
two weights and pure support. It is not a two-date market equilibrium,
a resilience estimate, or a claim that the final rival cannot matter.

## Coverage before the new solve

Use the exact [CP127 ledger](continuing-tender-ledger.md),
[CP131 H1 starting rows](continuing-tender-matched-liquidity.md), and
[CP132 physical history and held reference](continuing-tender-continuation-value.md).
For both H1 commitments and both fair H1 tickets in eight arms, keep all
legal H2 B plans, tickets and selected dispositions. The 32 H2 roots reach
288 H3 histories, not 288 independent events or equally weighted paths.
These reduce to 40 exact H3 games only after comparing the full normalized
literal matrix for each of the 248 repeated keys. The reached games
include 8 active cash-0, 4 cash-1, 8 cash-2, 4 cash-3 and 8 cash-4
keys, plus 8 prior withdrawals. H2 failure is preserved. No B entering H3
with a carried kit or prior default is reached in this slice. An active
zero balance can still default during H3; a past withdrawal cannot act or
receive new funding.

First reproduced all 16 willing [CP130](continuing-tender-terminal-support.md)
controls, 2,112 opening pairs, 1,712 legal-ticket outcomes before selected
work, and all 56 supported pairs on each prior criterion. The 12 matching
new state keys (120 histories) reproduce the full dated physical matrix
after role normalization. CP130's payout tiebreak applies only to
this regression check. The new objectives are B's own H3 capacity plus
9/16 times its weight for its own H3 paid add-on, and D's own H3 capacity
only. Earlier paid points are sunk in these conditional games. Actual
cash, payout and buyer settlement remain separate observations.

## New states and behavioral differences

The 28 new keys account for 168 histories. Across all keys there are
280 pure opening pairs at weight 0 and 184 at weight 3, not probabilities.
No supported pair has D stay outside. At weight 0 some supported
selected B choices can fail and refund escrow: 32 pairs have an execution
tie. There are no such supported execution ties at weight 3. Off-path
unfunded attempts, no awards, failures and alternative prices are retained.
The exact H3 scan includes 34,176 literal attempted pairs, 14,496 legal,
16,640 fair or deterministic no-award outcomes, and 30,432 dispositions.
It includes 2,848 no-award outcomes and keeps each actual ticket's role
and raw rank recoverable from the dated history.

**Worked case:** With B starting H3 at 4 and making a kit-backed floor bid
against D's kit-backed floor, B ends with 2 capacity if its winning
ticket executes **or** fails. The two closing balances are 4 and 2,
and only execution delivers the customer's order. Both work choices
are supported at weight 0. B can also buy the kit and wait in a
supported pair. With B starting at 1, it can wait and pay the charge
to remain active at zero cash, withdraw, or buy a kit and default.
All score zero capacity and can be supported at H3. That is a tie in
the model's score, not equal service or equal survival prospects.

## First-decision comparison and stop

At every H3 history and weight, the supported B scores form the singleton
equal to B's optimized value against D's held kit/floor/base plan.
Propagating the exact lower/upper endpoints through B's own H2 best
responses and fair tickets therefore returns point intervals, not a
selected market path. The eight arms agree within each cost/weight row:

| Add-on input cost | Weight | H1 base score | H1 add-on score | Add-on minus base |
| --- | ---: | ---: | ---: | ---: |
| 0 | 0 | 1 | 1 | 0 |
| 0 | 3 | 353/128 | 545/128 | 3/2 |
| 1 | 0 | 1 | 5/8 | −3/8 |
| 1 | 3 | 211/128 | 41/16 | 117/128 |

Thus the tested final response does not erase the costly material
gap in CP132. This does **not** recompute a threshold over all weights in
the responsive game. It follows the registered stop rule: no larger
same-endpoint response grid when the novel states do not move the H1
comparison. A better question is whether the marked cash/work ties
survive one more charge and kit expiration with no extra order.

## Evidence and reproduction

- **Exact finite computation:** ticket-normalized local best responses,
  including ties, CP130 full overlap, actual ledger states, all H3
  B value sets and inherited H1 interval endpoints. The separate
  non-importing oracle reconstructs the result from independent
  transition arithmetic.
- **Machine-checked:** eight Lean 4.19.0 declarations check fair ticket
  relabelling, local monotonicity and interval subtraction, and some
  finite arithmetic witnesses. They do not prove the Python solver or
  welfare equivalence.
- **Empirical:** no new facts about actual suppliers, preferences,
  continuation, survival, or the general claim by Land.

[Archive](../studies/archives/competition-purpose-cp134-terminal-response.zip) ·
[Validation](validation.md) ·
[Next prompt](../prompts/134-next-research-step.md).
Run `python studies/verify.py python` and `python studies/verify.py lean`.
The archive contains both exact source bridges and the independent checker.
