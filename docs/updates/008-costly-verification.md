# Research increment 008: when would a partner pay for better evidence?

**Short answer:** Some credible play makes better evidence worth buying. Other credible play makes it a waste of money. An important warning: changing which continuation you expect can even make paying for *the identical report* look profitable.

## One example you can check by hand

Set the purpose-type probability to 1/2 and the actor's return from renewal to 4. The free report has the same chance of saying + whether delivery happened or not. Its supported partner payoff is exactly 0. With a report that says + three quarters of the time on delivery and one quarter without it, supported partner cash is either 0 or 1/2, not everything in between.

If that report costs 1/4 upfront and the partner can afford it, the two differences are −1/4 and +1/4. The upgrade can win or lose, but it never exactly ties at that price in this cell. A price of 1/2 instead gives an exact tie in the favorable continuation; a price of 1 defeats even that continuation. A partner with liquid verifier budget 0 cannot buy at any of these positive prices.

Why can the better-report arm still pay 0? If the partner expects nobody to deliver, renewal loses money. If the partner will not renew, delivery costs both actor types more than it is worth. The better report is still physically better, but no delivery occurs in this supported plan.

## Exact finite computation

| Comparison | Affordable settings | Some continuation pair makes buying strictly better | Buying strictly better in all continuation pairs |
| --- | ---: | ---: | ---: |
| Uninformative → 3/4 hit, 1/4 false alarm | 105 | 53 | 0 |
| 2/3 hit → 9/10 hit, each with complementary false alarm | 105 | 68 | 0 |
| Identical-technology placebo, freely paired | 105 | 53 | 0 |
| First pair with both report labels reversed | 105 | 53 | 0 |
| Total (includes both controls) | 420 | 227 | 0 |

Of 720 configured cells, 300 cannot finance the fee. Among affordable cells, 158 allow strict choice in either direction under different continuation pairs, 218 admit an exact tie, and 112 support strictly preferring the free report under every pair. These counts can overlap except where logically incompatible. They are counts of design cells, not population frequencies. Reversing report names leaves the comparisons unchanged.

**What the placebo changes:** If both arms produce exactly the same reports, freely pairing a favorable continuation on the paid side with an unfavorable one on the free side can still favor paying. Require the exact same continuation in the identical-technology placebo and this goes away: the partner strictly refuses in all 60 affordable positive-fee cells, and all 45 zero-fee cells tie. The remaining 75 placebo cells are infeasible. That matching result for identical technology does not yet resolve which continuations to pair for genuinely different technologies.

## What was proved and what wasn't

- **Handwritten argument:** Partner cash on each compact polygon product has sharp vertex extrema and contains every value between them; it may still have gaps across different blocks. [Read the model and controls](../costly-verification-model.md).
- **Lean:** The rational-payoff abstraction checks the pooling obstruction, sharp comparison endpoints and strict/weak choice tests, why an actual tie needs set membership rather than bracketed extrema, and the liquidity guard. Lean does not check the Python solver or prove the polygon argument.
- **Empirical evidence:** None. No verifier purchases, stable selection rule, welfare gains, or competitive survival were observed. Better report technology is not enough by itself to settle the philosophical claim.

**Next:** Calculate what changes when the technologies are compared at the same underlying delivery rates rather than with completely independent continuations. [Detailed executable continuation](../../prompts/008-next-research-step.md).
