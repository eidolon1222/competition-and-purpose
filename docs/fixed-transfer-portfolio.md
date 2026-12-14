# CP266: Choosing before the transfer adds one menu under paired omissions

**Question.** [CP265](partial-band-transfer.md) found that which
menus move can invalidate an otherwise optimal selection. What is
the smallest plan that works without knowing the transfer, and
how many labels must change if the original plan is already in use?

**Design.** Keep CP265's 24 menus, 64 transfer variants, 36 arms and
five distinct raw demand families (including common), and separate
and paired omission requirements. An adaptive planner sees the
transfer and picks a portfolio for that case. Its worst-case size
is the largest of the 64 minima. A fixed planner must choose one
portfolio that satisfies the union of all 64 cases' clauses.
Within each formulation both planners have the same menu options.
This does not assume recourse is feasible or free in practice.

| Raw input family | Separate worst adaptive / fixed | Paired worst adaptive / fixed |
| --- | ---: | ---: |
| Common union, 19 masks | 15 / 15 | **15 / 16** |
| Weak no-quote base or max, 18 | 15 / 15 | **15 / 16** |
| Strong no-quote, 16 | 13 / 13 | **13 / 14** |
| Weak no-quote full list, 15 | 13 / 13 | **13 / 14** |
| Exact-D tier, 4 | 4 / 4 | 4 / 4 |

For the first four families there are two cardinality-optimal
fixed portfolios per formulation. This is a one-menu commitment
premium in the paired problem, not an average or an extra menu
in *every* transfer. No separate-family premium appears on this
grid, and the exact-D control retains a unique four-menu answer.

## Why all 15-menu paired portfolios fail to commit

In the common paired case, transfer 4 (move [1,4,4,6]) has
four size-15 optima. Transfer 6 (move that label and [1,3,5,6])
has twelve size-15 optima. The two sets of optima are disjoint.
Since 15 is the minimum in both cases, no portfolio of size 15
or smaller can satisfy both. For a simpler failure to check by
hand, transfer 4's lex-first optimum lacks both [3,3,3,6]
and [3,3,4,5]; transfer 2 (move only [1,3,5,6]) requires
one of those two labels in one of its paired clauses. The
fixed union admits two size-16 solutions. The verifier retains
all ties and cross-case clause receipts, not only these examples.

## Repairing the original fourteen-menu portfolio

A fixed common paired repair can add **[1,4,5,5], [2,3,5,5],
and [3,3,4,5]**, and drop **[2,3,4,6]**, finishing at 16.
Keeping all 14 original labels requires the same three additions
and finishes at 17. Separate fixed repair adds two and drops
one to finish at 15, versus 16 for addition-only. Across all
650 scenario/commitment slots, prioritizing total size and then
recruitment, or recruitment and then total size, lands on the
same exact tied portfolios. Keeping all old labels can still
make a larger plan. For example, in the common paired transfer
16 an adaptive repair adds [2,3,5,5] and drops [2,3,4,6] to
remain at 14; addition-only leaves 15. The old fourteen-menu
portfolio itself passes 16 of 64 separate and 8 of 64 paired cases.

There is a general reason replacement does not lower *minimum
recruitment* here. Adding back any dropped old menu cannot break
a hitting constraint and does not create a newly recruited label.
This theorem does not require the exact numerical coincidence
between the two tie-breaking objectives.

## Verification and limits

Both implementations rebuilt all raw clauses independently and
agreed on all four objectives and complete ties in **650 slots**
(69 distinct raw clause inputs). The largest checked input took
87 primary nodes and 2,655 candidate checks independently.
All 640 scenario cardinality objectives match the CP265 replay.
Sixteen focused Python tests and eight Lean 4.19.0 declarations
passed. Lean proves the fixed-to-adaptive implication and the
addition-closure argument, not the numerical search. No new physical
history or measurement was added. The strongest objection is that
this is adversarial planning within a synthetic classification
grid, with neither observed transfer probabilities nor repurposing
costs. Cardinality and recruitment are not monetary costs or
welfare, and these results do not adjudicate Land's thesis.

Reproduce from the repository root with Python 3.11+ and Lean 4.19:

```sh
python3 studies/verify.py manifest
python3 studies/verify.py python --archive-shard latest
python3 studies/verify.py lean
```

[Config and source pins](../configs/fixed-transfer-portfolio.json) ·
[Reproducible archive](../studies/archives/competition-purpose-cp266-fixed-transfer-portfolio.zip) ·
[Next study](../prompts/266-next-research-step.md)
