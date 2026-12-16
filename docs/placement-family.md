# CP302: a possible report is not a possible certificate

CP301 checked four index rotations of the same cap increases. CP302
prespecifies eleven of the 25 ring offsets: 0, 1, 2, 3, 6, 9, 12, 15,
18, 21 and 24. This combines the old four-arm family with a grid every
three positions from 0 to 24 and keeps the replay bounded. It retains
CP301's common histories, cap tiers, observed outcomes and literal
subsample. As before, each placement adds two to seven A caps and six
B caps. Original caps, additive +2 and the constant maximum-plus-two
control are separate from the placement family.

For each matched history and selector, retain every distinct attainable
tuple of (recommended report, lower bound, upper bound). Its projection
onto report indices tells us which report could be chosen. It says
nothing about which bounds can occur with that report unless we keep
the pairs. Within each report, the smallest lower and largest upper
endpoint give an enclosing interval, called the hull. The hull can be
valid as a conservative summary even when neither selector produces
it under any tested placement. Fixed-panel nesting is checked
separately; the attainable tuples allow the next purchase to change.

## Exact finite results

The fixed reserve supplied 7,680 case-tier inputs and 23,042 distinct
histories. Fourteen arms gave 322,588 history-arm evaluations;
10,080 matched the independent literal checker, which also rebuilt
the correspondence per selector. The exact CP301 report reproduced
byte-for-byte. The figures below are per selector rather than pooled
across selectors: the held and updated versions agreed on every
individual recommendation and bound.

| Compared with the first four offsets | Screen histories | Support histories |
|---|---:|---:|
| A new attainable report | 1,023 | 1,015 |
| A new attainable report–interval pair | 1,048 | 1,022 |
| A new pair but no new report | 25 | 7 |
| Some report has more than one attainable interval in the eleven-offset family | 73 | 9 |
| Some report's hull is not attained | 15 | 0 |

Across both tiers, the larger family added 2,050 report entries and
2,114 joint entries summed over histories. Report projection alone
missed expansion in 32 histories. There were 15 unattained hulls,
one per affected screen history. In 4 screen histories all eleven
offsets switched away from the original recommended report. In 20
screen histories none did. In the rest, including all 11,520
support histories, some offsets switched and some did not.

Every tested placement lost the initial exact-zero certification in
the same 14,976 histories (7,506 screen, 7,470 support). No history
lost it only under some placements. In 18,434 histories all offsets
gave unknown strict sign, and no offset added a strict-sign
certificate. These are counts of distinct histories rather than
unique cases or probabilities.

### One report, two certificates, no attainable hull

In a conditioned lower/upper screen case, after prefix [1, 2, 3, 4]
with initial reports [0, 12, 16, 18, 20], offset 21 recommends report
8 and returns [−2, 0]. Offset 24 also recommends 8 but returns
[0, 2]. The same modeled effect is zero. The hull [−2, 2] safely
contains both intervals but is not produced with report 8 at any of
the eleven offsets. Some other reports do produce that interval:
counting reports and intervals in separate lists would lose the
distinction. The exact recorded case key is
`[[0,"separate",4],33792,1768543,16,1024,1,-2]`.

## Proofs and limits

Eight Lean 4.19 declarations and three examples distinguish
projection from attainment, and show that an enclosing hull may
be sound without being attainable. They also distinguish existence
under some placements from a guarantee across a nonempty family.
Counts and numerical witnesses come from exact finite replay, not
Lean. The modeled caps, history reserve, and eleven offsets are
synthetic. These findings do not establish which placements occur
in real data, what happens at untested offsets, or how acquisitions
would proceed along a multi-step path.
