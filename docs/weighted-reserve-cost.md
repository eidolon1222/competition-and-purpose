# CP269: Single-label surcharges change choices, not the reserve gap

[CP268](active-reserve-switching.md) found that one transfer
indicator saves one active slot but not one label of advance
stock. Does the smaller simultaneous plan cost more to stock
when labels no longer all have the same weight?

**Design.** Keep identical demands, roster and cap ranges. Test
no disclosure, observing whether `[1,3,5,6]` moves, and the control
that observes whether `[1,4,4,6]` moves. Use unit reserve weights,
then raise exactly one label's weight by one or two, once for
each of 24 labels per premium. A label in both eligible plans
is stocked and charged once. Count toggles separately from cost.
Keep every cap-feasible plan, not just each report's own
size minimum.

Compare two fixed plans: one under the same active cap, which
may not exist, and one with no active cap. To find even the
unrestricted weighted optimum, it suffices to search through
the smallest fixed count plus two: some minimum-count plan
costs at most that much, and any larger plan costs more because
each label weighs at least one.

## Result: no tested weighted reserve premium

The cheapest contingent reserve equals the unrestricted
weighted fixed cost in **all 1,666 feasible cells**. None of the
tested price vectors makes a larger reserve cheaper or adds a
larger reserve to the cost ties. The fixed plan under the *same*
lower active cap remains infeasible in all 196 cells in which
the bit-2 disclosure saves a slot (four paired families times
49 weight arms). Matching the weighted stock cost does not
make that fixed plan usable at the smaller active cap.

**Worked example.** In the common paired case with active cap
15, adding two cost units to `[1,3,3,8]` keeps the minimum
weighted reserve at 16 but cuts the best two-toggle policy ties
from four to two. The first pair changes from (1768031, 5960287)
to (1768543, 5960799) in the fixed menu encoding; the reserve
now includes `[1,3,4,7]` in place of `[1,3,3,8]`. In contrast,
raising the weight of `[3,3,4,5]` by two raises both minima
from 16 to 18, leaving the four best policy pairs tied. These
are cost units, not extra stocked labels.

Restricting each signal to its own minimum active size
still misstates the frontier in 784 cells: it loses 1,504
true frontier ties counted by cell. In every such cell the
missing option is to avoid switching by allowing a larger,
cap-feasible active plan. The restriction does not raise the
minimum weighted reserve cost in these tested cases. The
exact-D control stays at one four-label plan and zero toggles;
a surcharge on a used label changes cost, not behavior.

## Validation and limits

Both methods agree on 64 cap scopes and 49 weight arms, including
1,470 infeasible cells, 43 bounded roster inputs and 172,774
ordered pair evaluations counted across weight arms. The code
matches all unit-weight pair point counts and tie digests to
CP268 and compares the full weighted census independently.
The archive stores per-scope census commitments and complete
nondominated points with tie counts and worked witnesses.
Sixteen focused Python tests and eight Lean 4.19.0 declarations
passed. Lean proves the fixed cost lower bound for any stocked reserve
under any monotone valuation and a one-label arithmetic
comparison. It does not prove that the searched cap can achieve
the lower bound for all valuations. Equality is a finite result.

The strongest limitation is changing only one label at a time
by a small synthetic premium. Joint or different prices can
favor reserve sets that the current objective never selects.
There are no measured prices, strategic reports, delays,
utility estimates, or empirical claims about Land's thesis.

Reproduce with `python3 studies/verify.py manifest`,
`python3 studies/verify.py python --archive-shard latest`, and
`python3 studies/verify.py lean`. See [registration](../configs/weighted-reserve-cost.json),
[replay archive](../studies/archives/competition-purpose-cp269-weighted-reserve-cost.zip)
and [continuation](../prompts/269-next-research-step.md).
