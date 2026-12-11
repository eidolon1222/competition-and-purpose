# CP158: the second seller bids rather than waiting

**Exact finite model, 11 December 2026.** Across the 60 registered
comparisons, the second entrant's H3 floor/base offer scores higher
than waiting under every admissible pairing of pure continuations.
The smallest score difference is **7/12**, the largest **55/48**.
This tests one deviation under fixed rival actions, not whether the
three original bids are an equilibrium.

## What changes at H3

[CP157](three-paid-tickets.md) held all three H3 offers fixed. For this
[prospective comparison](../configs/h3-bid-or-wait.json), use only its
base-declaration history: H1 actually paid f1, H2 paid f2. At H3 f2 has
3 cash and the last usable kit date. Either it offers the floor using
that kit for base work, or it waits without buying a kit, bidding or
withdrawing. The older incumbent's withdrawal and f1/f3 floor/base
bids are held. Neither arm borrows. The same actions are affordable
under both tested objectives.

| f2 at H3 | Actual eligible paid recipients | H3 selection law |
| --- | --- | --- |
| Floor/base | f1, f2, f3 | Each 1/3 |
| Wait | f1, f3 | Each 1/2; f2 zero |

All are paid base-service tickets. A new roster is booked, not obtained
by dropping f2 and leaving 1/3 on the other bids. When either f1 or f3 is
paid, the focal balances through H3 and the full two-seller L/H5 action,
payoff and named-ticket banks match across the two H3 actions. This
matching property is checked, not assumed. f2 does not buy a kit or
pay an input cost merely to submit the floor with its existing kit.
It pays the base input cost only if selected and delivering. Its own
H3 receipt is available only in the bidding profile.

## What counts as a continuation

Both sellers choose wait or attempt retirement on L before observing
whether the H5 order is funded. The ordinary L charge of one and the
zero-charge control leave the same original age/cap rules and one-unit
H5 upkeep. Both the funded and dry H5 branches are rebuilt at every
public L action pair. Funded H5 retains the fresh f5 floor and actual
award lottery; a selected failure refunds without reassignment.

For each named H3 receipt and objective/parameter combination, enumerate
all pure joint H5 best responses in each state, including off-path
states. Compare each L deviation against the same complete selection.
Keep ties and cases with several supported L pairs. Conditional choices
are combined with the actual H3 receipt weights. The two H3 action
profiles are observable, so a complete public strategy can assign
different valid continuations even where the physical banks match. We
compare the two score supports without assuming common selection or
assigning probabilities to strategies. Four cells have more than one
possible exact score difference (zero L charge, `p=1/2`, `λ=2/13` or
`1/5`, both objective arms); all their differences remain positive.

Score records closing financed capacity, plus the seller's own value
of paid extra work, plus `λ` times actual owner distributions. H3
discounts L by 3/4 and H5 by 9/16. The experiment varies L charges 0/1,
funding probability `p` of 0, 1/2 or 1, payout weight `λ` of 0, 2/13,
1/5, 3/13 or 4/5, and f2's paid-extra weight of 0 or 3 (f1 stays at 0).
The reported margins are exact over those probes, not a continuum bound.

## Worked case and adverse controls

At zero L charge, `p=1/2`, and `λ=4/5`, the shared f1- and f3-paid
histories each score **6/5** for f2: it retires at L, receiving 2
undiscounted, which contributes `(3/4)(4/5)·2` at H3. If f2 bids
and is paid itself, its corresponding score is **17/5** with the
material objective and **1091/320** with costly purpose. Including
the one-third chance of that receipt gives:

| f2 objective | Bid score | Wait score | Bid minus wait | H5 paid extra, bid vs wait |
| --- | ---: | ---: | ---: | --- |
| Material | 29/15 | 6/5 | 11/15 | 0 vs 0 |
| Purpose, weight 3 | 1859/960 | 6/5 | 707/960 | 1/12 vs 0 |

In the purpose arm, the paid extra still needs f2's one-third H3
receipt, one-half H5 funding, and one-half H5 selection. The two
profiles have 2,048 and 64 compatible continuations respectively in
each worked objective arm; neither number contributes to that probability.
Owner distributions need not move in the same direction as score: in
the purpose arm they are `(4/3,1/2)` at (L,H5) under bidding and
`(2,0)` under waiting, before discounting. In the material arm they
are `(8/3,0)` versus `(2,0)`. Paid extra is not a direct observation
of motive: other tested material cells retain tied paths with an extra.

The minimum gap, **7/12**, occurs at unit L charge, zero funding and
zero payout weight in both arms. With no future paid work, obtaining
f2's own H3 receipt can still raise financed capacity. Under the same
charge and payout weight with certain H5 funding, the purpose-arm gap
is **55/48**, with paid-extra probability 1/6. Neither control requires
a positive weight on owner distributions.

**Strongest objection.** f2's existing kit makes the losing offer
unusually cheap. f1 has to buy its kit before competing, even if it
loses. The equal shared-receipt banks may no longer hold for f1's
deviation. This comparison tests neither f1/f3 changes nor f2's full
H3 action menu, other stages, mixed strategies, actual demand, welfare,
motives or indefinite survival.

## Verification

The exact CP157 report and all 48 original base-declaration cells
replay. Across the two H3 actions there are 5 rebuilt H3 receipts,
40 L profiles, 80 H5 cells, 397 action pairs, 509 award/no-order
tickets and 56 selected refunds. There are 1,230 new booked calls
and 97,659 explicitly evaluated conditional pure H5 assignments.
Receipt-wise products retain complete selectors; their potentially
larger Cartesian counts are not sampled or used as weights. Exact
score differences include every pair of values in the computed supports.

An independent direct-wallet oracle shares no production code and
matches the normalized whole H5 bank and all 60 score/extra support
rows byte for byte after canonicalization. Seven focused Python
regressions check provenance, roster renormalization and adverse cases.
Eight Lean 4.19.0 declarations check roster mass, the common shared-value
algebra, the selection bound and worked arithmetic; Lean does not
certify the Python market or the finite-grid enumeration.

Run `python3 studies/verify.py manifest`, the two Python archive shards,
then `python3 formal/verify.py` and `python3 studies/verify.py lean`.
See [the next comparison](../prompts/158-next-research-step.md).
