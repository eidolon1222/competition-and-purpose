# CP219: equal owner wealth, different ability to verify

**Claim CP219-C (exact finite model):** Restricting cash until after
the purchase decision can prevent a profitable public confirmation
even when every owner has the same total wealth. At price 17/192
it blocks eight strictly preferred confirmations on off-opening
purpose histories and removes a tied confirmation outcome on the
material opening. No tested opening bid changes.

## Matched design

[CP218](voluntary-confirmation-toll-line.md) subtracted a utility
toll but let every paid opening winner afford confirmation. The
[CP219 registration](../configs/owner-verification-wallet.json)
gives each opening seat a separate wallet of 1/4 modeled cash.
Compare all 1/4 liquid with 1/16 liquid and 3/16 restricted until
after the verification decision. All owners begin equally wealthy
under both rules. This wallet cannot finance production, make
transfers to another player, or borrow. Spend only after a blank,
only from the actual paid winner's liquid balance, and only if
it can cover the whole price. The named winner does not know
actual funding. Buying reveals funding to everyone before L.
Declining preserves the unresolved blank. No purchase option
exists on timely or no-award histories.

On purchase the provider receives the exact price from the buyer
of confirmation. The restriction then expires for every seat,
whether or not anyone bought. Give each owner 4/5 of its retained
wallet in L-score units, including on timely and no-award
histories. There is no separate score toll. The total end-of-node
wallet cash plus provider receipt remains 3/4. The provider receipt
is not income for a competing seller or a change to the original
B1 exit ledger. The public notice and actual funding are unchanged
conditional on the same downstream choices.

With fully liquid wallets, normalize out the common 3/20 in H3
score (1/4 times 4/5 times the 3/4 continuation discount). The
loss of retained cash then reproduces CP218's utility toll
c = (4/5) price. Exact strategies, opening payoffs and joint
ordinary settlements match under that normalization at all five
registered prices and both objectives.

## Worked case and adverse cases

At price 1/16, the material middle seller strictly buys after a
paid base-service win and a blank. The restricted wallet covers
the price exactly. If it buys, its liquid balance drops to zero
and its 3/16 restricted balance is released only afterward.
Its confirmation probability across openings is 1/12. Thus the
provider receives 1/192 in opening expectation, and the f2
wallet retains 47/192 in expectation. Two arms produce exactly
the same outcomes at this affordable price and at price zero.

At price 17/192 the equivalent score charge is 17/240. The material
winner is indifferent when liquid. If it elects to buy, its actual
end wallet is 31/192 on the purchase branch; across openings its
wallet retains 559/2304 in expectation and the provider receives
17/2304. Refusing retains 1/4 and pays the provider zero. With
only 1/16 liquid, buying is impossible: the same owner's total
1/4 is enough, but the restricted portion is not yet spendable.
That removes the buy outcome with fresh seller paid 1411/2304
and B1 exit fee 17/768, leaving the two refusal pairs
(1411/2304, 55/2304) and (493/768, 17/768). All retain the same
opening score at the tie. The provider receipt is distinct
from either exit fee. At the registered prices none of the
material histories has a strictly profitable purchase blocked;
the first unaffordable price is exactly the material threshold.

At the same price, eight off-opening purpose f2 wins have strictly
positive net value 7/80 minus 17/240 = 1/60. These buy with the
fully liquid wallet but are denied with the restricted one. For
example, after all sellers quote 4 and f2 actually wins a base
award, it cannot pay 17/192 out of 1/16 liquid. The purpose
opening itself does not buy at either liquidity rule at any
positive tested price. In the restricted arm, 23 material and 15
purpose receipts would tie at 17/192 and are not admissible;
eight purpose receipts would tie at 7/64.

## What was checked

- **Exact finite computation:** 20 arms at five prices, with 900
  opening-profile evaluations. Two solvers agree on complete
  scores, eligibility, purchase choices and joint wallet, provider
  and ordinary settlement outcomes. They check 80 atomic account
  branches, 19 invalid, and all ten liquid CP218 controls. All
  openings stay uniquely strict with bids of 3; f2 material offers
  base, f2 purpose offers extra, and H5 paid outcomes remain at probability 17/24.
- **Machine-checked:** eight Lean statements check integer
  transfer conservation and overdraw gating, exact matched
  valuation, and the worked cash and score arithmetic. They do
  not verify the entire equilibrium solve.
- **Empirical:** none. Report accuracy and the nontransferable
  wallet are assumptions. The result does not identify real
  affordability, prices, mixed play, welfare, or historical
  selection. [Bergemann and Morris (2016)](https://www.econtheory.org/ojs/index.php/te/article/viewArticle/20160487)
  distinguish a payoff game and its information structure;
  the wallet here changes the ability to buy a signal, not the
  definition of correlated equilibrium in their paper.

[Replay archive](../studies/archives/competition-purpose-cp219-owner-verification-wallet.zip) ·
[Validation](validation.md#cp219-earmarked-owner-verification-wallet-13-december-2026) ·
[Next experiment](../prompts/219-next-research-step.md).
