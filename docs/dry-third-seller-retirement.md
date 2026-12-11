# CP176: A later exit option can keep the cheaper bidder in the market

**Exact finite result.** Allowing the third earlier seller (f3) to
retire after learning there is no final order moves its earlier
waiting cutoff from **41/45 to 2/3** if f3 was actually paid at H3
and the low-date charge is zero. At three-quarters funding, the old
model supports its earlier retirement and the new one supports
waiting. The first two sellers' supported low-date choices and
their five prior cutoff occurrences do not change.

## Matched change

[CP175](earlier-third-seller-exit.md) gave f3 a low-date wait/retire
choice, but made it stay active if it waited and H5 was dry.
The [new registration](../configs/dry-third-seller-retirement.json)
adds one action: **an active f3 that waited can now retire on a dry
H5**. H5 funded rules and feasible bids remain unchanged, as do
all H3 bids, actual payee cases, earlier low-date actions and the
fresh f5 seller's response. F3 still cannot observe demand before
choosing at L. Inactive firms cannot receive another retirement
payment. The dated charge is paid before any remaining cash is sent
to the owner; zero-dollar exit differs from default on the charge.

The objective values a unit of actual owner payout at 4/5 and a unit
of ending firm cash at 1/4. The coefficients are assumptions, not
estimated behavior. This distinction matters because a dry date
can change the form of assets without creating a sale, kit or
new production.

## Worked case: an option that changes an earlier choice

Take BA, f3 as the actual H3 payee, zero L charge, both focal
sellers choosing to retire at L, and funding probability p = 3/4.
F3 retires at L with 3 cash, worth **12/5**. If it waits instead it
earns 1 current capacity unit. In CP175 a dry H5 left 2 cash at the
firm (score 1/2). In CP176 it can receive the same 2 cash as an
owner payout (score **8/5**). On funded H5 the same two-way tie at
price 3 gives f3 a terminal score of 2. With the existing 3/4
discount:

```text
CP175 wait score = 11/8 + (9/8)p
CP176 wait score = 11/5 + (3/10)p
CP176 wait minus early retirement = -1/5 + (3/10)p
```

At p = 3/4, the waiting score rises from **71/32 to 97/40** and
goes from losing by **29/160** to winning by **1/40**. Conditional
on a funded order, f3 and f5 now split it at price 3 and the buyer
keeps 1. In the early exit comparison f5 wins alone at 4 and the
buyer keeps 0. Unconditionally, the new policy pays each seller
with probability 3/8 with no order 1/4 of the time. This is a
changed strategy, not an altered funded auction rule.

The earlier date with charge 1 is a negative control: the f3
waiting score at p = 3/4 is **273/320** versus **8/5** for early
retirement, and its waiting margin remains **-53/80** even at
certain funding in the same focal branch. When f1 or f2 was paid
instead, the new action creates no positive f3 payout. For
example, after the unit L charge an unpaid f3 can retire at L for
zero, or wait with an empty wallet; its dry H5 then defaults on
the charge even if it tries to retire. A score tie does not mean
the financial statuses are interchangeable.

## Verification, scope and strongest objection

- All 192 H5 cases and 96 L prefixes match an independent direct
  replay, including 31,776 action profiles and 43,584 named
  tickets. The 48 changed dry cases add 192 no-order tickets.
  Those new tickets include 60 defaults, 60 positive paid exits
  and 72 zero-dollar exits, not estimated frequencies. All funded
  digests and the 20,712 possible refund tickets are unchanged.
- 874 native ledger calls rebook both dry actions in the affected
  cases and all setup, with full original/amended parity at
  charge 1 and the original-charge prefix as the comparison at
  charge 0. Same-case dry settlement checks bind the other three
  sellers' balances, owner transfers and charges exactly.
- Both exact solvers agree on all 24 paired pure-continuation laws,
  all 159 paired funding probes, and every intervening sign
  interval. There is no missing final pure continuation and no
  empty L support. All laws have one distinct joint affine
  selector group. There are 1,721,266,304 complete labeled
  selectors across the treatment arms, not probabilities. Only
  the four copies of the paid-f3, zero-charge boundary move.
- Eight Lean declarations prove specified rational/integer
  arithmetic, not either solver, the correspondence as a general
  theorem, or anything empirical. Native plus direct explicit
  work is 115,690 operations; with the additional standalone
  physical replay it is 191,818. Eight focused regressions check
  state, cap, comparison and corruption controls.

**Strongest objection:** costless dry liquidation favors waiting
when the owner values withdrawn cash more than idle firm cash.
There is no liquidation cost, uncertainty over settlement, or
later return on capital. H3 is still fixed. This is conditional
finite evidence, not a population, survival, field, or broad
competitive-selection claim. The
[next test](../prompts/176-next-research-step.md) isolates a common
dry-date exit cost, including rival responses.
