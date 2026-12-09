# CP107: When working capital restores purpose without greater wealth

**Question.** Does a one-unit delivery advance change which sellers
can deliver an add-on on the pilot and a paid renewal and still end
with at least as much cash as the material rival, holding opening
wealth fixed? This is a finite test of compatibility with competition,
not a proof about Nick Land's historical argument.

## Exact results

All 80 rows compare the same 36 sealed recipes, including every tied
unilateral best reply. In both cells each seller starts with four
units of cash, not five. Every path uses the same eight weighted tapes,
buyer budgets and offer price (five for the first order, four for an
enabled second order). Only the record error and allowed advance
change in this comparison. With an enabled facility, each seller can
draw at most one unit for its own already-authorized order and repays
it at clearance. The buyer's rule is fixed, not a best response.

| Record | Own-invoice cap | Second-order rule | Qualifying pure pairs |
| --- | ---: | --- | --- |
| 75% accurate | 0 or 1 | Every rule | None |
| Accurate | 0 | Every rule | None |
| Accurate | 1 | Disabled or rising (only upgraded) | 12 per rule, per purpose profile |
| Accurate | 1 | Fixed (all) or falling (only unupgraded) | None |

There are eight qualifying rows and 96 pair memberships, not 96
independent cases. Disabled and rising have identical qualifier sets
here, though not all identical supports. The four purpose profiles
include both orientations and weights 1 and 3. Material/material is
a control and has no qualifier by definition. Every row has some
pure support, and 72 rows lack a qualifier. A qualifier requires
same-pair cash parity or better and positive weighted recurrence on
the actual best-reply pair; neither can come from a different pair.

**Worked example.** At the accurate record, A26/B0 with a rising rule
is pure both without and with the advance. Without it, A can finance
only the base renewal and ends with five; B ends with four. With the
advance, A borrows one, delivers the add-on and repays the principal
out of the same invoice. Now both finish with four and A delivered a
pilot and a paid renewal add-on on every tape. The buyer still pays
five for that renewal and receives gross service five instead of
three. Borrowing does not raise A's cash or opening wealth.

The same financed A26/B0 cash and delivery numbers hold under fixed
or falling rules, but the pair stops being a best reply for B: B25
raises B's expected cash by one-half (4 to 4.5). Under rising, that
same deviation instead leaves B at 3.5. Under the noisy record the
held rising pair delivers recurrently with weighted frequency 21/32,
but A ends with 53/16 versus B's four; recurrence alone does not
qualify. At fixed A26/B26, falling makes second-slot buyer net improve
from −1 to +1 with finance; at A29/B29, rising changes second-slot
net from 0 to −1 by funding base-only work. These are fixed-path
results, not a claim that buyers prefer those rules in equilibrium.

## What was checked

- Exact literal ledger: 20,736 pre-work keys and 165,888 new
  cap/rule projections, including the 1,792 exact CP106 probe
  projections (reconciled as a subset, not rerun); 82,944 path
  mirror pairs. Zero-cap agrees with CP104 on 10,368 pair moments
  and all 40 strategic rows for these cells. CP104's cash-five
  cells at the common menu are retained as historical controls,
  not additional CP107 treatment cells.
- Packed archive stores all moment rows, ceiling vectors and pure
  and qualifier bitmasks, including unchanged and adverse rows.
  A separate implementation replays 80 rows via unilateral
  deviations and all basis accounting; it checks 2,816 bounded
  projections against the independently pinned CP106 literal oracle.
- Lean 4 audits seven scoped statements on one-unit cost, ties,
  retaliation by a profitable deviation, and worked arithmetic.
  The statements do not formally verify the Python solver or the
  actual data generation process.

**Strongest objection.** Guaranteed, fee-free, reserved financing
with no lender choice and a closed menu may be doing the work. The
pair reaches exactly cash parity, so even a small fee can change
that witness without changing what it delivers. Support is not an
equilibrium selection, persistence or real firm outcome. The
[QuickPay study](https://doi.org/10.1111/jofi.12955) studies accelerated
government payments and employment, not this facility or the modeled
selection mechanism.

[Complete archive and replay](../studies/README.md#cp107-delivery-advance-game) ·
[Next: preregister a fee comparison](../prompts/107-next-research-step.md)
