# CP263: Why separate and paired omission demands agree

**Question.** CP262 found the same feasible menu portfolios as CP261,
even though paired price-family omissions left fewer held reports
robust. Is the agreement local to each rival mask, or does it rely
on constraints contributed by other masks? What breaks it?

**Scope.** This is an exact finite follow-up to [CP262](paired-menu-omissions.md)
and [CP261](correlated-menu-omissions.md), using their same 24 menus,
36 first-payee arms, 1,296 held reports per arm and 40 labeled omitted
sets. A positive mask is the set of outsider menus with a report-
indistinguishable rival that changes the first payee. Only these masks
generate clauses. For each tested omission, a nonempty surviving mask
must be hit by the selected menus. An empty complement gives no
avoidable requirement. This study does not change the report simulator,
strategy set, or physical ledger. A repeated mask has a single retained
origin even if many held reports generate it. The common portfolio is
tested on the aggregate of all local masks.

## Result: same feasible offers can depend on different report masks

A source formula implies a target formula exactly when every target
clause contains a source clause. If no source clause is contained,
select all menus outside that target clause. This hits every source
clause but misses the target, so the implication is false. Use the
subset criterion in both directions. A paired clause can therefore
be redundant because another report mask already demands a smaller
witness, not because that paired omission is benign by itself.

All **36 local arms and the common arm** are extensionally equal at
baseline. Over the five distinct raw mask families, 2,312 paired
clause occurrences have 2,252 same-mask certificates and 60 strictly
cross-mask certificates. All 208 reverse-direction occurrences have
same-mask certificates. These are counts of distinct `(mask,event,
clause)` occurrences per family; duplicate event labels and reused
families are not counts of independent physical histories.

| Distinct input family | Raw masks | Separate / paired unique clauses | Paired occurrences needing another mask | Common reduced clause count for that input | One-mask failures |
| --- | ---: | ---: | ---: | ---: | ---: |
| Common union | 19 | 42 / 50 | 15 | 14 | 2 / 19 |
| Weak no-quote base or max | 18 | 42 / 50 | 15 | 14 | 2 / 18 |
| Strong no-quote | 16 | 40 / 48 | 15 | 12 | 2 / 16 |
| Weak no-quote full list | 15 | 40 / 48 | 15 | 12 | 2 / 15 |
| Exact-D tier | 4 | 4 / 4 | 0 | 4 | 0 / 4 |

For the 72 distinct-family one-mask deletions, **8** make the paired
formula strictly stronger; **64** preserve equality. All eight come
from the same two mask labels in the four applicable families, not
eight physically distinct shocks. Target occurrence counts without a
source witness are four for mask 3,584 and three for mask 917,504, in
each applicable family. The 20 matched event-type deletions yield
13 strictly stronger paired formulas and 7 equalities. Removing sham
breaks agreement in all five families; removing A or B breaks it in
each of the four non-exact-D families. Removing only pair events
preserves equality in all five. Sham removal is a contract stress
test: even a one-group mask can lose its separate base obligation,
while a disjoint paired omission still repeats it. These are **not**
claims that deleting some physical rows or hiding a report field has
the same effect, nor claims about changing the minimum portfolio size.

## Worked witness

In the common input, paired event 22 removes the union of A's minimum
2 with one copy and B's maximum band 4–6. On rival mask 7,212,544 it
leaves exactly menus **[1,3,3,8]** and **[1,3,4,7]** (bitset 1,536).
Separate event 10 (remove only the 4–6 band), on a *different* rival
mask 3,584, demands exactly those same two menus. Remove that one raw
mask from both formulas: pick the other 22 menus. This hits every
remaining separate clause and misses the surviving paired clause.
Mask 917,504 is the second critical input label. Neither deletion
reproduces a market change or the loss of one menu.

Three abstract menus make the mechanism visible without any archival
data. For A = {0} | {1,2}, B = {1} | {0,2} and a single rival mask
{0,1,2}, selecting {0,1} passes each separate test but fails the
joint removal of {0} and {1}. Add a second mask {2}; now the only
selection feasible in either formulation is {0,1,2}. All eight
selections were checked for each synthetic population.

## Verification and limits

Two independent implementations agree on raw-clause counts, canonical
certificates and direct separating selections across all 97 conditions
(5 baselines, 72 mask deletions, 20 event-type deletions). The archive
includes pins, bounded replays, digests and counterexamples. A
classical Lean 4 argument proves the subset characterization and its
separating construction, with no project-specific axioms. Lean does
not verify Python, the pinned data, cardinality optima after a
perturbation, or market behavior. The strongest objection is that the
deliberately fixed report universe makes mask deletion an algebraic
stress test, not a support-complete change of the world. Nothing here
estimates actual disclosure or omission risk, welfare, or confirms or
refutes Land's historical claim.

Reproduce with Python 3.11+ and Lean 4.19.0 from the repository root:

```sh
python3 studies/verify.py manifest
python3 studies/verify.py python --archive-shard latest
python3 studies/verify.py lean
```

[Config and source pins](../configs/menu-clause-certificates.json) ·
[Reproducible archive](../studies/archives/competition-purpose-cp263-menu-clause-certificates.zip) ·
[Next study](../prompts/263-next-research-step.md)
