# CP187: Can the middle seller gain by waiting?

In this fixed-price game, no. Over the full closed square of dry retirement
fees and late funding probabilities, the middle seller's base bid beats
waiting by at least **11/15** under either objective. The extra bid beats
waiting by at least **8/15** when only material output counts and **23/15**
when the middle seller also values paid extra work. These are exact attained
minima across the registered cases and compatible pure continuation choices.
The material objective selects base, the purpose objective selects extra, and
both outer sellers strictly bid. This extends [CP186](middle-seller-voluntary-early-entry.md)
from three parameter pairs; it does not change the underlying settlements.

## Registered comparison

Early bidders all quote 3. The outside option (FW) is active waiting, not
retirement: the middle seller makes no offer, loses its expiring kit, and
keeps cash 2 through the H3 close. Bids are chosen before the award; equal
quotes give the buyer's award uniform weight across actual bidders.
BB is base and BA is extra if awarded. Nobody is paid when all three wait.
That distinct public event leaves buyer cash at 4 and the three sellers
active with H3 closing cash (1, 2, 2). The no-award branch is evaluated even
though it is not an early pure equilibrium.

Use charges 0/1, middle extra weights 0/3, and both parameters in [0,1]:
the dry exit fee x and probability p of later funding. Hold the original
wallet, physical outcomes, services, continuation menus, discount 3/4,
owner payout weight 4/5, and terminal-cash weight 1/4 fixed. The
[registration](../configs/continuous-middle-seller-voluntary-entry.json)
pins CP185 and CP186 evidence and the CP181 geometry helper. No new physical
settlements, credit injections, or empirical observations are introduced.

## Mechanism: who was paid matters, not just cash equality

The audit compares all supported continuation coefficients in 4,774
cohort-level checks. When the middle seller is not paid, its score is always
(3/4)(4/5)(2 − charge): 6/5 at charge 0 and 3/5 at charge 1.
That includes losing a bid, waiting while either rival wins, and true
no-award after all sellers wait. The public histories and their continuation
labels are still distinct; the equal score is checked, not assumed from
equal wallets.

With k outer bidders and middle paid score Y at a given compatible
continuation, the bid-minus-wait difference is
(Y − (3/4)(4/5)(2 − charge)) / (1 + k). Y need not be constant.
For example, with both rivals bidding, charge 0, and the material objective,
a paid base bid scores 17/5 and losing scores 6/5, so bidding scores 29/15
versus 6/5 waiting, an exact difference of 11/15. This particular difference
holds across the whole square, not merely at the CP186 probe p=3/4, x=1/6.

### Both outer sellers bid: exact ranges over fee, funding and continuations

| Charge | Middle extra weight | Base minus wait | Extra minus wait |
|---:|---:|---:|---:|
| 0 | 0 | 11/15 to 11/15 | 8/15 to 67/120 |
| 0 | 3 | 11/15 to 1837/1920 | 23/15 to 3487/1920 |
| 1 | 0 | 11/15 to 91/120 | 8/15 to 8/15 |
| 1 | 3 | 11/15 to 1951/1920 | 23/15 to 23/15 |

Across all outer actions, the outer bid-minus-wait minima are 7/15 and
17/15. When both bid, base beats extra by at least 7/40 under the material
objective; extra beats base by at least 331/640 under the purpose objective.
The same unique early pure profile holds across all admissible
continuation choices for each objective. Weights and choices are stipulated,
not inferred from behavior or interpreted as motives.

## Coverage, verification and limits

The normalized bank reproduces 16 held plus five new named or null H3
histories. All 230 CP185 held representatives and all 12 CP186 finite
rows are recovered. Exact rational functions have form
(A + Bx)(1 − p) + Cp on each dry fee band. The native solver covers
230 exact representatives across 28 open bands and boundary faces,
including p=0, p=1 and local indifference points. It checks all 24 paired
early deviations under complete compatible plans. It preserves 112
band-specific intermediate signatures and as many as 1,024 coefficient-distinct
joins at a representative. Counts of plans are not probabilities.

A separate polygon program uses u=(1 − p)x, with weak inequalities for
support and strict bounds for open fee bands. It verifies extension to every
other actual history for all 672 band-specific raw terminal assignments.
The native representative ranges and signs are consistent with the polygon
solver's 672 band-edge bounds. Reconciliation checks both extrema against
the native bank's actual histories, L support and award weights
(1,344 attained witnesses). The canonical replay charges 1,561,992
operations against the registered 2,000,000 cap and zero new physical calls.

Lean 4 checks eight exact arithmetic declarations, including the worked
award calculation and the replay count. It does not prove that the simulator
implements this game, that the computational partition is exhaustive, or
that the game's hypotheses describe real institutions. The computational
result is about pure strategies in a finite three-seller fixed-price design,
not mixed strategies, endogenous prices, long-run survival, or empirical
behavior. Existing administrative payment observations do not calibrate x,
p, payoff weights, supplier liquidity, or this bidding result.

[Next: let all sellers choose their early quote](../prompts/187-next-research-step.md).
