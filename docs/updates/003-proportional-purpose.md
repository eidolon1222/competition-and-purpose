# Increment 003: the denominator changes what counts as purpose

At the same 25% target, one rule tells the planner to spend a quarter of
its **cash on hand** after maintenance. The other tells it to spend a
quarter of its **new net income**. Both may be reasonable, but they ask
different questions. We tested both rules and compared each with a fixed
amount matched to its first round.

## Worked example: a fixed four-unit store, eight rounds

Start with four units, earn two each round, pay one maintenance, and
allow no storage upgrade. The resource reference ends with four units
and capability one. All viable matches have that same capability.

| Recurring 25% rule | Round 1 spending | Later spending | Result |
| --- | ---: | --- | --- |
| Share of available cash | 2 | 1 each round | Ends with 3, cost 1 |
| Share of new net income | 1 | 1 each round | Ends with 4, cost 0 |
| Fixed at the cash rule's round 1 amount | 2 | 2 when possible | Cannot fund all eight rounds |
| Fixed at the income rule's round 1 amount | 1 | 1 each round | Ends with 4, cost 0 |

The cash rule spends two in round one because the quarter of five rounds
up. After that it can meet the rule with one, since it carries only
three into subsequent rounds. The income rule always starts its
calculation from one new unit, not the cash saved earlier. Equal first
payments are not enough to match the total burden of a rule.

## Exact finite result

The 252 labeled cells include **114 zero-cost, 110 positive-cost, 21
financially infeasible**, and **7 financially feasible that cannot meet
the reference capability**. Costs in the last two categories are
undefined. Repeated controls at 0% and identical mathematical rules in
some cells are deliberately retained; these counts do not estimate
prevalence. At positive shares, the cash-share arm has 39 positive costs,
6 ties and 3 capability mismatches. The flow-share arm has 22 positive
costs, 24 ties and 2 capability mismatches. When the cheap storage
upgrade is available in the fixed-capability case, all 12 positive
fractions tested across horizons cost resources under either denominator.

Across all 60 matched fraction/case/horizon pairs, the available-cash
floor costs more in 35, ties the flow-floor cost in 22, and misses
reference capability when the flow floor matches in one. Both miss
reference capability in two. No flow-floor cost exceeds its paired
cash-floor cost. This direction follows from the budget ordering;
the counts still depend on this finite design.

The difference also matters in the productive uncapped case. At eight
rounds and 25%, the reference reaches 54 units at capability 8.
Matching capability, the cash-share arm ends at 23 and the flow-share
arm at 34. Their first-round-matched fixed versions end at 38 and 46.
There is no capacity ceiling on saved cash in this example.

## What this establishes, and what it doesn't

The [accounting](../proportional-purpose-model.md) shows why the minimum
per-round floor is sufficient when optimizing the specified objective
under a fixed action schedule. It does not say all later minimum
payments fall when earlier spending falls. The [Lean package](../../formal/README.md)
checks specific arithmetic and schedule lemmas, not the Python
optimizer or anyone's real motives. See [validation](../validation.md)
for test counts and evidence.

The strongest objection is that the cash-share rule can charge the
same saved units repeatedly. The flow-share rule avoids that but can
hide how little purpose affects use of accumulated wealth. In small
integer budgets rounding can determine the outcome; 10%, 25% and 50%
of a one-unit flow all round to one unit. None of these definitions
deserves to be treated as the only meaning of a consequential purpose.
These are finite resource comparisons, not evidence about competitive
survival or a verdict on Land.

[Full grid and witnesses](../../examples/purpose/) ·
[Next detailed prompt: shared commitment and copying](../../prompts/003-next-research-step.md)
