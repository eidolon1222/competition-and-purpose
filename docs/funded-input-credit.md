# Can working credit keep the original seller in business?

A lender with 3 units of actual cash can finance an entrant’s first sale on its **third** market date. The new sale breaks the physical two-date deadline in the [no-credit market](continuing-market-receipt-bound.md). Its value depends on what the entrant is trying to accomplish. A seller seeking productive capacity can finish that sale with zero operating cash and no equipment. Under the contract tested here, fresh material competitors must still have a positive chance of collecting *earlier*. That is enough to force eventual exit of any particular original firm. For an entrant that values a costless extra service, a third-date sale has value of its own. The same proof leaves an open case. [Prospective registration][registration] · [Frozen exact results][results]

## The credit contract

The regular calendar contains three funded tenders (H1, H2 and H3) followed by one date without a tender (L). A new owner may keep its seed of 3 outside or start a distinct firm. Every active firm owes upkeep of 1 per date. A kit costs 1 before the award, lasts two dates and lowers the base input cost from 3 to 1. The buyer escrows a price of 3 or 4. Firms may quit, lose, fail after selection, or complete the promised work. A solvent loser can bid again. Retained cash is capped at 4 or 8. [Full baseline rules](continuing-tender-design.md)

On a willing date any firm can pay a nonrefundable reservation fee of 1 from cash on hand. If it wins and delivers, the lender pays the actual input shortfall, up to 3, directly to the input provider. The buyer's escrow pays the seller, then the principal goes back to the lender before upkeep. Each purchase must be feasible when bids are made. The line covers productive inputs only. Kit purchase, fees and upkeep still require the seller’s own money. The capital owner receives the fees. At close we measure how many base units the seller can finance from retained cash and existing equipment before a new investment or reservation, as in PR 6.

Because a tender awards at most one order, several firms may buy contingent commitments against one funded reserve. In the checked three-way tie the sellers paid 3 in fees for reservations with a combined face amount of 9. On each possible ticket the actual loan was at most 3. The lender finished with its original 3 and the capital owner received 3 in fees. A failed award produced no draw or supplier payment. The fee and the full escrow refund were recorded separately. [Dated cash ledger](../studies/funded_input_credit.py)

## One sale by hand

Take an H1 entrant, cash cap 4, extra cost 1, no kit and opening cash 3. Other sellers' offers allow the entrant to win at 4 on H3. This is a feasible history, with no assertion that a premium bid is an equilibrium.

| Date | What the entrant does | Actual loan | Earned receipt | Upkeep paid | Closing cash | Cash-financed capacity |
| --- | --- | ---: | ---: | ---: | ---: | ---: |
| H1 | Waits | 0 | 0 | 1 | 2 | 0 |
| H2 | Waits | 0 | 0 | 1 | 1 | 0 |
| H3 | Pays the fee of 1, borrows 3 for ordinary base work, completes, then repays 3 | 3 | 4 | 1 | 0 | 0 |
| L | Cannot cover the next charge and exits | 0 | 0 | 0 of 1 | Closed | 0 |

Without credit the available 1 on H3 buys neither ordinary production costing 3 nor a kit *and* its input costing 2. At price 3 with credit, the same late entrant completes a paid sale but defaults on upkeep that same day. If it fails after selection, the buyer recovers escrow, the lender advances zero, and the firm loses its reservation fee. A founder declining at birth keeps the entire seed outside. These outcomes distinguish credit approval, input disbursement, verified sale, available cash and the firm's survival.

## Exact receipt dates and payoff ceilings

Ages below count from the founder's own admission. The numbers are possible ages for its **first completed and paid sale**. Every phase, both caps, both input costs and the identical no-credit control were checked. No first sale can happen at age four or later. Anyone who spent the first three dates without a receipt has used at least the 3-unit seed on upkeep. Credit requires a fee out of existing cash.

| Opening phase | Without credit | With credit |
| --- | --- | --- |
| H1 | 1, 2 | 1, 2, 3 |
| H2 | 1, 2 | 1, 2 |
| H3 | 1 | 1, 3 |
| L | 2 | 2, 3 |

