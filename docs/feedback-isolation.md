# CP297: did feedback help, or was it the score?

[CP296](sequential-disclosure.md) changed two things: it scored
omitted reports by their potential to change a bound, and
recomputed that score after every disclosure. That comparison
could not distinguish the two. CP297 freezes the same CP296 score
once, at the common starting five-report panel, sorts the
remaining reports (ties by lower index), and commits to the
entire order before it buys any extra observations.

Both the frozen-score and sequential policies use the same
given caps, sampled starting losses, and known baseline
maxima. Each buys 1, 3 or 5 new reports with two schedule
losses per report. Exact first-report and interval equality
are required; any later difference arises from updating.
The original frozen raw-cap and index policies and full census
remain in the comparison. The raw-cap vs frozen-score comparison
isolates the change in starting score; the frozen-score vs
sequential comparison isolates updating as a package.

**The strongest objection:** updating includes two channels.
Previously bought caps are removed from the candidate pool,
and exact observed losses can raise sampled maxima. This design
does not identify the contribution of the latter alone. Neither
tier is blind: the supplied alternate-loss envelopes and baseline
losses ultimately depend on modeled true stock and marks.
The support-only tier merely removes cap variation. Interval
boxes need not be jointly attainable. This is a finite model
replay, not empirical or new interpretive evidence.

## Exact finite results

Among 51,072 positive-weight pairs, the first choice and its
certificate agree across the frozen-score and updating rules.
This parity also holds at weight zero and in both cap tiers.

| Extra reports | New exact zeros: frozen raw cap | New exact zeros: frozen starting score | New exact zeros: updating | Updating versus frozen starting score |
| ---: | ---: | ---: | ---: | --- |
| 1 | 64 | 192 | 192 | Identical |
| 3 | 168 | 376 | 376 | 32 narrower intervals |
| 5 | 376 | 508 | 508 | 16 crossing intervals, all equal-width |

Freezing the better score reproduced **all** the updating rule's
zero and sign classifications at every tested budget. At three
draws, updating raised the lower endpoint in 32 pairs without
changing the upper endpoint or classification. At five, both
endpoints rose in 16 pairs; the boxes intersect at the true
shift but neither contains the other. The remaining 51,056 pairs'
five-draw boxes agree; in 16 of those the same final panel
was bought in a different order. No sparse rule certified any
of the census's 624 negative or 460 positive effects. Each
policy missed all maximizers of at least one schedule in 96
comparisons at every budget, and the support-only policies
tied at every budget. All differences were conditioned.

## Where updating helped and where it did not

For conditioned lower versus upper at weight 1/2, in the
separate scope with true mask 1,049,088 and removal 512,
both choose 20 then 21. The frozen score buys 4 third
and leaves [−4,6]. Updating instead buys 18 and leaves
[0,6], ruling out a negative shift without certifying an
exact zero or a strictly positive effect. The true paired
shift is zero. At five draws in the same case, the frozen
score instead has [−4,2], while updating keeps [0,6].
The widths are equal; how the uncertainty is distributed
differs. In both cases the five-report baseline is [−8,6].

## Verification

The full run retained all 63,840 pairs, 127,680 pair-tier cases,
2,553,600 nominal stage-zero score opportunities and 383,040
matched budget cases in each contrast. It reproduced every
CP296 result byte, including CP296's own complete CP295 check.
The independent literal oracle audited 2,880 predetermined
pair-tier cases; exact arithmetic checked census coverage.
Eight Python controls check ties, order, nesting and equal
budgets. Eight Lean 4.19.0 declarations verify conditional
first-draw parity, nonanticipation, nested distinct prefixes,
sound boxes and counterexamples to universal parity or dominance
after the first draw. They do not prove these finite incidence counts.

The nominal score counts are modeled operations, not wall
time or actual data collection. Re-run
`python studies/verify.py python --archive-shard latest-observe`
and `python studies/verify.py lean`.

[Registration](../configs/feedback-isolation.json) ·
[Archive](../studies/archives/competition-purpose-cp297-feedback-isolation.zip) ·
[Validation](validation.md) · [Next run](../prompts/297-next-research-step.md).
