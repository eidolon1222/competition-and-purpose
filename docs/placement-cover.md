# CP303: how many placements preserve what we can certify?

The same tested placement family can have different minimal
summaries. CP303 compares four predetermined subsets with the full
eleven-offset family from CP302. The subsets are triangle (0, 9,
18), old four (0, 1, 2, 3), spaced five (0, 6, 12, 18, 24), and
spaced seven (0, 3, 6, 9, 12, 18, 24). They were selected before
results and are applied unchanged to both selectors and cap tiers
at the same observed histories. The three nonrotation controls
remain in the exact ancestor replay and outside the support target.

Three targets are compared per history: possible report choices;
exact attainable report–interval pairs; and each report's enclosing
interval (smallest lower bound to largest upper bound), including
whether that interval itself occurs. Interval width and class
support are tracked separately. Preserving an enclosing interval
does not necessarily preserve all the exact intervals it encloses.

The hindsight comparator uses observed full-family results on the
existing audited histories. For choices, it takes one witness per
report; for exact support, one per distinct report–interval pair.
For a flagged hull, it takes one witness if both endpoints occur
together, and otherwise distinct witnesses of the two extrema for
that report. The witness groups are disjoint, so optimal size is
their count and all positional ties are counted by the product of
the group sizes. The literal oracle checks this against exhaustive
subset enumeration. The witness can vary by history, so a small
hindsight cover is not a fixed deployment method.

## Exact finite results

The fixed reserve has 7,680 case-tier inputs and 23,042 distinct
histories. Evaluating both selectors gives 46,084 comparisons and
184,336 fixed-subset evaluations. The prior CP302 report reproduced
byte-for-byte. The selectors agree throughout the parent family;
the following counts are per selector, not pooled across selectors.

| Fixed offsets | Preserve reports | Preserve flagged hulls | Preserve exact joint rows |
|---|---:|---:|---:|
| Triangle | 42 | 34 | 32 |
| Old four | 21,004 | 20,998 | 20,972 |
| Spaced five | 13,362 | 13,353 | 13,338 |
| Spaced seven | 14,902 | 14,892 | 14,875 |

The old four preserved exact support more often than either larger
fixed set. These are different subsets, not a nested sequence, so
the observation does not violate monotonicity under inclusion.
They preserved reports but missed exact rows in 32 histories; in 26
they preserved even flagged hulls but still missed exact rows. All
four subsets preserved available certificate classes in all 23,042
histories, even when actual bounds changed. For the old four the
realized width extrema differed in 50 histories.

For the bounded hindsight sample, 720 histories per selector
(two tier groups of 360) gave 1,440 selector-level minima and
7,200 independent view checks. The literal oracle also enumerated
the minima and all ties. At each sampled history the three targets
had the same minimum size: 20 histories needed two offsets, 610
needed three and 90 needed four. The size counts sum to 720, not
1,440. This sample did not reproduce the target-size separation
seen in the independent synthetic control (two for reports, three
for flagged hulls, four for exact rows). No common hindsight subset
was fitted or inferred from these per-history optima.

### Same reports and hulls, one missing attainable interval

For conditioned odd/even arm 4 after the two extra reports [3, 5],
the old four and full eleven offsets both permit reports 7 and 13.
Both show attained hull [−10, 2] for each. The full family additionally
permits report 13 with [−8, 0] at offset 18. The old four miss that
certificate even though both the choice projection and flagged hull
are exact. The modeled truth is zero; the strict-sign classification
is unchanged in this example.

## Proofs and limits

Eight Lean 4.19 declarations and three examples distinguish
projection from joint support. Preserving joint support preserves
its projections and summaries that depend only on it. The converses
do not hold, even for marked hull attainment. The numerical subset
and minimum-cover counts are exact finite replay, not theorem
conclusions or evidence about actual report availability. The
hindsight benchmark uses all tested placements as input, which a
real selection rule would not have. These data are synthetic and
restricted to the registered family and history reserve.
