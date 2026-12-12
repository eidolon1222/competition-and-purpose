# CP195: The full exit-fee range when later funding is zero

This post-release study executes the [CP194 continuation](../prompts/194-next-research-step.md).
It fixes later funding at zero and varies the dry H5 exit fee over
the entire closed interval from 0 to 1. It asks whether fee thresholds
missed by the prior probes can change the supported L wait/retire
decision or the earlier competitive price.

## Exact finite-model result over a continuous fee interval

There are exactly two interior cuts, **11/16 and 13/16**, both at
H5. They change terminal retirement labels but do **not** change
any of the 138 supported L masks or values. The H3 expected values
and all unilateral gains are also constant across the whole fee
interval, including the cut points. Each of the four service
charge/objective arms has one strict supported early profile:
all three bid at 3, with f2 offering base under the material objective
and extra under the purpose objective. The award is 1/3 for each
named bidder; a paid H3 extra does not require later funding.
The smallest loss from any unilateral change at a supported H3
profile is **1/5**. Each of the 176 excluded arm/profile candidates
has a fixed profitable deviation that remains profitable across
the entire interval.

| H5 fee face | Changing dry classes across the cut | Affected named prefixes | Pure H5 labels at the face, summed over all classes |
| --- | ---: | ---: | ---: |
| 11/16 | 45 | 375 | 327 |
| 13/16 | 15 | 92 | 251 |

The two affected sets overlap: there are 54 distinct affected
classes and 441 named prefixes in their union. At other fees the
aggregate dry support is 221 labels. Label counts are not frequencies
or probabilities. At the two faces, exact equality adds the
otherwise changing labels instead of deleting either side.

## Why the disturbance stops before early prices

There is no production at H5 in this study. Each earlier seller who
survives L with cash left has the option to retire immediately at L
and collect four-fifths of its remaining cash. Waiting is most valuable
when the later fee is zero. For the realized positive residual cash
levels 1, 2, 3 and 4, those upper bounds on the L waiting score are
0, 3/5, 11/5 and 14/5, respectively. All are strictly below the
corresponding L retirement scores 4/5, 8/5, 12/5 and 16/5. With
no positive residual, both L labels yield zero. Cash and retirement are
separable in this dry-only comparison: the exact comparisons showed
the same own-action physical terms across all rivals' decisions.
No choice among equivalent tied labels can alter an earlier seller's
payoff here.

**Worked example.** F3 wins at 3, the L charge is one, and all sellers
were to wait at L. F3 would enter H5 with two units and pay one for
service. Waiting then scores 1/4; retiring scores 4/5 of the cash after subtracting the fee from that
unit, which ties at 11/16 and drops below waiting after
it. At the L decision, however, immediate retirement scores 8/5.
Changing the fee from 0 to 11/16 moves its L wait-minus-retire gap
from −1 to −113/80. Both margins favor retiring; the changed H5
action is on a continuation this seller would not choose. The 13/16
face arises from the analogous H5 tradeoff with four opening cash
units: 4/5 times the remainder after subtracting the fee from three,
versus a waiting score of 7/4.
This is not a claim that exit fees never matter, or that f5's H5
payout stays constant.

## How continuous coverage was established

- [Registration](../configs/continuous-dry-fee-edge.json) keeps all
  95 physical classes, 1,104 actual L prefixes and 69 named H3
  receipts (including the unique no-award receipt). Both charges
  and objectives use the full 45-profile early menu. The 686
  funded H5 class/objective labels from CP192 stay pinned for
  off-path audit but carry zero probability; they are not discarded
  from the registered feasible continuation source.
- The physical fee law gives affine dry valuations for each
  own-action receipt on [0,1]: after one paid service charge a
  retiring firm's nonnegative whole-unit remainder is either zero
  or at least one, so clipping applies exactly as recorded at the
  endpoints. The canonical solver reads the old ledger endpoints;
  the independent solver reconstructs the literal wallet and finds
  roots by exact rational secants. They agree on all roots and
  on every coordinated named H5 support, L score and early gain
  at four closed faces and one exact representative of each of the
  three certified open bands. A representative alone would not
  rule out other changes; the affine form and absence of additional
  roots do. H3-origin values discount each later stage once and
  average only over the actual H3 lottery.
- Matched 285 CP192 dry class controls, 276 CP193 receipt/charge
  controls at the dry endpoint, all four CP194 dry endpoint arms,
  and 32 restricted CP187 dry point rows (768 exact paired
  gains at 13 distinct fees). One canonical replay uses 1,690,830
  counted operations and 13,159 native calls, all inherited from
  CP191 regeneration; no new native bookings.
- **Machine-checked:** eight Lean statements establish local
  fee, positivity and rational score arithmetic and the prospective
  cap. The exact finite-state comparison, not those local lemmas,
  verifies the whole registered dry-fee line. **Empirical evidence:**
  none added. No statement about positive funding, additional prices,
  mixed equilibrium or long-run survival follows.

**Strongest objection.** Zero funding removes the reason to wait for
future production. The result isolates a mechanism under that condition;
it does not justify applying the same retirement dominance to a partially
funded market. The next comparison holds the fee fixed and varies the
probability of later funding instead.

## Reproduce

From the repository root in an authorized cloud checkout:

~~~bash
ROOT=$PWD
WORK=$(mktemp -d)
unzip -q studies/archives/competition-purpose-cp195-continuous-dry-fee-edge.zip -d "$WORK"
cd "$WORK"
PYTHONDONTWRITEBYTECODE=1 python3 review195.py "$ROOT" --model model.actual > report.actual
cmp REPORT-195.json report.actual
cmp MODEL-195.json model.actual
PYTHONDONTWRITEBYTECODE=1 python3 -m unittest -v test_dry_fee_edge195
cd "$ROOT"
python3 studies/verify.py manifest
python3 studies/verify.py python --archive-shard recent
python3 studies/verify.py lean
~~~

See [validation](validation.md) and [the next task](../prompts/195-next-research-step.md).
