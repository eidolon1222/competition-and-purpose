# CP309: When six measurements do not have the same price

**Question.** Does the CP308 two-offset result survive an extra unit
of cost at one offset? The original four observations are sunk. On
the same 46,084 synthetic histories, we add exactly two locations
compared at the same cap, not necessarily the same spend.

[Registration](../configs/priced-offset-repair.json) fixes uniform
unit costs and two alternatives: add one unit to offset 6 only or
offset 9 only. The unconstrained reference is [6,9]. All three
deployable policies use the same physical pair menu. The optimizer
scores on the opposite omission structure with the held structure's
original base, then filters to affordable pairs. The sequential rule
also requires offset 6. The midpoint rule chooses the closest
affordable pair. An infeasible rule is not credited with the
four-slot fallback or counted as a six-slot miss.

## Exact synthetic results

At cap 2, the uniform case admits 21 pairs; either surcharge leaves
15. If offset 6 costs 2, the sequential rule has **no legal pair** with
a two-unit cap. This applies to every history in both structures;
there is no common feasible comparison against that rule. With offset
9 surcharged, the sequential rule remains feasible (five legal
pairs) and chooses exactly what the joint rule chooses in both
structures. Thus optimization helps against midpoint in these
cases, not against an equally feasible sequential rule.

| Surcharge at cap 2 | Held structure | Optimizer pair | Exact repairs from four | Midpoint repairs | Physically repairable but price-blocked |
| --- | --- | --- | ---: | ---: | ---: |
| Offset 6 | Paired | [9,12] | 224 | 224 | 262 |
| Offset 6 | Separate | [9,24] | 308 | 242 | 326 |
| Offset 9 | Paired | [6,12] | 300 | 300 | 192 |
| Offset 9 | Separate | [6,24] | 396 | 336 | 232 |

The optimizer gained 66 or 60 exact recoveries over midpoint in the
separate fold at cap 2, without a joint loss there. In paired the
two rules chose identical pairs under each surcharge. Every cap-2
deployed pair cost 2. At cap 3 all 21 pairs become legal under either
surcharge, and each CP308 fixed pair and held view count returns.
The [6,9] pair then costs 3. Midpoint still costs 2 where it does not
choose the surcharged position; the comparison is equal-cap, not
equal-spend.

There are 1,160 physically repairable baseline misses under the fixed
four. Pricing out offset 6 blocks all repairing pairs on **588** of
them; pricing out offset 9 blocks **424**. The four globally impossible
histories and two additional fixed-base failures stay impossible
regardless of these prices. At cap 2, a further 40 affordable histories
go unrepaired by the optimizer under either surcharge, beyond the
price-blocked cases.

**More budget is not the same as a better choice on every history.**
From cap 2 to cap 3, the affordable repair sets expand. The refitted
optimizer gets 592 new joint hits and loses 102 former hits under
the offset-6 surcharge, for net +490; under the offset-9 surcharge it
gains 430 and loses 104, for net +326. The loss is from switching
pairs, not from making the previous pair infeasible.

## Worked examples

In paired, held screen depth two (`conditioned/block_complement/4`,
prefix [1,2]), the four observations miss `(7,-2,6)`. All six
repairing pairs include offset 6. With its surcharge and cap 2 none
are affordable. Cap 3 allows [6,9], which recovers that row. In
separate, held screen depth zero (`conditioned/odd_even/4`, empty
prefix), the two missing rows are `(3,-8,2)` and `(7,-10,2)`. The
only covering pairs are [3,6] and [6,24]. Cap 3 unlocks both, but the
selected [6,9] still misses at least one row. The same history has an
affordable repair, not a successful deployed repair.

## Verification and limits

The archive reproduces the exact CP308 report and all 42
opposite-structure training scores. Independent checks reconstructed
all 8,232 candidate pair views and 49,392 price gates across 384
preregistered sample records and eight separate price-blocked
diagnostics. Diagnostic records are selected for the failure
mechanism and can repeat a history across price scopes; they are not
a random sample. The primary roster included 12 one-row misses and
no two-row or structurally impossible misses. The diagnostics add
four one-row and four two-row price-blocked records. Scope here is the
finite full census; the audit does not estimate an external incidence
rate.

**Machine-checked:** increasing a cap preserves feasible covers;
higher costs can only restrict them. Two distinct positions cost
2 if neither is surcharged or 3 if one is. A physically covering pair
can remain unaffordable. This does not certify Python by refinement
or require fitted policy outcomes to be monotone.
**Exact finite computation:** counts within the linked model, including
the negative matched cases.
**Empirical evidence:** none added. Prices are synthetic, omission
folds share a generator, and exact recovery is not welfare. This is
not a new equilibrium or a direct test of Land's broader claim.

```sh
python3 studies/verify.py python --archive-shard latest-extension
python3 studies/verify.py lean
```
See [validation](validation.md),
[archive](../studies/archives/competition-purpose-cp309-priced-offset-repair.zip)
and the [next protocol](../prompts/309-next-research-step.md).