The strategic question concerns all paths with **no sale in the first two dates**, including those with a paid third-date sale. With no early sale, buying a kit on the first willing date can give one unit of financed capacity at its close. When that happens the next charge exhausts the remaining cash. If a third-date sale is possible, the firm must instead have reached age three with exactly 1 cash and no kit. Both prior charges used 2. Any earlier spending would have consumed the last unit needed to reserve the line. Buying a fresh kit then leaves no fee or input. Buying the reservation allows ordinary inputs of at most 3. A sale at 4 leaves at most zero after repayment and upkeep. The firm cannot finance another bid. Thus the late sale cannot add capacity, even if it is paid at the premium.

With an extra cost of 1, ordinary base plus extra work costs 4, so the late founder cannot include the add-on. With a free add-on valued at weight 3, the late founder can earn $3(3/4)^2=27/16$ in discounted primary value while ending with zero capacity. At H1 and H3 the ceilings below are exact. At H2, age three is L and the ceiling is 1 in every listed arm. These ceilings bound a best response by its path outcomes without assuming which bid opponents choose.

| Fresh founder | Add-on cost | Maximum primary value with no early sale at H1 or H3 | Lower bound on early-receipt probability, cap 4 / cap 8 |
| --- | ---: | ---: | --- |
| Material, weight 0 | 0 or 1 | 1 | $1/84$ / $1/140$ |
| Purpose, weight 3 | 1 | 1 | $1/228$ / $1/380$ |
| Purpose, weight 3 | 0 | $27/16$ | Inconclusive at both caps |

## Conditional long-run result

Let the tag be the original firm, and a receipt be an actual completed sale by the named firm. Fix a regular calendar with the financing contract above, one distinct independently funded founder per date, a fair ticket among equally priced eligible sellers and discount $3/4$. Each fresh founder chooses a primary best response conditional on its reached public admission history. Owner cash breaks primary ties. These are necessary incentives in pure or mixed stationary Markov-perfect play and in history-dependent sequentially rational play of the defined market. The original firm's own strategy is unrestricted. Existence of a full strategic equilibrium is a separate question.

1. **A feasible deviation.** Write $M$ for the cash cap. At most $N=2(M+1)+2$ firms can bid. A live firm needs either its seed or a recent paid sale within $M+1$ dates because a receipt-free live date consumes at least 1 cash. At most one new seed and one paid sale occur per date. The conservative bound counts the initial seed and the current invitation as well. Bank approvals supply no free upkeep and the lender is repaid at each settlement, so the count still applies. No seller is excluded by a numerical cutoff. A fresh firm can buy a kit and offer self-funded base work at the floor of 3. Winning yields current capacity 2, and losing yields 1. With at most $N$ tied bidders and nonnegative continuation, the expected primary payoff of the whole deviation is at least $1+1/N$. Conditional on a free add-on valued at 3, including it raises that guaranteed bound to $1+4/N$.
2. **Why an early rival receipt has positive probability.** Let $r$ be the probability of an own paid sale by age two. The material founder's lifetime primary value is bounded by $U=2/(1-3/4)=8$. Its primary value on the complement of an early sale is at most 1, even allowing a third-date sale. Its best-response payoff must therefore satisfy
   $$
   1+1/N \leq (1-r)+Ur,\qquad r\geq 1/(7N).
   $$
   With purpose weight 3 and extra cost 1 the complement still pays at most 1, while $U=20$. The same deviation yields $r\geq 1/(19N)$. These facts allow optimal waiting, reservation and premium bids. The initial self-funded floor bid is a feasible deviation used to bound the actual best response.
