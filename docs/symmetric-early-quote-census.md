# CP188: Who can charge 4 when a rival can charge 3?

Price 4 is affordable to the buyer, but it does not win against an
admissible bid of 3. When a bid of 4 wins, it leaves no surplus for the
buyer-owner after the buyer resells the service for 4. A price of 3 leaves
one unit. That difference is booked, not assumed from the seller's budget.

The [prospective registration](../configs/symmetric-early-quote-census.json)
adds the same price options to all three sellers. It tests the strongest
remaining objection to [CP187](continuous-middle-seller-voluntary-entry.md):
bidding was voluntary but prices were fixed. Both outer sellers can bid 3,
bid 4, or remain active without bidding. The middle seller can offer base
or paid extra at either price, or wait. Early decisions still precede the
award and later funding. Late offer prices, costs, decision dates, kit
clock, charges, and payoffs otherwise remain unchanged. The three CP186
parameter pairs are reserved for later strategic scoring, not treated as
scored by this census.

## Recorded awards and custody

| Early observation | Count of public histories |
|---|---:|
| A named seller is paid at 3 | 48 |
| A named seller is paid at 4 | 20 |
| All sellers wait: nobody is paid | 1 |

The 45 joint early offer profiles produce 69 actual public award
histories. Twenty-eight of the histories retain admissible offers above the
minimum; those offers have no award weight. Forty-four histories have more
than one seller in the cheapest group. These are counts of histories, not
estimated frequencies. Within a profile, the actual award is uniform
across the cheapest offers only; all-wait yields no award with certainty.

For example, (3, base at 4, 4) pays only the first seller at 3. The other
two quotes remain legitimate offers, but not possible recipients. If the
outer sellers instead both quote 4 while the middle waits, each wins with
probability 1/2. Reserving 4 in escrow uses the entire opening buyer
budget. The ledger posts resale, then payment out of escrow; the buyer
closes with 4 and its owner gets no sweep. At price 3, escrow leaves 1
uncommitted, and the same retail sale gives the buyer-owner a sweep of 1.
Equal closing buyer cash does not imply equal buyer earnings.

A sole middle base bid at 4 delivers and leaves seller cash 4 plus an
owner payout of 1 after service. A sole middle extra bid at 4 also leaves
cash 4, but no owner payout: the extra costs one unit and is counted as
delivered only if that offer is paid. There is no failed early delivery in
this registered menu. Later funded census counts do include possible
failed attempts and refunds; they are not paid output.

## What fit and what did not

The original ledger and a separate direct-wallet program agree on all 69
early histories, 1,104 intermediate prefixes, and both terminal menus and
named ticket digests for every prefix. The ledger cross-checks all 21 held
early histories and 240 literal historical L wallet rows from CP182,
CP184 and CP186. The other 96 held L wallets are rebooked and agree with
the direct model, not an additional byte-for-byte historical comparison.
The direct program reproduces the five CP186 middle-wait early rows and all
80 corresponding L wallets and terminal rosters. A price-4 offer makes a
history new even if that offer loses or another case closes at identical cash.

The 768 new L prefixes have 551,712 funded named tickets in the logical
census, including 268,896 possible selected refund tickets. The chosen
first-cover schedule takes 13,484 separate funded witness tickets while
preserving each public prefix. Dual original/amended checks alone would
take 26,968 calls, above the 18,000-call ceiling. Counting the 2,281 actual
setup/H3/L calls and a further 1,536 forecast calls for one dual dry
control per new prefix gives **30,785 forecast calls**. The preflight
books **zero new H5 settlements** and produces no payoff or equilibrium
results. A complete uncompressed receipt is regenerated from each solver
and checked by digest and exact row parity.

This is a budget stop for one proposed cover, not a proof that a cheaper
cover is impossible. Holding setup and those dry controls fixed, the
funded ceiling is 7,091 witness tickets. The 5,888 distinct buyer classes
need at least one ticket each under the same prefix-preserving audit
design. It remains open whether the other component requirements can fit
in the gap. Lean checks eight arithmetic statements about the specified
cases, cash accounting and budget; it does not certify the ledger or
prove the model's empirical validity. No new data, mixed-strategy result,
or conclusion about Land's broader claim follows.

[Next: look for a budget-fitting, prefix-preserving cover](../prompts/188-next-research-step.md).
