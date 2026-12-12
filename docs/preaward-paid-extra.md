# CP180: Decide on extra work before knowing who wins

**Exact finite-model result.** At the same price, the second seller
prefers the base offer under its material objective and the costly
extra-work offer under its purpose objective. This holds in all 20
registered comparisons, even though the seller chooses *before* a
three-way award and cannot choose which downstream pure equilibrium
occurs. It is not a claim that the auction or any real market
selects a particular equilibrium.

## What changes

In [CP179](joint-fee-funding-boundaries.md), all early H3 offers
were held fixed. Here the second seller f2 chooses its price-3 offer:
BB promises base work and BA promises extra work if paid. The other
two sellers make the same offers and buy the same kits in either
case; both f2 objectives have the same menu and information.
H3 offers and the named payee key the later public histories.
The three price-3 ties all settle when their named seller is
selected, at weight 1/3 each under the pinned
[CP157 uniform-award rule](three-paid-tickets.md). These are
the same booked H3 offers and transfers as in [CP172](named-payee-wallets.md).
F2 pays the extra input only if it actually wins under BA. It
keeps 3 in the firm instead of 4 on that ticket, with H3 capacity
1 under either offer and no owner payout. If f1 or f3 wins, f2's
unpaid offer changes neither its wallet nor its H3 payoff.

A six-history pure continuation specifies a supported H5 action
tuple for every dry and funded arm at all eight earlier L nodes in
each bid/payee history, then one supported L profile per history.
Each seller's L deviations use the actual continuation of the
profile it would reach. One never stitches an action from one
history's dry subgame to another history's funded subgame. The L
payoff and the H5 discount are unchanged from CP179. The H3 score
adds immediate f2 capacity, the value of its own **paid** extra
(0 or 3), and 4/5 times the actual owner payout. It adds 3/4 of
the L payoff; retained cash contributes only at H5. Neither seller
gets a separate reward for cash merely held at H3.

The [prospective registration](../configs/preaward-paid-extra.json)
sets funding p = 3/4 at fees x = 0, 1/6, 1/4, 1, plus the separate
p = 1/4, x = 85/288 boundary case and both low-date charges. Exact
native and independent direct-wallet reconstructions match all 120
conditional masks and count the same H5 label domains at all 960
L nodes (1,920 dry/funded subgames across probes). No missing H5
pure continuations or empty L supports were suppressed.

For each history all of its supported H5 labels at a node produce
the same earlier payoff vector. Several L profiles can be supported;
the verifier keeps their indices, groups by **exact f2 score**, and
counts all compatible label combinations including off-path choices.
It preflights the full six-history Cartesian join over these groups.
In these 20 cells there is one score group per history and hence one
margin each. This is not one strategy: selector counts can differ
by many orders of magnitude and are never probabilities. The
comparator uses only the actual award weights, not these counts.

## Worked case and ties that do not reverse the early choice

Take zero low-date charge, a 1/6 exit fee, and 75% funding.
The complete H3-origin f2 scores are:

| f2 objective | Actual H3 payee | BB: base | BA: paid extra |
| --- | --- | ---: | ---: |
| Material | f1 or f3 (each a separate 1/3 ticket) | 6/5 | 6/5 |
| Material | f2 | 17/5 | 14/5 |
| Purpose | f1 or f3 (each a separate 1/3 ticket) | 6/5 | 6/5 |
| Purpose | f2 | 9751/2560 | 16333/2560 |

Only the actual f2 award changes the result. For the material
seller this conditional loss of 3/5 averages to **−1/5** before
the award. The pooled scores are 29/15 (base) and 26/15 (extra).
For the purpose seller, immediate paid extra contributes 3
if awarded, or 1 beforehand. Its paid-ticket L score falls from
2397/640 to 2031/640; after discounting and the one-in-three
weight this offsets 183/1280 of that 1. The pooled scores are
3179/1536 and 22477/7680, a difference of **+1097/1280**.
Nothing in the model awards points just for making the offer.

At this same fee, paid-f3/C0 retains four L profiles for each offer
and objective; all give f2 the same score. At the 25%-funding
boundary, BA/paid-f2/C0 retains four L profiles for purpose and
BB/paid-f2/C1 retains all eight. Both objective rankings survive
those continuation ties. Across all ten material cells BA−BB ranges
from −33/160 to −31/160; across all ten purpose cells it ranges from
+1537/2560 to +1097/1280. No early offer tie was found at these
registered probes. The full archive preserves each score and
margin, the support masks and exact selector counts, and a
compatible six-history witness for every margin.

## How to verify and what not to infer

The archive holds the complete replay source, prospective
registration, two deterministic receipts, eight focused Python
checks, and eight audited Lean 4.19.0 declarations. Both native and
direct replay reproduce the same conditional node vectors, H5 label
digests, payoff groups, witnesses and pooled signs. Native replay
uses 5,972 ledger calls; both procedures use 308,028 counted
operations. See [validation](validation.md#cp180-same-price-extra-before-the-award).
The Lean declarations certify named rational and integer identities,
not game completeness, empirical model calibration, or H3 behavior.

**Strongest objection.** Only f2 may change its H3 offer. Announced
offers, fair tie handling, the horizon and objective values are
assumptions, and the domain is only five exact parameter probes.
These finite pure-strategy results do not establish joint H3
equilibrium, a choice rule for the later market, real-world survival,
observed motives or a verdict on Land's broader competitive-selection
thesis. [Next: test the entire joint fee and funding rectangle](../prompts/180-next-research-step.md).