3. **Two distinct founders and the original seller’s budget.** A founder on H1 has the stated chance of a paid receipt on H1 or H2. A different founder on H3 has the same conditional bound on an early sale, which can only occur on H3 since the next date is L. Conditional on the tag still being live, iterating the inequalities gives probability at least $\varepsilon^2$ of earlier tag exit or both distinct rival receipts. Independence is unnecessary. The tag then has at most one sale in the four-date block. Starting after L, it has no kit. Even premium base work has margin at most 2 after productive costs. Draw and repayment cancel and any reservation fees further reduce its cash. A tag surviving the block with fees $F$ satisfies $B_{\rm close}+F+2\leq B_{\rm open}$. With zero sales it spends at least 4 on upkeep.
4. **Survival.** At a settled L the tag has at most $M-1$ cash. Write $K=\lceil M/2\rceil$. Surviving $K$ consecutive adverse blocks would cost at least $2K>M-1$. Each $4K$-date window therefore has conditional exit probability at least $\varepsilon^{2K}$. Survival through $j$ windows is bounded by $(1-\varepsilon^{2K})^j$, which tends to zero. An arbitrary starting phase has a finite prefix to such a boundary. This excludes a recurrent class with the same solvent original under the stated founder objectives. It supplies no calibrated exit time, no ranking of motives by survival duration, and no restriction on continued purpose through replacement firms.

**Boundary of the result.** For free extra work valued at 3, the computed H1/H3 complement ceiling $27/16$ exceeds the guaranteed immediate-deviation values $4/3$ and $6/5$ at caps 4 and 8. The inequality above gives no positive early-receipt bound in those histories. H2 alone yields lower bounds $1/57$ and $1/95$. A first sale at H3 can now belong to either the H1 or the H3 founder. Treating their entire physical windows as disjoint would count the same ticket twice. This is a precise failure of this certificate. Survival and exclusion in that control both remain open.

## Verification and interpretation

The [posted ledger](../studies/funded_input_credit.py) and the [independently written balance recurrence](../studies/verify_funded_input_credit.py) agree across **2,784 dated market resolutions** in **224 one-date state/control combinations**. This includes both fair-ticket outcomes, actual draws, failed deliveries and voluntary exits. The credit-off transitions were compared with PR 6's checker, which had been tested against the original CP127 ledger. The frontier search covered **64** cap, cost, credit, phase and weight combinations. It counted **17,286** transitions including the posted market cases. Hand-worked cases and the explicit deviation checks are additional. Enumeration was below the registered 500,000 ceiling. The [machine-readable output][results] separates an absent certificate at a willing H from an opening L with no immediate tender.

The path search merges only future-equivalent own cash, kit and phase states, retaining the largest score for a founder or the largest sum of fees for a tagged budget. This is valid for a universal physical bound because each date ends with lender principal restored. The equilibrium proof keeps the full public history. Five [Lean integer lemmas](../formal/continuing_review/FundedInputCredit.lean) check secured repayment, cancellation of principal, late affordability, closing cash and the fee-adjusted block budget. The strategic deviation and probability iteration are handwritten. [Exact hosted study and Lean output][job] · [Validation record](validation.md)

A hosted checkout reproduces the calculation with these commands.

```bash
python -m studies.verify_funded_input_credit
python -m unittest discover -s tests -p test_funded_input_credit.py -v
(cd formal && lake env lean continuing_review/FundedInputCredit.lean)
```

The result applies to a posted-price, short-lived line repaid from existing buyer escrow. Earlier [two-tender work](reinvestment-entry-results.md) changed payment timing and subsequent eligibility. The present contract finances production conditional on an award. It neither ties up bank principal before several simultaneous kit purchases nor finances an unsuccessful bidder's upkeep. The treatment size and fees are model units. Public supplier records did not supply a calibration for this contract. The [next test](../prompts/post-funded-input-credit.md) moves one financing decision before the award, where several borrowers may need real funds at once.

[registration]: https://github.com/eidolon1222/competition-and-purpose/blob/1ce31328f2048a172473d918e2d22106cdb5fa2a/docs/funded-input-credit-registration.md
[results]: ../studies/funded-input-credit-results.json
[job]: https://github.com/eidolon1222/competition-and-purpose/actions/runs/48589017278/job/149303407553
