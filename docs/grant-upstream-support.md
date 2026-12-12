# CP203: Later buyer grants change waiting, not the tested early prices

**Result.** In this finite model, the prospective grant changes some
sellers' decisions to stay open, and whether a buyer actually purchases
at H5, without changing the unique pure H3 bidding profile at the three
tested probabilities. Both outer sellers bid 3. The middle seller (f2)
offers base service at weight 0 and offers extra work at weight 3, at
the same price. An offer is not an award: f2 is actually paid for extra
work with probability 1/3 at H3 under weight 3, and never at H5 on any
supported path. Final buyer payment probability rises from 0 to 1/2 to
1 for either weight. The model supplies those odds; they are not estimates.

## What was held equal

Use the [CP201 cash law](buyer-cash-carry.md) and [CP202 exact H5
support](buyer-budget-pure-support.md), including terminal settlement and
the H5 retirement fee of 1/6 on dry branches. All sellers have the same
respective action menus under both weights. The only objective change
is f2's credit for extra work actually paid at each high date. The L
service charge is 1, applied before a firm's wait or retirement score.
Wait preserves post-charge cash, expires the kit, and gets one capability
point if cash is at least 3. Retirement pays the owner 4/5 of the
remaining cash in score units; no fee is imposed at L. Default is not
retirement, and active wait can leave zero cash.

The historic H3 buyer account closes at 4 after the retail payment and
sweep. The counterfactual restricts own funds to the earlier accounting
stage, R = 4 minus actual wholesale payment, and locks 4−R. A separate
authorization G = 0 or 3 releases min(G,4−R) units for H5. Accordingly,
after a paid H3 price of 3, H5 has cash 1 or 4; after a paid price of 4,
cash 0 or 3; after no award, cash 4 in either branch. Buyer willingness
is the same CP202 rule: open iff B > 0, even when B=1 buys nothing.
The grant law is common knowledge before H3; its realization is revealed
after L and before H5. Both branches are retained even at p=0 or p=1.

## Exact finite results

| Grant probability | Lowest unilateral H3 loss, weight 0 | Lowest unilateral H3 loss, weight 3 | H5 paid, either weight | Fresh f5 paid, weight 0 / 3 |
| --- | ---: | ---: | ---: | ---: |
| 0 | 1/5 | 11/15 | 0 | 0 / 0 |
| 1/2 | 1/5 | 175/256 | 1/2 | 1/2 / 1/2 |
| 1 | 9/40 | 331/640 | 1 | 5/6 / 1 |

All 69 named H3 receipts, uniform named ties, 552 public L action
histories, 1,104 grant routes and 45 H3 profiles are retained. The six
arms have 414 L subgames and 270 H3 profile evaluations; all have
complete continuation coverage. In every arm, 8 receipts have one
pure L action profile, 45 have two and 16 have four. Despite those ties,
all pure L profiles at any one receipt give the same three moving
sellers' score vector, and each H3 profile has a single vector. Thus
the H3 profile that *can* be pure-supported is also the unique one
that remains supported under *every* continuation selection. The L
membership, not just its size, changes: from p=0 to 1/2, in 0 receipts
at weight 0 and 17 at weight 3; from 1/2 to 1, in 23 and 6. These
are history counts, not probabilities. Paying for an extra unit at
H3 need not keep its seller active through H5.

Backward induction compares eight L profiles first, one move at a
time, with (V_L=U_L+(3/4)[(1-p)V_{H5,0}+pV_{H5,3}]). At H3
the named lottery averages (U_{H3}+(3/4)V_L). Each source profile
keeps one whole vector across all eight deviations, and its
continuation is selected jointly across the named receipts. A
deviation leads to a different public H3 history, so a separate
compatible continuation can be chosen for each *distinct alternate
profile*. A componentwise splice of different source vectors would not
be a valid witness. The algorithm distinguishes possible from
universal support and refuses a global pure subgame-perfect result
if any off-path L game is empty. The exported marginal outcome spans
preserve attainable minima/maxima for each score vector, not a claim
that every combination of span endpoints is attainable. All named
terminal selectors remain recoverable from the pinned CP202 input.
Their multiplicities are not probabilities.

## Worked case and countercheck

At material receipt 1, f2 is the actual base-price-3 winner and has
cash 4 after H3. After the L charge the seller can retire for
((4/5)3=12/5). Hold the other sellers' L labels at retire. If f2
waits, the L capability score is 1, and its H5 continuation score is
8/5 with buyer cash 1 or 2 with buyer cash 4. Thus wait is worth
(11/5+3p/10). It loses at p=1/2 (47/20), matches retirement at
the local threshold 2/3, and wins at p=1 (5/2). The paid f2 base
seller waits on that receipt when funding is certain. The final
price-3 award then splits between f2 and f5 instead of f5 always
winning, so weighted across the three early awards f5 gets 5/6.
The local threshold is not a continuous whole-game closure.

At purpose receipt 8, f2 was paid for extra, spent one more unit, and
has only 2 after the L charge. At fixed rival retirement its waiting
score is (3/5+27p/80), at most 15/16, below the retirement score
8/5. It retires at all three probes, and fresh f5 receives the entire
final paid award when funded on the supported path. Purpose's H3 paid
extra and H5 nonpayment for extra are separate physical outcomes, not
inferences about why the seller bid.

[CP199](receipt-conditioned-funding.md) and [CP200](buyer-reserve-funding.md)
are distinct funding laws, not repeated samples or required equality
checks. Their supported H3 labels agree with these six arms. Off
support at p=1, with both outer sellers waiting, the material f2
counterfactual switches from base3 to extra4 without changing its
score (23/8 either way). CP200's reserve floor blocks any funded H5
after that price-4 payment, so in the corresponding separate control
extra4 loses 3/40. The grant law can restore ability to buy; it is
not the same mechanism as a buyer that permanently refuses.

## Evidence and limits

- **Machine-checked:** 8 Lean 4.19.0 declarations check budget
  routing, local rational arithmetic and census identities, plus the
  pointwise existence rule for independently selectable replies.
  Lean does not prove that the simulator faithfully represents a firm
  or establish the entire equilibrium calculation.
- **Exact finite computation:** two independent exact-rational paths
  compare full L supports and H3 payoff sets, and check outcomes on
  universally supported paths. The artifact records complete L scores,
  H3 comparisons, named weights and witnesses, and reloads CP202 with
  the original support digest. Replays use 4,256 inherited native calls
  and 1,214,821 counted operations; no new native settlement cases.
- **No new empirical evidence or novelty claim.** The strongest
  objection is that the grant and the B=1 willingness assumption are
  imposed, the objective reward is stipulated, and the disclosed
  finite horizon fixes the persistence of extra work. No mixed
  equilibria, population selection, survival, inference of motives,
  or verdict about Land follows. Only three whole-game grant
  probabilities are certified here.

Reproduce with the [archive](../studies/archives/competition-purpose-cp203-grant-upstream-support.zip),
and see the [next executable task](../prompts/203-next-research-step.md).
