# CP173: What it takes to let the third seller bid at H5

**Design result, not an equilibrium result.** Giving the earlier third
seller its full feasible menu on the final funded date exceeds the
prospective replay budget even after exact reuse of a held baseline and
of duplicate physical histories. Two independent censuses agree.
No expanded H5 ledger was executed and no payoff was computed.
This keeps an untested competitive response from turning into a result.

## Fixed comparison and stopping rule

[CP172](named-payee-wallets.md) kept f3 physically present but passive.
The [CP173 registration](../configs/fourth-funded-offer-census.json)
keeps both BB/BA offers, all three actual early recipients, both low
charges, both focal objectives and all four off-path wait/retire
profiles. Only funded H5 expands f3 from passive wait to the same
feasible menu as every other seller with the same wallet and kit.
Its earlier decision and dry H5 behavior stay passive. Fresh f5 is
still a separate entrant. No new credit or money is introduced.

| Accounting scope | New logical settlement tickets | Dual ledger calls, including setup |
| --- | ---: | ---: |
| Full expansion less 7,500 pinned baseline tickets | 28,392 | 56,890 |
| Also reuse identical unpaid-promise BB/BA cases | 16,776 | 33,658 |
| Registered limit | | 18,000 |

Across all 96 dry/funded cells, the full expansion has 25,692 joint
profiles and 35,892 named settlement tickets. The second row aliases
only the 32 BB/BA counterpart cells where f1 or f3, not f2, actually
received H3 payment. The only H3 record change in those counterparts
is f2's unaccepted extra-work offer. Names, all state, money transfers,
and terminal input are checked equal before reuse. The results still
count each logical occurrence separately. The 106 actual setup calls
verify inherited prefix states and the original/amended charge rule.

**Worked case.** On BB, f3 paid, zero L charge, both earlier sellers
waiting and funded H5, the menu lengths are 2, 7, 15 and 15 for
f1/f2/f3/f5. Holding f3 to wait gives 210 profiles and 258 named
tickets; expanding it creates 3,150 profiles and 4,878 tickets.
A profile may lead to several possible named recipients or one
no-award ticket. The counts are not probabilities or observed trades.

## A lower-cost next design, not yet an executed comparison

For each of the 13,260 unique new occurrences where f3 does not get
selected, removing its offer leaves the same named selected seller,
or leaves no award. The counterpart exists in the old three-seat
bank with the same other actions. This is a check of roster inclusion
and fixed award price, not yet an independent replay of the full
settlement after f3's extra actions. In 2,568 occurrences the tie
width changes and the old probability cannot be copied. For example,
if f1/f5 previously tied, adding f3 at their price changes a selected
f1 ticket's mass from 1/2 to 1/3.

A prospective split can keep a literal replay for each of the 3,516
unique f3-selected occurrences (including its 1,758 selected failures)
and reconstruct the others from the existing named ticket, new mass,
and a separate f3 wallet update. That budgets 7,138 dual calls with
setup, or 7,634 if one native matched witness is taken from each of
248 audit classes. The audit classes separate physical f3 actions,
selected actor or no award, tie participation, and failure, separately
within each physical case. Neither figure proves the reconstruction,
operation budget, or CI runtime. If any other actor or buyer balance
changes beyond the stated independence, the proposed reuse must fail.
See the [executable next step](../prompts/173-next-research-step.md).

## Verified scope

Seven focused Python checks compare every menu, raw and aliased
counts, the binding funded case, no-order and tie-mass guards, and the
fail-closed flag. Eight Lean 4.19.0 declarations check small minimum,
tie and counting properties, not the auction implementation or an
empirical claim. This is computational planning for a matched game:
there is no pure or mixed equilibrium finding, no claim about
survival, and no market evidence. See [validation](validation.md#cp173-fourth-seller-funded-offer-census).
