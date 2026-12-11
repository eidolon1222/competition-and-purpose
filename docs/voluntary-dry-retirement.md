# CP171: Retirement when the final order is not funded

**Result.** Letting the fresh seller retire on a final date with no order changes where its cash ends up, but does not change either original seller's decision to wait one date earlier. All registered focal payoff lines and pure support sets are unchanged. This is a useful null: a different recorded exit need not imply any change in competition when wallets are separate and nobody is placing an order.

## Matched experiment

The [prospective registration](../configs/voluntary-dry-retirement.json) preserves the two actual H3 receipts paid to f2 (BB base or BA extra at quote 3), both L charges (0 and 1), two focal objective weights, and the same three funded H5 rival laws. Fresh f5 arrives at H5 as before with 3 cash and no kit, after only f1 and f2 have chosen at L. Under funded H5, every physical and strategic comparison is exactly CP170. Under no order, the control holds f5 to wait. The treatment gives it the exact incumbent no-order menu: wait or retire. Neither action can place a bid, buy a kit, advance a charge, borrow, or receive revenue. Both still pay the same final charge of 1.

The score prices actual owner payout at 4/5, and values each unit of retained H5 cash at eta = 0, 1/4 or 4/5 for all sellers. The latter is a score, not a transfer. For every focal action pair, the treatment's new literal replay matches the control bytewise for both focal states and all charge, production, allocation and buyer fields. The only possible change is the third seller's status and whether its remaining 2 cash stays in the firm or goes to its owner. Hence the same focal H5 choices remain optimal in the dry arm; the two original sellers' earlier deviations are still checked against the same whole contingent strategy, including all off-path L profiles.

| Terminal cash value eta | Fresh wait score | Fresh retire score | New supported dry actions | Effect on prior focal support |
| --- | ---: | ---: | --- | --- |
| 0 | 0 | 8/5 | Retire only | None |
| 1/4 | 1/2 | 8/5 | Retire only | None |
| 4/5 | 8/5 | 8/5 | Both | None; 16 times as many labeled continuations |

## Worked difference without a strategic change

Take BA, charge 0, purpose f2, f1 retiring, and a 1/2 modeled final-funding probability. At eta 1/4 the supported L choice still has f2 wait because 1/2 is above the same 32/213 cutoff. If H5 is dry, forced wait leaves fresh f5 active with closing cash 2 and pays its owner 0. Voluntary retirement pays its owner 2, leaves firm cash 0, and marks the firm withdrawn. Focal dry payoffs, both funded settlements, and the actual final paid-order probability are unchanged. Unconditionally, the added actual fresh owner payout is 1, exactly offset by 1 less cash retained in the fresh firm. Neither is expenditure on paid work.

At eta 4/5 both dry options score 8/5 for f5. For each of the four L action profiles and its full contingent continuation, either dry disposition can be specified. This creates 16 labeled copies of every former strategy assignment, with exactly the same focal payoff and support. Multiplicity alone cannot tell us whether either disposition is more likely. A new withdrawal outcome is not default, and neither score parity nor an active terminal status is a survival estimate.

## Verification and boundaries

Thirty new exact no-order retirement tickets in 16 histories needed 60 two-engine H5 replays plus 38 setup replays (98 total), below the 128 cap. Forty dry best-response memberships at eta 0, 40 at eta 1/4, and 108 at parity (54 of each choice) are retained for the two objective arms. All 192 CP170 held/funded terminal records are reproduced, then the 72 treated local law cases preserve every prior root, directional comparison and supported focal choice. There are 27,870 labeled assignments across both regimes (9,975 control and 17,895 treatment), 156 score groups, 702 own-law funding probes, and 90 scenario-wide shared funding points (1,620 law evaluations). Missing-H5 and empty-L diagnostics remain separate and neither occurred. Native and the independent literal ledger match every new ticket and dated projection. Eight small Lean 4.19.0 checks verify cash, scores and multiplicity arithmetic, not the game solver.

**Strongest objection.** Separate wallets and a terminal dry date make the null natural. It is not evidence that real contenders never affect each other after a failed procurement or that exit is irrelevant. No shared liabilities, further entry, mixed play, observed odds, H3 re-solve or test of Land is claimed. [Reproduction and scope](validation.md#cp171-voluntary-retirement-without-a-final-order) · [Registered next question](../prompts/171-next-research-step.md).
