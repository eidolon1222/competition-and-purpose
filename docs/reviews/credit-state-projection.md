# Can seller cash and kit stand in for the whole credit market?

**Independent review of H2, the claim about a particular seller’s exit.** At the head of [PR #8](https://github.com/eidolon1222/competition-and-purpose/pull/8), a seller’s cash, kit and calendar position suffice for the published *upper bounds* when combined with the checker’s age and receipt conditions. They do not determine the expected return from a particular bid. Two reachable histories give that bid values of **2 and 1**. A separate settlement example shows why the identity of a borrower can matter even when the bank recovers every unit in both histories.

The [coordination record](https://github.com/eidolon1222/competition-and-purpose/blob/7e3a128ece585357686272426d273f55c9a06117/docs/execution/joint-outcomes.md) assigns the market and supplier results to the existing review branches. The [equipment-credit continuation](https://github.com/eidolon1222/competition-and-purpose/blob/7e3a128ece585357686272426d273f55c9a06117/prompts/post-funded-input-credit.md) proposes carrying lender cash and outstanding claims. This review tests what information such a claim record must retain. The published [funded-input contract](https://github.com/eidolon1222/competition-and-purpose/blob/7e3a128ece585357686272426d273f55c9a06117/docs/funded-input-credit-registration.md) and its [results](https://github.com/eidolon1222/competition-and-purpose/blob/7e3a128ece585357686272426d273f55c9a06117/docs/funded-input-credit.md) supply the reference rules.

## One bid, two different returns under PR #8

The original seller and a newly admitted rival each have 3 at H1. The original waits. The rival buys a kit for 1, pays the nonrefundable reservation fee of 1, and offers a floor-price order with the unit-cost add-on. Equipped inputs cost 2. At selection the rival may complete or stop. On completion, it pays 1 of its own money, borrows 1, receives 3, repays the loan and pays upkeep. On failure it draws nothing, the buyer recovers escrow, and the rival pays upkeep. At H2, both firms are still open. In both histories the original has 2 cash and no kit, the lender has 3, the fee owner has received 1, and the next invitee stays outside.

| H1 outcome | Rival at H2 | Original’s chance of winning at H2 | Expected material payoff from its complete deviation |
| --- | --- | ---: | ---: |
| Rival stops before delivery | 0 cash and one remaining kit date | 1 | 2 |
| Rival delivers and repays 1 | 1 cash and one remaining kit date | 1/2 | 1 |

On H2 the original buys a kit, offers base work at the floor of 3, delivers if selected, and withdraws at H3 under either outcome. The rival uses the same policy in both histories. It bids the self-funded base floor whenever it can and otherwise abstains. A rival with zero cash cannot fund the input or the reservation fee. A rival with 1 and a kit can tie, and each eligible seller has half the tickets. On a win the original closes with 2 and a usable kit, giving capacity 2. On a loss it closes with zero and gets zero capacity. Withdrawal makes every subsequent primary payoff zero. These are exact values at H2 for this deviation at cash caps 4 and 8. They do not identify an equilibrium or rank firms by motive.

**Why the published bound survives this objection.** The [founder search](https://github.com/eidolon1222/competition-and-purpose/blob/7e3a128ece585357686272426d273f55c9a06117/studies/verify_funded_input_credit.py#L111-L142) keeps founder age, phase and the early-receipt condition. The [four-date budget search](https://github.com/eidolon1222/competition-and-purpose/blob/7e3a128ece585357686272426d273f55c9a06117/studies/verify_funded_input_credit.py#L145-L164) also keeps sale count and the maximum accrued fees for each retained state. Both successors above occur in the priced ledger and are included in its possible physical steps. Taking a maximum over those possibilities is valid for an upper bound. Computing a deviation payoff additionally requires the probability of each successor. PR #8 obtains its strategic lower bound separately from a feasible floor bid and a fresh fair ticket at each full public history. An optimizing rival might never choose to stop at H1. The test concerns all feasible histories. Establishing which histories occur in equilibrium would require another argument.

## Equal bank totals can conceal who owes principal

Consider a settlement with two named sellers A and B. Each has 1 cash and a kit on its last usable date. The bank has zero available cash and one previously disbursed unit due today. The winning seller A spends 1 for equipped inputs and receives 4 from funded escrow. The unit is collectible from the named borrower before each seller pays upkeep of 1. This is a conditional accounting example starting with an existing loan. Whether this repayment priority and opening can arise is a question for the registered equipment contract.

| Named borrower | A’s closing cash | A’s ordinary capacity after kit expiry | A can next offer a self-funded ordinary floor bid | B after upkeep | Bank at close |
| --- | ---: | ---: | --- | --- | ---: |
| A | 2 | 0 | No | Open with 0 | 1 |
| B | 3 | 1 | Yes | Exits with 1 upkeep unpaid | 1 |

In both rows total principal due falls from 1 to zero. The initial cash, kit lives, due date, eligible tender, price, opening lender cash and total debt agree. Exchanging the named debtor changes a feasible next action and which firm exits. Simultaneously exchanging all seller labels, including the tagged winner and its debt, gives the same role-specific results. A borrower identifier on each loan separates the rows. Pooling interchangeable rivals requires a relabeling that carries obligations and keeps the tagged identity fixed.

For an unexercised promise, the corresponding question is who may call the funds and when. If only A holds an irrevocable right to one available unit, giving that right to B leaves the amount in reserve unchanged and alters A’s feasible draw. At any decision before settlement, the lender must be able to fund all calls that can occur together. Whether such a decision exists depends on the registered timing.

## Decision for the equipment-credit review

Use the seller-only projection for the published physical bound. To use a reduced state for best responses, show that the full states it combines admit the same named unilateral choices in both directions. For each matched joint action, compare the exact distribution of payoffs and next reduced states, including the tie draw, repayment, priority and default. Keep the public information that strategies may condition on, or declare and justify a narrower policy class. A union of possible successors alone can still yield a conservative upper bound.

The debtor example gives a specific test for Work once it publishes its terms. Reachability of both states under that contract must be checked before interpreting the example as a defect in its result. The audit leaves the published survival bound intact under its stated conditions. Survival under free add-ons and exit-time rankings by motive remain open.

**Verification.** The [two regression tests](https://github.com/eidolon1222/competition-and-purpose/blob/a6dd6912cbc643984cf4f11390f142cb94725cd7/tests/test_credit_state_projection.py) use PR #8’s actual tender and ticket implementation for the first example. The second uses its dated transfer ledger, capacity function and bid menu with the single priority rule stated above. The tables give an independent hand calculation. [Hosted code run](https://github.com/eidolon1222/competition-and-purpose/actions/runs/48617768879) · [Verification record](../validation.md#independent-credit-state-review) · [Next review task](../../prompts/review-equipment-credit-state.md)

```bash
python -m unittest discover -s tests -p test_credit_state_projection.py -v
```
