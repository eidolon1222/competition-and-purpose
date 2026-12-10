# Why a tagged firm eventually exits the regular continuing market

**H2, conditional mathematical result.** Under the CP126 continuing-tender rules, the original firm's probability of surviving forever is zero if fresh material founders choose primary best responses at each reached opening. This includes the regular calendar with three willing customers and one unwilling customer every four dates. A sale by a rival leaves the original firm free to bid again. What ends its business is the positive probability of repeatedly losing the receipts needed to pay its common expenses. The argument allows premium sales, reinvestment, random bids and responses to earlier actions. It gives a conservative tail bound, with no calibrated prediction of an exit date. [Prospective registration](continuing-market-receipt-registration.md) · [Market](continuing-tender-design.md) · [Physical ledger](continuing-tender-ledger.md) · [Earlier conditional budget](continuing-tender-cycle-margin.md)

## Assumptions and equilibrium

Start from the registered seed and any public phase, or an attainable live state of that market. Each willing customer funds one verifiable order through the buyer. A different founder receives 3 outside units each date and may admit its own new firm immediately or keep the money outside. An outside owner has zero operating capacity and cannot come back with that seed as the same firm. A live firm owes 1 each date. It may quit, buy equipment repeatedly after expiry, or bid 3 or 4 for funded base work with or without the add-on. Receipt follows actual completion. A failed award leaves no seller receipt or reoffer. There is no borrowing, kit resale or returning owner payout. The kit costs 1, lasts two dates and cuts base inputs from 3 to 1. The buyer's initial escrow, household payment, verification expense, rival endowment, uniform tie selection, cash cap and owner distributions follow CP126.

The new material founder maximizes its own expected discounted financed capacity. Its discount is 3/4 and its capacity is between 0 and 2 per date. Discounted net owner cash breaks primary ties. Consider a subgame-perfect profile with public histories and simultaneous offers before the fresh uniform ticket. In particular a pure or mixed stationary Markov-perfect profile must satisfy this primary best-response inequality at every reachable admission history, including against a complete feasible unilateral deviation. The proof uses that necessary inequality. It works for history-dependent behavioral profiles with the same conditional best-response property and for arbitrary play by the original firm. It supplies neither an equilibrium-existence theorem nor a list of policies. There is no finite-state quotient or symmetry restriction on players' strategies.

## 1. A fresh firm must earn its first receipt quickly

With no receipt the seed finances at most one unit of discounted capacity in the firm's whole life. On the first date, not buying equipment leaves at most 2 after upkeep, below the ordinary base cost of 3. Buying a kit and losing, failing, or waiting leaves 1 cash and a live kit, financing one unit. By the end of the second receipt-free date, buying no kit leaves at most 1 cash and no kit. Having bought a kit leaves at most zero cash, even if a kit remains usable. In either case no new bid can fund base work. Obligations continue, and there is no other source of operating money. Withdrawal and staying outside cannot improve this no-receipt capacity bound.

Consequently any first paid sale is on the admission date or the immediately following date. Waiting once can be viable. With seed 3, an H1 entrant can wait, pay its first charge, then buy a kit and fund base work with its remaining 2 on H2. For an H3 founder the second date is L, so any first paid sale must be on H3 itself. This deadline concerns a first **paid completion**, including off-equilibrium wins and failures.

## 2. A best responder has a positive chance of collecting

Let the seller cash cap be $M$ and put $N=2(M+1)+2$. This is an upper bound derived from recent paid sales and one-time seeds. A still-open firm needs one of these within the preceding $M+1$ dates. Per date at most one new founder and one paid seller can supply these events. Counting the original seed and the latest invitation gives the conservative bound $N$ on participants. At caps 4 and 8 these bounds are 12 and 20. No entry is denied on this account.

A new firm facing any willing tender can buy a kit, bid 3 for base work and deliver if selected. This menu is available before the award against every collection of competing bids. Its win probability is at least $1/N$ because 3 cannot be underbid. Its closing cash is 3 on a win and 1 on a loss. With one kit date left, the respective financed capacities are 2 and 1. All future primary payoffs can be kept nonnegative. Every primary best response therefore earns expected value at least $1+1/N$. This is a lower bound from a deviation. It allows a best responder to do better by waiting or bidding 4.

Write $r$ for the conditional probability of any own paid receipt by this particular founder. On no receipt its lifetime primary payoff is at most 1. On a receipt path the entire discounted primary payoff is at most $U=2/(1-3/4)=8$. Conditioning on those two events bounds the best response above by $1+(U-1)r$. Together the bounds give

$$
r \geq \frac{1}{N(U-1)}=\frac{1}{7N}=:\varepsilon .
$$

