# CP305: move a sparse placement library between omission structures

**Question.** CP304 separated case keys but trained on both omission
structures. Would a library trained on only one structure still retain
attainable report–interval pairs on the other?

The labels trace to the [CP266 construction](fixed-transfer-portfolio.md).
The separate clause roster uses the sham and qualifying individual
block omissions; paired admits all events with nonempty survivors,
including cross-block joint omissions. In CP305 these are upstream
constraint families baked into distinct case keys, not instructions
to omit placements from a particular observed history and not a
causal treatment. Both still use the same eleven named offsets.

## Design

[Registration](../configs/structure-transfer.json) fixes the two
leave-one-structure-out folds, four- and five-position budgets,
selection objective and audits. Exact joint means retaining every
attainable (report, lower endpoint, upper endpoint) row. In each fold
fit on the other structure by maximizing the number of exact joint
recoveries, with a lexicographic tiebreak. Check all 792 legal
libraries per training structure. Histories have equal weight.
Retain two comparators: same-budget fixed spacing and CP304's frozen
library, which is **descriptive only** because its training contained
cases in both structures.

## Exact results

The paired fold contains 62 keys and 22,320 selector-histories; the
separate fold has 66 keys and 23,764 selector-histories. Both selectors
count separately; neither denominator counts independent populations.

| Held-out structure | Offset budget | Learned offsets | Joint success: learned | Spaced | CP304 frozen | Learned vs spaced wins / losses / ties |
| --- | ---: | --- | ---: | ---: | ---: | ---: |
| Paired | 4 | 0, 15, 18, 24 | 21,804 | 12,376 | 21,808 | 9,428 / 0 / 12,892 |
| Paired | 5 | 1, 6, 15, 21, 24 | 22,060 | 12,732 | 22,068 | 9,348 / 20 / 12,952 |
| Separate | 4 | 12, 15, 18, 21 | 23,114 | 13,320 | 23,114 | 9,802 / 8 / 13,954 |
| Separate | 5 | 6, 12, 15, 18, 21 | 23,440 | 13,944 | 23,442 | 9,518 / 22 / 14,224 |

The separate-trained four-position optimizer had three tied maxima;
the preregistered lexicographic rule chose the one above. The other
three maxima were unique. Learned joint recovery was 97.7% in paired
and 97.3% in separate at four positions, and 98.8% and 98.6% at
five. It never exceeded the descriptive CP304 control in aggregate.

| Held-out structure / budget | Projected choices: learned / spaced / frozen | Flagged hulls: learned / spaced / frozen |
| --- | ---: | ---: |
| Paired / 4 | 21,828 / 12,382 / 21,850 | 21,806 / 12,378 / 21,824 |
| Paired / 5 | 22,078 / 12,752 / 22,106 | 22,064 / 12,746 / 22,092 |
| Separate / 4 | 23,178 / 13,342 / 23,178 | 23,136 / 13,322 / 23,136 |
| Separate / 5 | 23,500 / 13,972 / 23,502 | 23,468 / 13,960 / 23,476 |

All policies preserved the set of certificate classes in all four
comparisons. Width extrema need not be preserved. Equal classes or
reported choices can hide different attainable intervals.

**Worked loss.** In a held-out paired screen history after buying
prefix [1,2,3,4], report 8 can appear with [-4,10] (for example
at offset 12) or [-2,10] (at 24). With five slots, the
separate-trained library includes 24 but none of the offsets that
recover (8,-4,10). Spacing includes both 12 and 24 and preserves
the whole joint view in this history. The CP304 library keeps the
former but loses the latter. Three similar-looking designs can thus
respectively retain the narrow interval, both, or the wide interval.

## Independent checks and limitations

Across two folds, independently reconstructed all 1,584 training
candidate scores. The nonempty preregistered audit took eight
salt-selected keys per structure, two tiers, three depths, two
selectors and the first common tag/prefix in each cell: 96
selector-histories per structure. The literal oracle evaluated all
152,064 budgeted subsets across the 192 audited selector-histories
and matched the fast method's exact counts and first feasible
witnesses, as well as both view computations on all three policies.
At each budget every sampled history had a hindsight joint witness,
and both learned and frozen libraries matched the joint view in
all 96 per fold; spacing matched 48 of 96 at four and 56 of 96 at
five in each fold.

**Strongest objection.** Both folds inherit one synthetic generator.
The preregistered audit selected the same tag throughout
(conditioned/block_complement/0) and saw no learned-library loss,
whereas the complete fold evaluations include failures. The
literal sample validates the implementations on its roster, not the
full distribution of failure cases. Keep that negative sampling
result visible rather than inferring perfect transfer or retuning
the audit after seeing it. In particular these results do not
validate the correctness of underlying certificates, observed market
outcomes or Land's broader competitive-selection thesis.

Lean checks that a matched net gain equals wins minus losses, that
per-fold count advantages imply an aggregate advantage, and that
the converse and pointwise dominance fail in small examples. Lean
does not verify this Python implementation, the fold design, or a
real population. The reported counts are exact within the inherited
finite model. There is no new empirical evidence or novelty claim.

Reproduce CP305 alone (including exact CP304 parent replay):

    python3 studies/verify.py python --archive-shard latest-transfer

The previous placement lane was measured at 707 seconds on CI.
CP305 took about 193 seconds on the authorized cloud, exceeding the
prior 103-second margin even before allowing for host variation.
Split CI into CP302–304 and CP305 onward without increasing caps
or dropping any prior check. The original aggregate
latest-placement command still includes all runs.

[Executable archive](../studies/archives/competition-purpose-cp305-structure-transfer.zip)
