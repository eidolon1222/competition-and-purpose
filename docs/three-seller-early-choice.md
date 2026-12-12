# CP184: the first seller can wait, but bids at all registered probes

**Result (exact computation in a finite model).** Opening the first seller's
early choice did not change who bids at the three registered fee/funding
pairs. Both outer sellers strictly prefer bidding to active waiting,
conditional on every other early action and every compatible pure
continuation. The middle seller still chooses base for the material
objective and costly extra for the purpose objective. The comparison
covers both intermediate charges and both objectives, 12 rows in total.
This does not extend [CP183](continuous-joint-early-support.md)'s full
square to the enlarged game.

## What changed

Previously the first seller had to buy a kit and make the price-3 base
offer. It can now instead stay active without either purchase or bid. The
middle seller retains its two price-3 offers and the third keeps its
existing bid/wait choice. All three choose before they know who gets the
first order. The actual award probabilities follow the named bidders:
three at one third each, two at one half each, or one with certainty if
both rivals wait. That last seller is always the middle seller, which
has its inherited kit. Losing bidders do not pay for production; the kit
is purchased before award. Only completed paid extra work receives the
purpose term. No credit, price, buyer-rule, later menu, discount, or
retirement-rule change is introduced.

An active-waiting first seller opens with two units, pays one unit of
service at H3, and keeps one unit with no kit or capacity. It remains in
the later game. At L it pays the same matched charge and can retire or
wait. A failure to buy a kit or bid is not booked as withdrawal. The two
H5 funding branches remain in every complete selector, including
the branch with probability zero. The first seller and third seller
keep material objectives; the final entrant's objective is unchanged.

## Worked case and sensitivity

At later funding probability 3/4, exit fee 1/6 and intermediate charge 0,
consider the middle seller offering extra and the third bidding. If the
first seller bids, its three named-payee scores are 16/5, 0 and 0, so its
expected score is 16/15. If it waits, under the two remaining payees its
score is 3/5 in either case. Bidding gains **7/15**, even though the kit and service leave it
with zero cash whenever it loses the early award. This is a discounted model score, not realized bank cash.

| Other early choice | First seller: bid minus active wait, charge 0 | Charge 1 |
| --- | ---: | ---: |
| Third seller bids | 7/15 | 13/15 |
| Third seller waits | 1 | 13/10 |

These values are the same at the three registered probes for either
middle-seller offer, not estimates of an interval between the probes.
Across all tested menus, the third seller's smallest bid gain was 17/15.
The middle seller's smallest material advantage for base was 7/40 and
smallest purpose advantage for extra was 331/640. Unchanged early support
does not mean the stakes are unchanged. In the worked fee/funding and
charge setting, the middle seller's extra advantage rises from 1097/1280
with both rivals bidding to 3291/1280 with both waiting. Here the
extra-versus-base difference occurs only when it gets paid, and the
conditional score change is the same: its H3 winning chance rises from
one third to one.

## Audit and strongest limitation

- The no-score feasibility pass and the independent wallet work verified
  all eight profiles and 16 distinct public offer/payee histories.
  Six are new and ten are inherited unchanged. There are 96 new and
  160 held H3-to-L action/charge prefixes. The new settled-support census
  is 51,720 funded joint action profiles and 73,512 named receipt tickets,
  of which 35,784 are failed awards. Those are occurrences, not rates.
  There are 648 new dry tickets at each fee anchor.
- The raw native method would need 149,818 original/amended calls.
  Instead, 1,712 genuine first-cover witnesses audit every one of the
  1,680 per-seat and 736 buyer component classes in the 96 original
  cases. Schedule sharing uses identical action menus with attached
  payloads only. Full ticket work is shared **after** equality of full
  observed seat and buyer component dictionaries. The independent
  wallet separately verifies all new case digests by reusing 42 exact
  H5 opening banks. It does not merge different earlier L payouts.
  The new native run used 6,218 calls, with 53,427 distinct funded
  tickets scored and exact named sequence digests expanded to 73,512.
  For example, identical early quote 3 does not equate paid base and
  extra: the middle seller's closing H3 cash is 4 versus 3.
- Both exact strategy passes agree on all 192 local history witnesses and
  multiplicities, 96 early profile selectors and 288 directed gain ranges.
  Every unilateral H3 alternative uses the same complete plan over all
  public payee histories. There were no empty tested intermediate
  correspondences and exactly one score-distinct early join per probe;
  its material mask is 1 and purpose mask 4. In four endpoint histories,
  three distinct funded vector options evaluate to one numeric L group
  at zero funding. Both methods preserve their label multiplicity;
  the native receipt also preserves every vector index. Label counts
  are not probabilities. Replay recovers all 12 held CP182 rows and eight
  CP183 held boundary controls before interpreting the new result.
- Registered replay counted 860,990 native ledger/composition,
  500,450 separate wallet, and 17,020 + 15,022 strategy operations.
  Including the independent raw feasibility survey's 442,008
  counted checks gives 1,835,490 under the 2m cap. The separate
  native census command reproduces the same preflight already counted
  in the native run; routine verification reruns are replayed, not extra
  scientific samples. The [archive](../studies/archives/competition-purpose-cp184-three-seller-early-choice.zip)
  contains original case evidence, all four replay outputs, nine focused
  tests and eight audited Lean 4.19.0 declarations. Lean verifies selected
  exact arithmetic and counts, not the solver or the whole game.

**Strongest remaining objection:** the first seller's strict margin
could narrow or become selection-dependent at an untested interior
fee/funding point. Opening this one early action does not model new
prices, credit, early withdrawal, longer horizons, or mixed selection.
The result is not empirical evidence about markets, survival, or the
truth of Land's broader thesis.

[Next experiment: cover the full square with all three sellers choosing](../prompts/184-next-research-step.md).
