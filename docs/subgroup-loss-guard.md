# CP312: A pooled allowance hid concentrated losses

**Question.** Does controlling total training loss also limit what
one subgroup can lose? Compare the [CP311](offset-loss-allowance.md)
pooled policy with a guard that keeps the total cap and also limits
each subgroup's losses in proportion to its incumbent coverage.

[Registration](../configs/subgroup-loss-guard.json) freezes the
46,084 synthetic histories, opposite-structure training folds,
two held structures, four original measurements, 21 possible
two-offset additions and cap 3. Within a training fold, the two
scoring bases crossed with three omission orders give six disjoint
strata. If the incumbent has I_g training repairs in a subgroup
and I in total, the local cap is ceil(K I_g/I) at total allowance K.
The pooled cap is still K. Upward rounding cannot increase allowed
total loss. Training ranks candidates by exact joint repairs;
the held histories never choose a pair or allowance. All 21 pairs
are physically affordable at cap 3, not necessarily equal-spend.

## Exact synthetic results

**The local guard delayed the switch to [6,9] in every surcharge
case.** The binding subgroup in all four was conditioned scoring
with lower–upper omission order. The guard held the incumbent
longer, then jumped to the same unrestricted pair. It never chose
an intermediate pair. Uniform-price choices and every held outcome
remained identical despite smaller menus at some allowances.

| Held fold / surcharge | First pooled → local switch | Losses in binding training stratum / quota at pooled switch | Local holds incumbent at allowances | Held local wins / losses vs pooled in that range |
| --- | ---: | ---: | ---: | ---: |
| Paired / offset 6 | 46 → 153 | 42 / 13 | 46–152 | 32 / 264 |
| Paired / offset 9 | 52 → 208 | 42 / 11 | 52–207 | 38 / 194 |
| Separate / offset 6 | 40 → 147 | 36 / 10 | 40–146 | 70 / 328 |
| Separate / offset 9 | 42 → 219 | 36 / 7 | 42–218 | 66 / 236 |

The binding subgroup accounted for 81–91% of lost training repairs
across the four switches. Among all 126 candidate-cell evaluations,
93 were admitted strictly later under the local guard at some
allowance. This counts candidate-cell evaluations, not distinct
policies or histories. In the four rows above the guarded policy
spent 2 and the pooled policy 3 during the disagreement range.
Outside those ranges, local and pooled match in all four held
views. At zero allowance and at the full incumbent count, they
also match by construction.

**The subgroup benefit survives this held split but has an
aggregate cost.** In the same conditioned lower–upper held
stratum, local vs pooled recorded 28 wins/12 losses and 28/18
in paired, and 66/36 and 60/38 in separate (each in surcharge
6 then 9 order). The local policy had fewer total joint hits in
every disagreement range, as the table shows. Raw-scoring histories were all ties. The three raw strata had no
incumbent training repairs in either fold at any price, and did not
contribute to the held benefit. The sign-class view had all ties. The archive retains
the six-component loss vector of every candidate, each menu and
selection range, all four held views and paired comparisons by
stratum. Equal cap is not equal spend, and neither recovery
criterion is a welfare measure.

## Worked case and limits

In paired with offset 6 surcharged, the incumbent's three
conditioned training strata had 178, 76 and 28 repairs. The
unrestricted pair loses 4, 42 and 0, respectively. All 46 fit
the pooled limit at K=46. The affected subgroup has quota
ceil(46×76/282)=13, so its 42 losses fail locally. K=152 still
allows only 41 there; K=153 allows 42. A held depth-two screen
(`conditioned/odd_even/2`, prefix [21,2]) needs row `(16,-2,0)`
from offset 12, which [9,12] keeps and [6,9] loses. In a contrasting
held depth-two screen (`conditioned/block_complement/4`, prefix
[1,2]), `(7,-2,6)` requires offset 6 and the pooled pair wins.
Those worked histories illustrate individual differences, not
that every hit in an omission stratum shares the same cause.

**Lean:** the local rule preserves the pooled cap and is nested in
K; the exact inverse ceiling inequality and endpoint parity are
proved under their stated conditions. A finite example places the
same total loss in either one or two groups and distinguishes
the gates. **Model computation:** policy delays and the paired held
tradeoff on the registered generator. **Empirical evidence:** none
added. The groups are algorithmic choices and the two folds share
a generator. This is not a fairness, welfare, price, or institutional
effect estimate; Lean does not certify Python refinement.

The pinned CP311 report reproduced byte for byte. The independent
calculation checked all 126 candidate vectors and directly scanned
2,230 integer cell allowances against both rules. The 384 inherited
literal histories yielded 8,064 held candidate view comparisons
and 8,064 opposite-base training mask checks.

```sh
python3 studies/verify.py python --archive-shard latest-protected
python3 studies/verify.py lean
```

See [validation](validation.md),
[archive](../studies/archives/competition-purpose-cp312-subgroup-loss-guard.zip)
and the [next protocol](../prompts/312-next-research-step.md).
