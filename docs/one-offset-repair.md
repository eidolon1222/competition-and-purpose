# CP307: Fixed libraries and the value of one extra measurement

**Question.** How much of a four-slot library's information loss comes
from lacking one well-placed observation, rather than needing a rebuild?
The exact target is the full set of attainable
`(report, interval-low, interval-high)` rows for a selector-history. Two
separate views retain only the report set or the per-report hull with a
flag for whether the extreme-spanning interval is itself attained.
Sign class is the set of positive, negative, zero and unresolved labels.

[Registration](../configs/one-offset-repair.json) pins the CP306 census,
offsets, bases, fold-specific comparators and audit. For each held
structure, the trained rule chooses one unused slot by counting exact
joint repairs on the opposite structure with the **same target base**.
Ties choose the smallest offset. The fixed control chooses the legal
offset nearest 12, ties down. The third arm retains CP305's existing
five-slot fitted library. The registration inherited the shorthand
“non-nested,” but that library is non-nested **only for paired**. In the
separate fold it is exactly the same placement set as the trained
extension. No control was changed after observing results.

| Held structure | Selector-histories | Four-slot joint hits | Trained fifth | Midpoint fifth | Prior fitted five |
| --- | ---: | ---: | ---: | ---: | ---: |
| Paired | 22,320 | 21,804 | 22,064 (+260) | 21,836 (+32) | 22,060 (+256) |
| Separate | 23,764 | 23,114 | 23,440 (+326) | 23,352 (+238) | 23,440 (+326) |

The two trained folds independently selected offset **6**. Training repair
counts at 6 were 320 and 266 respectively; the next best was offset 9
with 236 and 194. The midpoint added 12 in paired, 9 in separate.
Against old fitted-five, paired had six trained-only hits, two old-fit-only
hits and 22,312 ties. Separate had 23,764 ties, by construction. Against
midpoint, trained had 586 exclusive joint hits and midpoint had 270;
neither dominates the other history by history. Neither nested arm lost
any full-target view the base already preserved. All arms retained the
full interval-sign class set everywhere.

## What one slot cannot repair

| Held structure | Base joint misses | Globally impossible at five | Five feasible, at least two rows missing from this base | One addition sufficient in hindsight |
| --- | ---: | ---: | ---: | ---: |
| Paired | 516 | 10 | 20 | 486 |
| Separate | 650 | 18 | 10 | 622 |

The trained fifth repaired 586 of 1,108 hindsight-repairable histories.
The 522 remaining one-addition misses had a legal alternative, but not
the one selected for their fold. Hindsight is not a deployable chooser.
Among the 1,108 repairable histories, 1,052 had one legal repairing
offset, 52 had two, and four had three. The larger globally feasible set
also includes the 30 histories requiring two new rows from this base.

**Worked miss.** The paired base `[0,15,18,24]` sees reports 15 and 21 and
the attained hulls `[-8,2]` for both. It misses the distinct
`(21,-8,0)` row, available only at offset 1. Adding 6 or 12 preserves the
reports and attained hulls but still misses the row; old fitted-five
includes 1 and recovers it. Conversely, another paired history is
missing `(18,-2,8)`, emitted at 2 or 6. The trained set includes 6;
the old fitted set also includes 6 but no longer covers one original
row. Thus the aggregate difference of four hides bidirectional errors.

## Verification and limits

The archive includes exact source, registration, scoped counts, worked
rows and independently audited Lean output. CP306's parent archive and
report bytes were checked during exact replay. The preregistered
literal audit tested all seven additions on 384 selector-histories across
12 strata (2,688 checked additions), plus the base and prior fit. It
encountered eight one-addition-repairable histories and two impossible
histories, but no two-new-row histories. The latter category has
focused synthetic hand controls and full-census classification, not
literal confirmation inside this sample. The opposing structural folds
are dependent parts of one synthetic generator, not independent samples
or observed institutions.

**Machine-checked:** Given one emission per slot and a single missing
target row, an unused slot repairs coverage exactly when it emits that
row. No single emission can cover two distinct missing rows. Row-set
coverage is monotone, and any summary that depends only on the exact row
set agrees when the sets agree. These lemmas do not certify the Python
implementation or prove anything empirical about markets or real-world
certificates. **Exact finite computation:** the counts above.
**Empirical evidence:** none added. This is a measurement layer, not a
new equilibrium or a direct test of Land's broader claim.

Reproduce with:
```sh
python3 studies/verify.py python --archive-shard latest-extension
python3 studies/verify.py lean
```
See [validation](validation.md),
[source and report archive](../studies/archives/competition-purpose-cp307-one-offset-repair.zip)
and the [next protocol](../prompts/307-next-research-step.md).
