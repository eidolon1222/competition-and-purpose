# CP177: A shared dry-date exit cost raises the bar for waiting

**Exact finite result.** A one-unit cash-capped cost for voluntary
retirement on the dry final date raises the paid third seller's
zero-low-charge waiting threshold from **2/3 to 8/9**. It also
moves five waiting cutoffs for the second seller, unlike the
earlier third-seller-only changes. No buyer or funded-auction
rule changes. The buyer can nevertheless face a more expensive
order because one bidder retired before demand was known.

## Matched treatment

[CP176](dry-third-seller-retirement.md) allowed voluntary retirement
after finding out the final date was dry. The
[CP177 registration](../configs/common-dry-exit-cost.json) retains
all menus, H3 bids and actual paid receipts, both low-date charges,
both objectives and the original four H5 seats. Its only change
is that on dry H5, any active seller who pays the service charge
and chooses to retire pays the lesser of one unit or remaining
cash to a separate liquidation account before receiving an owner
payout. No fee is booked on a service-charge default, the earlier
low date, or a funded final date. The cap creates no debt. The
fee is available on exactly the same terms to f1, f2, f3 and f5.

H5 responses are solved for both treatments against the same
others' actions. The earlier L moves are simultaneous, before
the funding draw. In each complete pure continuation assignment
every dry/funded subgame has a response, including branches off
the selected L path. Exact paired comparisons keep every tie.
Owner payout is weighted at 4/5, retained firm cash at 1/4 and
the H5 continuation discounted by 3/4 in both arms.

## Worked case and why the buyer pays more

Take BA, f3 paid at H3, zero L charge, both focal sellers retired,
and p = 3/4. The f3 early retirement score is **12/5**. If f3
waits and H5 is dry, it starts H5 with 3, pays the service charge
of 1, and retires for the 1 left after the new fee. Its dry score
is **4/5** instead of **8/5**; waiting at dry H5 would only keep
2 in the firm for score 1/2, so dry retirement is still preferred.
On a funded H5 the same two-way tie gives f3 a terminal score
of 2. Thus the new earlier waiting score is:

```text
1 + (3/4)((1 - p)(4/5) + 2p) = 8/5 + (9/10)p
wait minus early retirement = -4/5 + (9/10)p
```

At p = 3/4, waiting now scores **91/40**, losing by **1/8**,
whereas without the fee it won by **1/40**. F3 retires at L.
Conditional on funding, f5 now wins alone at 4 and the buyer
keeps 0. If f3 were still present, the two would tie at price
3 and the buyer would keep 1. This is a changed roster, not
a fee passed through on a funded order. Both focal supports
remain WR and RR in this worked arm.

The shift is broader than f3. When **f2** was paid at H3, both
material BA/C0 and material BB/C1 move f2's cutoff from **2/3 to
8/9**. At 75% funding, f2 switches from waiting to retiring in
both; f1 can still do either. The other three paid-f2 focal
cutoffs move from 64/207 to 142/285 (BB/C0, purpose), or from
32/213 to 128/309 (BB/C1 and BA/C0, purpose). Paid-f3/C0 changes
only f3's support; the four occurrences are two bid profiles
times two focal weights, not distinct threshold values.

**Negative controls:** With paid f3 and charge 1 in the worked
focal branch, retaining 1 at dry H5 (score 1/4) now beats paying
it all in the fee and exiting for 0. Earlier waiting is still
worth only **3/4** versus **8/5** for early retirement at p = 3/4.
An unpaid f3 with an empty wallet can still default on the dry
service charge, and owes no liquidation fee; this is not the
same event as a zero-dollar earlier voluntary exit.

## Validation and limits

- All 192 H5 cases and 96 L prefixes match an independent wallet.
  31,776 action profiles and 43,584 named tickets are retained.
  In 576 dry profiles, 390 have a positive posted fee, totaling
  516 fee units over the entire test grid. Seller totals are
  36, 132, 60 and 288, not spending forecasts. Every funded digest
  and all 20,712 possible refund cases stay unchanged.
- The exact native, source-pinned replay books both fee settings
  on every dry profile and checks cash conservation at each seller.
  The original and L-charge-amended ledgers make 2,410 calls
  including setup. At charge 1 their full traces match; at charge
  0 only the shared H3 prefix is a valid original-charge control.
  The amended zero-fee dry traces recover every CP176 digest.
- Both exact solvers match 24 paired pure laws and 174 funding
  probes with exact roots, interval closure and endpoints. Nine
  full-law support sets change at some p, five of them also change
  focal support. No missing final pure continuation or empty
  L support. Label counts (1,721,266,304 over the treatment arms)
  and 884 terminal pure memberships are unchanged; those are not
  probabilities, and the same counts need not mean the same actions.
- Eight focused tests and eight Lean arithmetic checks pass. The
  279,479 combined explicit operations include the two solvers;
  verifier total with the extra direct physical pass is 445,655.
  Lean does not prove either Python implementation or market behavior.

**Strongest objection:** one cash unit is discrete and relatively large
here, and only the dry final date carries it. Real liquidation fees,
capital salvage and owner preferences are unobserved, and early H3
bids are fixed. The result is a conditional finite comparison, not
a market threshold or survival claim. [Next: test smaller common
fees](../prompts/177-next-research-step.md).
