# CP308: Joint and sequential choices of two extra measurements

**Question.** Does choosing two additional measurements together repair
more exact report–interval rows than first keeping the CP307 choice and
then picking its best complement?

[Registration](../configs/two-offset-repair.json) preserves the same
four-slot base for training and held evaluation, the full CP307
census, and the 11 offsets. For each held structure, the opposite
structure supplies all training histories. The joint rule compares
all 21 legal pairs. The sequential rule compares the six pairs
containing CP307's offset 6. Both maximize the number of full joint
recoveries beyond the base, with smaller sorted offset pairs breaking
ties. The fixed control chooses the two legal offsets closest to 12,
lower offsets first on ties. The three rules all add two measurements;
four and five measurements are labeled as different-budget references.
No per-history choices were fitted.

## Results: choosing jointly did not beat keeping the first choice

Both trained rules picked **[6,9]** in both folds. It was the unique
best pair on each training structure for that target base, scoring
560 and 462 repairs; second best scored 374 and 312. The sequential
restriction did not remove the joint optimizer in either fold. Thus
the trained rules are identical here, not two independent successes.
The fixed control picked [9,12] in paired and [6,9] in separate.

| Held structure | Selector-histories | Base four | CP307 five | Joint and sequential six | Midpoint six |
| --- | ---: | ---: | ---: | ---: | ---: |
| Paired | 22,320 | 21,804 | 22,064 | 22,260 | 22,028 |
| Separate | 23,764 | 23,114 | 23,440 | 23,680 | 23,680 |

Cells are exact joint hits, not just report or hull matches. In paired,
the learned pair had 264 joint hits unique to it, versus 32 unique to
midpoint and 22,024 ties. In separate the policies select identical
positions, so all 23,764 histories tie. From the trained five to six,
the nested rule gained 436 joint hits and lost none; the extra 436
split into 430 one-row repairs and six two-row repairs relative to
the four base. Full-target report and attained-hull preservation also
did not fall on any nested history; sign-class sets were always exact.

| Four-slot misses | Paired | Separate | Total |
| --- | ---: | ---: | ---: |
| Impossible with any six offsets | 2 | 2 | 4 |
| Six feasible globally but this base needs at least three new rows | 2 | 0 | 2 |
| One new row suffices | 486 | 622 | 1,108 |
| Exactly two new rows needed | 26 | 26 | 52 |

Hindsight could repair 1,160 of the 1,166 original misses with at
most two additions. The trained pair repaired 1,022: 1,016 one-row
coverage repairs and only **6 of 52** two-row complementarity cases.
The midpoint pair repaired 790. Hindsight tests each history with its
actual latent rows; it cannot choose deployable offsets.

**Worked repair.** In a paired screen at depth two
(`conditioned/block_complement/4`, held selector, prefix [5,13]),
the base covers reports 14, 18 and 21 but not the exact rows
`(14,-2,10)` and `(21,-2,8)`. Offset 6 emits the first, offset 9
the second. The pair repairs the joint set, while neither does alone.
**Worked failure.** Another paired history preserves the complete report
set and attained hulls even with the original four, yet still lacks
`(21,-8,0)` after [6,9]; all repairing pairs include offset 1. In a
different history only offset 12 supplies `(16,-2,0)`, so midpoint wins.

## Evidence and limits

The archive reproduces the exact CP307 report before scoring, checks
the 42 training candidate scores with a separate positional-bucket
calculation, and retains exact counts and witnesses. The independent
literal audit checked 21 pairs each on 576 preregistered stratified
histories and 14 separate outcome-selected diagnostics (12,390 total).
The primary audit captured 14 one-row misses and no other miss type.
Diagnostics include four globally impossible, two fixed-base
three-row, four one-row and four two-row histories. They provide
adversarial checks, not a population sample. There are no separate-mode
fixed-base three-row cases to sample.

**Machine-checked:** two single-row emissions cover a target exactly
when every missing row is one of them; two distinct missing rows must
match the emissions up to order, and three distinct missing rows are
impossible to repair with two. These statements do not prove Python
correct by refinement or put a real cost on an observation.
**Exact finite computation:** counts within the linked synthetic model.
**Empirical evidence:** none added. The holdout shares a generator with
training, and equal placement counts need not mean equal real costs.
This is not a new game equilibrium or a direct test of Land's broader
claim.

Reproduce with:
```sh
python3 studies/verify.py python --archive-shard latest-extension
python3 studies/verify.py lean
```
See [validation](validation.md),
[archive](../studies/archives/competition-purpose-cp308-two-offset-repair.zip)
and the [next protocol](../prompts/308-next-research-step.md).
