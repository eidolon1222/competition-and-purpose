# CP182: The third seller can wait, but still bids

**Exact finite-model result.** The third early seller now chooses
whether to buy a kit and bid or stay active without bidding. It
strictly prefers to bid under either offer by the second seller in all
12 registered comparisons. The material second seller chooses base
and the purpose-oriented second seller chooses the paid extra. These are
the only supported pure early profiles for their respective
objectives. The choice does not depend on which complete supported pure
continuation is selected.

## The new action and what actually gets paid

[CP181](continuous-early-ranking.md) keeps both rival H3 bids fixed
and proves a conditional ranking across the full fee/funding square.
This run reopens the third seller f3's bid at three exact fee/funding
pairs, two charges and two f2 purpose weights. The two early choices
are simultaneous and the winner is not known at that point. The
first seller still buys a kit and bids 3. F2 still offers either
base work or a paid extra at the same price 3; the rival can observe
the realized offer/payee history before L but not the demand draw.

The native ledger admits f3 as an active founder with cash 3 under
both choices. Waiting buys no kit, earns no wholesale receipt and
leaves cash 2 after the actual service charge of 1, with no kit or
capacity. A waiting f3 cannot win H3. A bid by f3 makes three actual
named paid tickets, each at weight 1/3; if it waits, only f1 and f2
can win, each at weight 1/2. F3 can still wait or retire at L after
entering. At H5 all funded legal offers and dry wait/retire actions
remain available to the appropriate funded or active sellers,
including the separately funded f5. No charge, refund or input cost
is waived, and no new credit is supplied. The [registration](../configs/third-seller-early-choice.json)
retains the CP181 horizon, discount and score terms.

## Full response and physical coverage

One continuation specifies choices after all ten public offer/payee
histories. Each uses all eight possible L profiles, the funded and
dry H5 action menu after each, and a supported L choice. To choose
an early profile both actual early movers must weakly prefer it
against their own deviation under one such complete plan. L
deviations use the actual terminal subgame after the deviating
action. The two objectives get the same feasible menus and information.

The prior bid bank was checked against CP179's L support and counts,
CP180's eight exact matching pre-award contrasts and CP181's held
signs. For the all-new wait bank, an independent direct wallet
enumerated 33,120 funded action profiles and 49,680 named settlement
tickets, including 24,216 refund occurrences. These occurrences are
not forecast rates. Naively running both native ledger versions for
every funded ticket and both dry fee endpoints would take 101,080
calls. Instead, within each fixed L case, the seat's physical
settlement depends on its own kit and retirement choice, plus the
actual paid price and extra input only if it receives payment.
The buyer's settlement has a separate quote and receipt class.
We enumerate every named award, book the first deterministic native
witness containing each still-unseen class (1,120 witnesses), and
compose the full ticket bank using those audited seat and buyer
components. Every reconstructed funded case digest matches the
independently enumerated bank. This is coverage of all component
classes; it does not claim that every full ticket was rebooked
natively. All 396 dry tickets are natively rebooked at fee 0 and
fee 1; integer remaining cash after service implies exact capped
fees at 1/6, which also match the independent wallet.

There are two funded wait cases where three distinct payoff vectors
survive at the same off-path all-wait L node (each offer, f1 paid,
charge 0). All three are retained as alternatives when enumerating
complete continuations. They do not change which L profile is
supported in that public history.
The full upstream preflight and solver retain all terminal labels,
compatible earlier profiles, exact multiplicities and witnesses.
Off-path multiplicities are never used as lottery weights.

## Worked case: why the optional wait does not become an early choice

For a 1/6 fee, 75% later funding and zero intermediate charge,
the scores for f3 at H3 under bid are 8/5, 8/5 and 19/5 conditional
on the three actual winners. Under wait, the scores are 6/5 on
both live named winner histories. This is true under both
f2 offers and objectives. Before the award, these are **7/3** versus
**6/5**; f3 gains **17/15** from bidding. The first number includes
the actual chance to win its own contract. It does not award credit
to f3 for the contracts won by its rivals.

In the same case, if f3 bids, the material f2 prefers base by
**1/5**, and the purpose f2 prefers extra by **1097/1280**. If f3
waits, the respective gains would be **3/10** and **3291/2560**:
the conditional paid-f2 score differences are unchanged here,
but the award weight goes from one-third to one-half. That stronger
counterfactual does not describe the supported early profiles.
Across the registered cells f3's advantage is 17/15, except at
zero fee and zero charge with 75% funding, where it is 547/480.

## Validation and limits

Both independent computations and the native/quotient replay agree
on all 12 strategy records, terminal reply label sets and exact
early margins. The native run uses 3,960 calls; the combined
analysis uses 1,966,454 counted operations before the 2m cap.
Eight focused Python checks and eight Lean 4.19.0 declarations
verify specific receipts, expectations and budget arithmetic.
The whole game is not formally verified in Lean. See
[validation](validation.md#cp182-the-third-sellers-early-choice).

**Strongest objection.** F1 still cannot change its H3 bid; f3 has
only the two registered plans, and later payoffs and information
are assumed. This is a pure fixed-horizon result at three exact
parameter pairs, not a result for the full square with endogenous
f3, observed markets, causal calibration, long-run survival, or
Land's broader argument.
[Next: look for an unobserved change in the third seller's choice](../prompts/182-next-research-step.md).