This does not require independence of founders' successes or of their decisions. If a fresh founder also values its own completed and paid add-on at weight $w$ in $[0,3]$, the identical argument uses $U=(2+w)/(1-3/4)$. On a no-receipt path it earns no purpose points. The tagged firm's own objective can vary freely.

## 3. Two disjoint receipt opportunities can exhaust the tag

At H1, the invited founder has probability at least $\varepsilon$ of receiving an order on H1 or H2. At H3, a different founder, conditional on that complete history, has probability at least $\varepsilon$ of a receipt on H3. A tagged firm that has already exited already meets the exclusion event. Conditional on it still being live, iterated conditioning gives at least $\varepsilon^2$ for earlier exit or both rival receipts. These are distinct sales from the three available. They do not consume the same ticket twice.

The tag can then have at most one sale in this four-date block. It begins H1 without a live kit because L ages the last possible purchase. Even a price-4 base sale requires at least 2 for kit plus input, or 3 for ordinary production. Maximum sales margin for the block is therefore 2. Four dates of ordinary upkeep cost 4. Extra inputs, wasted purchases and distributions can only reduce retained cash. A tag surviving such a block loses **at least 2 cash**, including when its only sale clears at the high price. The CP128 inequality gives the same result for every possible sales mask.

**Worked example.** Start just after L with 3. The H1 founder is paid on H2 and the H3 founder is paid on H3. Let the original firm still win H1 at 4, pay 1 for a kit and 1 for base work. After four charges its cash is at most $3+4-1-1-4=1$. If it paid for the extra service it has at most zero. If a second block also has two rival receipts, even the base-only firm starting at 1 cannot cover its expenses. A different firm may continue to sell after the tag exits.

## 4. Survival bound and its limits

After a settled L the tag has at most $M-1$ cash. Write $K=\lceil M/2\rceil$. If the tag survives $K$ consecutive blocks with two rival receipts apiece, it must lose at least $2K>M-1$, a contradiction. Iterating conditional bounds gives at least $\eta=\varepsilon^{2K}$ probability of exit over the next $4K$ dates, from every such live boundary. Conditional survival through $j$ windows is at most $(1-\eta)^j$, which tends to zero. Any initial public phase has a finite prefix to such a boundary. With an arbitrary initial H1 cash of $M$ one may instead use $\lfloor M/2\rfloor+1$ blocks for the first bound. No claim about the frequencies of different equilibria is needed.

| Material founders | Max bidders used in bound | Founder receipt floor | Blocks per exit window | Conditional exit floor per window |
| --- | ---: | ---: | ---: | ---: |
| Cash cap 4 | 12 | 1/84 | 2 | $(1/84)^4$ |
| Cash cap 8 | 20 | 1/140 | 4 | $(1/140)^8$ |

A reachable closed recurrent class that keeps the original tag solvent would contradict this uniform bound. An exceptional infinite path of probability zero can still be physically feasible. No-demand, zero tag purpose weight and zero extra cost controls give the same permanent-identity exclusion where the stated entry mechanism applies, or direct exhaustion under no demand. Interchanging equally funded seller labels changes no cash bound. The result also excludes indefinite survival of a material tag. It therefore supplies no ordering of exit times by motive. It is consistent with repeated paid purpose through a succession of different firms.

**Strongest objection.** Seed timing and the absence of working capital outside paid tenders matter. A founder allowed to preserve the right to participate later without paying upkeep need not collect in the two-date window. Independent income, a credit line, a sufficiently valuable outside capacity opportunity, or an uncapped payoff could break a premise. The proof leaves those variants open. The IID dry-spell argument in CP126 is separate. This result uses a regular calendar with funded buyers and does not rely on an arbitrarily long absence of demand.

## Verification and literature

`python studies/check_continuing_receipts.py` compares a separately written account recurrence with the original CP127 ledger, including mirrored floor ties, waiting and later sale. It checks every relevant cash/kit projection over the four-date block with both caps and extra costs, arbitrary boundary cash, every starting phase for a new founder, and the zero-demand boundary. `cd formal && lake env lean continuing_review/ReceiptBudget.lean` checks five integer statements and prints their axiom dependencies. The entrant incentive, conditional probability iteration and equilibrium scope are handwritten mathematics. [Public verification record](validation.md)

Maskin and Tirole define Markov strategies in observable-action games. Ericson and Pakes model industry dynamics with entry, investment, exit and responding firms. The argument here is a bound for one specified cash-and-capacity market and one identified firm. It does not estimate an industry model or claim a general equilibrium method. [Maskin and Tirole (2001)](https://doi.org/10.1006/jeth.2000.2785) · [Ericson and Pakes (1995)](https://doi.org/10.2307/2297841)
