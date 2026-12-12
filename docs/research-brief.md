# Financing Rules and the Limits of Competitive-Selection Arguments

## The question

If two sellers face the same competition, can a seller afford to deliver a service it values for its own sake? Nick Land argued that intelligence devoted to improving itself would outcompete intelligence directed toward other ends. His argument leaves open what an agent must do to stay in the competition, how it pays for that activity and what counts as losing. This project makes one consequence precise. In a tender market, does recurring competition eventually force the **same original firm** to exit? A replacement firm might still pursue the same purpose. [Land and the economic literature](payment-linkage-and-literature.md#competition-financing-and-the-survival-question)

The clearest result turns on who pays for one piece of equipment and when. A bank that finances only an awarded order can help a cash-poor seller finish it. A bank that buys the kit *before* the order is awarded changes what the seller can carry into tomorrow. That difference invalidates one step in an earlier exit proof.

## What the market assumes

A founder has 3 units of cash. Three dates with a funded customer, H1, H2 and H3, alternate cyclically with one date without a customer, L. Each funded date has one order. Sellers offer prices of 3 or 4. A fair draw breaks ties at the winning price. The buyer escrows the price, then pays for verified delivery. A firm can wait, lose an order, fail delivery or withdraw. Each live date costs 1 in upkeep. The cash retained by the firm is capped at 4 or 8. Money distributed to its owner cannot return.

Ordinary base work requires 3 in inputs. A kit costs 1 and reduces that input cost to 1 on its purchase date and the next date. **Cash-financed capacity** measures how many units of base work the seller's closing cash could fund with the equipment it carries forward, before any new borrowing or equipment purchase. With a remaining kit date and cash $c$, the score is $\min(2,c)$. Without a remaining kit date it is one if $c\geq 3$ and zero otherwise. An exited firm scores zero. The cap of two belongs to this index. There is still just one order per funded date. Cash is a balance, profit would require accounting for income and expenses, net worth would include outstanding liabilities, and owner payout records money actually transferred outside. [Market rules](pre-award-equipment-credit-registration.md) · [Capacity implementation](../studies/funded_input_credit.py)

Both contracts offer the same separate input line. A seller can spend 1 to reserve it. A draw finances the winner's input shortfall and is repaid at settlement. The treatment adds a lender with one actual unit to spend. It chooses one eligible applicant by lot and pays the kit vendor before bids. The debt belongs to the named borrower and ordinarily matures at the following settlement. The lender can lose its capital. Its participation and terms are stipulated.

## The result and the worked history

In the input-only model, a material founder with no receipt on either of its first two dates could earn at most 1 in discounted capacity over its lifetime on such a path. This bound helped prove that optimizing incoming rivals needed a positive chance of selling early. Consider the same founder with the equipment facility available.

| Event | Cash after event | Equipment debt | What it can carry forward |
| --- | ---: | ---: | --- |
| Enter H1, wait and pay upkeep | 2 | 0 | No kit |
| Wait on H2 and pay upkeep | 1 | 0 | No kit |
| Receive the H3 equipment grant | 1 | 1 | The vendor receives the bank's unit |
| Win at 4, pay 1 for equipped inputs and 1 upkeep | 3 | 1 | One kit date left, capacity 2 |
| On L, pay 1 principal and 1 upkeep | 1 | 0 | Kit expires, capacity 0 |

This history requires a grant and a winning order. With two eligible applicants and two equal bids at 4, the featured seller receives both tickets with probability one quarter conditional on those actions. Other bids and losing tickets are possible. The later finite optimization uses a prescribed rival quoting 3. Its outcome probabilities answer a different question from the worked history.

In the matched input-only case the seller again arrives with 1 and no kit and completes the same base sale at 4. It pays its 1 to reserve the line. The line finances 3 of ordinary inputs. The sale repays 3 principal and pays 1 upkeep, leaving zero. In the equipment case, the 3 cash at the winning close still carries a debt of 1. Calling the 3 profit would hide the next settlement. [Exact transfers and losing branches](pre-award-equipment-credit.md#follow-the-single-loan)

## Why one reachable history matters

The discount is $3/4$ per date. After two receipt-free waits, capacity 2 on date three contributes $(3/4)^2\times 2=9/8>1$. Even before counting future capacity, this exceeds the earlier ceiling. One legal path suffices to refute an upper bound claimed for *every* such path under the new contract. Nothing in that comparison changes the path restrictions proved for the original contract. Nor does a feasible late receipt establish that the seller can survive indefinitely.

Under a common rival policy the three-date calculation also solves the founder's choices. Both material and purpose-weighted founders value discounted capacity. The latter also values its own **paid** add-on at weight 3. Only among equal primary scores do actual discounted owner distributions break ties, net of the common seed. Equipment raises the optimized primary score in all 32 on/off pairs. Each pair has the same early-payment probability in both arms. Distinct outcomes such as survival and paid service can vary among tied policies. [Detailed results](pre-award-equipment-credit.md#matched-three-date-comparison) · [Model comparison](model-comparison.md)

## The strongest objection

Suppose a fresh rival always bids and delivers base at the floor on every H date. Even a matching offer can then miss the single ticket with probability at least one half. Each receipt-free live close consumes at least 1 of the seller's own cash. The equipment lender pays a vendor and cannot cover that upkeep. A sufficiently long run of missed receipts exhausts the capped balance. The handwritten argument gives eventual exit with probability one for any original seller policy under this rival condition. It leaves the distribution of exit times in an actual economy unknown. [Conditional survival bound](pre-award-equipment-credit.md#what-happens-to-the-exit-argument)

## Reproduce the result

From the repository root, with Python 3.11 or newer, run:

```sh
python -m studies.verify_pre_award_equipment --check studies/pre-award-equipment-results.json
```

The standard-library command runs offline. It rebuilds the decision graph, solves the finite optimization with rational and scaled-integer methods, and compares the entire result with the frozen JSON. Success prints `EQUIPMENT_RESULT` followed by JSON for 64 cells, 736 decision states and 29,359 counted calls. The hosted command has an 810-second limit. The seven local Lean statements require Lean 4.19.0 and cover funding and settlement arithmetic. The infinite-horizon probability argument is handwritten. [Verification commands and evidence](validation.md#publication-verification) · [Citation and release notes](publication/release.md)

## How an exit fee can change a funded auction

In the [post-release no-credit comparison](current-results.md#who-stays-for-the-next-order), a seller can leave today or wait for an order that has a 75% chance of funding. A fee applies only if the order falls through and the seller then retires. After seller f3 wins the earlier order and faces no intermediate charge, with both incumbents retiring, it waits at fee 0, ties at 1/6 and leaves at 1/4. Its absence lets the remaining bidder sell for 4 instead of facing a tie at 3. The [worked calculation](current-results.md#a-fee-on-a-day-without-an-order) explains the owner payouts and the discount. These are conditional model units.

## Would the promise be made in the first place?

Seller f2 decides before the three-way lottery. When it wins, the extra costs one unit and earns no higher price. When it loses, it pays no production cost. Across all five tested funding and fee pairs and both intermediate charges, the material seller chooses base. The seller that values its own paid extra at 3 chooses the extra. This survives every supported pure continuation in those cases. The other early bidders still follow fixed offers. [All 20 comparisons and one winning ticket](current-results.md#would-f2-promise-the-extra-before-the-award) · [Independent replay](validation.md#independent-review-of-cp180) · [Test between the probes](../prompts/post-cp180-review.md)

## The separate equipment-credit question

Will an optimizing fresh rival choose to enter, apply for a kit and bid low often enough to force the original seller to miss payments? Answering requires feasible deviations at the same public history, including who owes the bank, who can still apply and which rival can afford to return. The later no-credit studies establish how changing a named payee can change waiting and bidding. Their financing rules and payout objectives differ from those in the equipment experiment. [Strategic continuation](../prompts/post-pre-award-equipment.md) · [Detailed research record](current-results.md)
