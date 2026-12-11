# CP165: higher final demand can keep a seller in without changing its early bid

**Exact finite model, not an empirical demand estimate.** CP165
executes [the registered comparison](../prompts/164-next-research-step.md).
It keeps all four price corners from [CP164](early-late-quote-interaction.md)
and changes only the stipulated chance of final funded demand:
25%, 50%, or 75%. A firm decides whether to wait or retire on the
low date L **before** learning whether H5 is funded. The resulting
strategy must still contain feasible choices for both funded and
dry H5 and every off-path L and H3 choice. The physical wallet and
contract rules do not change with the probability.

H3 is the early funded tender. B is a base bid at 3; A is that same
bid including an extra input if actually paid; W is wait. The
first and second letters are f1 and f2. The two fresh entrants
each hold a preassigned quote of either 3 or 4 on their own dates.
The focal sellers score capacity, actual paid extra (weights 0
and 0 or 3), and actual owner payouts (weight λ=4/5 or 3).
Retained cash is not a payout. The dates are weighted 1, 3/4,
and 9/16. The L charge is 0 or 1. No credit is supplied.

## The early outcome is stable; the later choice is not

Across all 96 rows, the set of early bid profiles supported by
complete pure choices, and even the counts of compatible selections,
are unchanged across the three probabilities. At zero charge and
λ=3, f1's H3 bid-minus-wait score stays −1/12 when the H3 fresh
quote is 3 and +1 when it is 4, for both H5 quotes and both f2
objectives. Thus f1 still waits in the former and bids in the latter.
Counts are enumeration counts, not frequencies or market shares.

**Worked local switch (material objective).** Fix zero charge,
λ=4/5, H3 plan BA and the actual paid f2 ticket at H3. This is
a preserved counterfactual plan under the material objective,
not a new claim that material f2 chooses A. This paid-extra
branch leaves f2 with three cash and no kit at L. Retiring
then returns a score of 12/5. Waiting keeps one unit of
capacity. Its conditional final score is 8/5 if dry (retirement
payout) and 2 if funded and the fresh quote is 4 (a feasible kit
and price-3 delivery beat the fresh offer). Using L as the local
score origin, wait minus retire is −1/5 + 3p/10: at one-half
waiting loses by 1/20; at three-quarters it wins by 1/40.
Given those conditional scores the two options tie at p=2/3.
That is an algebraic equality for this named continuation,
not a whole-game result at an extra tested probability.
With the final fresh quote kept at 3, the same history instead
has a conditional score of 8/5 even when funded; waiting scores
11/5 and loses at all three probabilities. These comparisons
hold against either f1 action at L in this history.

At p=3/4 and the final quote 4, some funded deliveries have
the same material score with and without extra work. For
example, at H3=3 the same material BA paired score includes
f2=167/96 with final paid-extra mass either zero or 1/4.
Both choices are retained, not averaged as if equally likely.
The paid-f2 BA/WA receipt histories at charge zero and BB/WB
receipt histories at charge one show this local change with
the final premium; the early supported profiles do not move.

## A quarter-probability case in the purpose-weighted objective

At H3=3, charge zero and λ=4/5, fix BB and the actual paid f2
H3 ticket (weight 1/3 under the three-way early tie). Early base
delivery leaves f2 four cash, no kit and no paid H3 extra. At L,
retiring pays out four for score 16/5. Waiting keeps capacity 1
at L and leads to a dry final score of 12/5. If funded, the
held final quote of 3 ties f2's price-3 delivery, giving final
capacity 2 and a half chance of paid extra, total 7/2. If the
held quote is 4, f2's price-3 delivery wins alone, giving
capacity 2 and certain paid extra, total 5. At p=1/4 the
discounted waiting-minus-retiring margin changes from −31/160
to +7/80. Both arms prefer waiting at p=1/2. The H3 wallet
does not change when the final quote changes; the decision that changes is the low-date wait/retire choice,
not H3 bid or no bid.

For the purpose-weighted f2 at λ=4/5, the four-corner difference
in the late effects on its H3 extra-bid versus base-bid margin
has the following exact values:

| L charge | p=1/4 | p=1/2 | p=3/4 |
|---|---:|---:|---:|
| 0 | +23/640 | +3/128 | +9/256 |
| 1 | −3/64 | −3/32 | −9/64 |

Each cell is (late-quote effect when the early quote is 4)
minus (late-quote effect when the early quote is 3), not a
direct extra-work probability. All 72 registered interaction
intervals collapse to points. Changing demand shifts margins
and some continuation actions even though the same early
profiles remain supported. There is no assumption that these
margins vary linearly between tested values.

## Reproduction and limits

Full native CP164, CP163, CP162 and CP161 replay pins all
chronological sources. The four physical banks contain 672 H5
cells across 42 early histories counted separately by quote
corner. CP165 makes no new scenario bookings. A second,
standalone wallet and strategy implementation checks unchanged
physical and settlement digests, the exact CP164 half anchor,
paired scores, multiplicities and dated outcome digests.
The model preserves named payments, actual paid extras, refunds,
owner distributions and dry no-order cases separately. No
registered case lacks a pure H5 child, rejects all L replies for
a selection, or has empty H3 support. The local scenario
coverage and dated decomposition are in the archive trace.

Lean checks stated rational score identities and integer sign
comparisons, not demand, enumeration or equilibrium validity.
The main objection remains that neither fresh entrant optimizes,
funding odds and motives are not measured, and the sample is a
three-date finite model without credit. This is not a causal or
empirical finding, a long-run exit result, or a verdict on Land.

[Prospective registration](../configs/h5-funding-probability.json) ·
[reproduction package](../studies/archives/competition-purpose-cp165-h5-funding-probability.zip) ·
[next research step](../prompts/165-next-research-step.md)
