# CP232: When purpose weight changes the best payment bundle

**Claim CP232.** In this fixed three-claim benchmark, paying claims by
individual score can keep paying the same claim even after a different
bundle becomes the exact best choice. Changing the weight does not by
itself change the accounting, cash, or feasibility.

The [registration](../configs/purpose-weight-thresholds.json) freezes the
four [CP231](three-claim-bundles.md) menus at cash 70, 100, or 140 and the
six arrival permutations. Both approaches know the same requests, amounts,
stipulated values, and credit timing. Each evaluates material value
(M) plus purpose value (P) times weight (w), on (0 leq w leq 2).
The ranked procedure sorts individual scores, preserves arrival order for
ties, and attempts each claim even if an earlier claim was unaffordable.
The exact bundle reference can choose any affordable subset, including
the empty set; it need not attempt claims outside that subset. Cash is
held fixed across weights, not treated as a preference or a measured
advantage.

## Exact results

| Menu and cash | Before crossing | Tie weight | Above crossing | What the ranked procedure actually pays |
| --- | --- | --- | --- | --- |
| pair, 70 or 100 | A | (2/7) | B+C | A at every weight |
| tie, 70 or 100 | A | (1) | B+C | A at every weight |
| affordability, 100 | A | (15/11) | B+C | A at every weight |

At cash 70 in the pair menu, A costs 70 and yields ((12,1)); B and C
cost 35 each and together yield ((10,8)). The bundle advantage over A
is (7w-2). At (w=1/4) A is ahead by (1/4); at (w=2/7) both
maximize; at (w=1/2) B+C is ahead by (3/2). At (w=2) the gap is
12: the ranked result scores 14 and B+C scores 26. The alternative
uses the same 70 and gives up two material units. In the affordability
menu at cash 100, the two options cost 90 versus 50 and score 29 versus
36 at (w=2); the latter advantage has different spending as well as a
different objective mix.

Every cash-140 control pays all three claims. At cash 70 in the
affordability menu, the ranked procedure cannot pay A and correctly tries
and pays both smaller bills at every weight. Neither aligned case changes
its winning bundle; for example, at cash 100 a crossing at (1/2)
between A and B+C is below the best bundle, A+B. With (w=0) the
ranked result is an optimizer in every case. The endpoint and any
identical score lines are retained. The pair menu's individual B and C
scores are identical throughout, but no open cell in this grid has
multiple maximizing bundles. Five point cells have two maximizers. All
observed strict gaps favor a bundle with less stipulated material than
the ranked result.

The program checks 96 subset rows (72 feasible), all 113 feasible
within-bundle order witnesses, and 72 full-order ledger traces. Their
reuse gives 43 point and 31 open cells across 12 frontiers, with 444
cell/arrival evaluations. There are 42 strict rows of each cell kind;
these are counts on an exact partition, not frequencies under a weight
distribution. There are 27 adjacent-cell arrival comparisons where rank
changes without changing the paid set, and zero where the paid set
changes. These are counts across point/open adjacency and arrival,
not distinct policy transitions or estimates.

## Why this covers the interval

On an open cell, distinct affine lines do not cross. Their order and
the set of optimizers therefore do not change; exact signs at a rational
interior probe plus affine endpoint checks establish the whole cell.
Each crossing and endpoint is also evaluated separately, because stable
tie order at a point need not be either neighboring order. The score
gap is affine on an open cell, and extrema are computed from its two
limits or its constant value. A limit is not marked attained unless an
included point or an open constant actually attains it. The largest
gap, 12, is attained at (w=2) in the two cash-constrained pair cases.
At singleton ties, the archived gap coefficients refer to the first
listed co-maximizer; only the evaluated point value is meaningful
there. No co-maximizer is dropped.

## Evidence and bounds

- **Finite model:** exact cash prefix and affine score cases. The
  separate integer-scaled oracle reconstructs the subset, order, and
  weight results from the registered claims without using the primary
  solver. The report replays CP231's byte-pinned calculation and checks
  the 72 restricted weight-one ranked controls.
- **Machine-checked:** ten scoped Lean 4.19.0 declarations verify
  the scaled score cuts, the pair's first-place individual rank,
  representative debits, and two-claim conservation/order invariance.
  They do not prove the implementation or arbitrary policy behavior.
- **Empirical:** no new observation, estimate, or game change. Purpose
  values and weights are stipulated. No probabilities are assigned to
  cells and no conclusion about Land's general thesis follows.
- **Strongest objection:** knowing the same budgets and claims is not
  having the same decision rule. The bundle reference can omit and
  rearrange payable claims; legal, contractual, or operational rules
  may require paying a queued bill when possible. Scalar scores also
  assume an explicit, fixed tradeoff. A different tradeoff or ability
  to defer claims is neither measured nor justified here.

The [bounded archive](../studies/archives/competition-purpose-cp232-purpose-weight-thresholds.zip)
contains the registration, algorithms, exact report, proofs, test
suite, and audit output. From the repository root, run
`python3 studies/verify.py python --archive-shard latest` to replay the
archive checks and `python3 studies/verify.py lean` with Lean 4.19.0 for
the theorem audit. For CP232 alone, extract the archive to a clean
directory, run `python3 review232.py /absolute/path/to/checkout`, and
compare stdout with `REPORT-232.json`; run
`CP232_REPO=/absolute/path/to/checkout python3 -m unittest -v` there
for all 16 focused Python tests.
