# CP301: does it matter where the same extra cap margin lands?

CP300 loosened certain report caps by two and both selectors often
chose a different report. CP301 rotates the same marks rather than
changing their number. The experiment reuses CP300's case keys,
both cap tiers, observed histories, registered prefix depths 0, 2
and 4, and exact one-report purchase. It uses no realized outcomes
to select a placement.

For each schedule and each rotation, translate the original marked
set by 0, 1, 2 or 3 positions on the ring of 25 indices. Each
placement injects 14 units of cap margin into seven A reports and
12 units into six B reports. This is not a switch to the next
modulo-four residue class: on 25 indices the class sizes differ.
Keep unmodified caps, add two to every original cap in a separate
control, and compare with a constant cap per schedule of the original
maximum plus two. In each arm both selectors rank the same eligible
reports at the same observed history, using either the original
five-report maxima or the actual prefix maxima, then reveal one
report pair. Their certificates always use the actual observed losses.

The fixed-panel comparison keeps the original purchase while
changing the caps. It checks nesting separately from comparisons
which allow the additional purchase to change.

## Exact finite results

The fixed reserve contained 3,840 cases, 7,680 case-tier inputs and
23,042 distinct within-case histories. All seven arms gave 161,294
evaluations. The exact byte-for-byte CP300 replay passed, and the
literal oracle matched 5,040 history-arm evaluations. The reserved
census contained 33 negative, 35 positive, and 3,772 zero effects.

| Widening arm | Screen switches from base | Support switches from base |
|---|---:|---:|
| Original rotation (0) | 4,650 | 4,690 |
| Rotation 1 | 4,604 | 4,604 |
| Rotation 2 | 7,062 | 7,112 |
| Rotation 3 | 7,776 | 7,776 |
| Add two to all caps | 12 | 0 |
| Constant maximum plus two | 52 | 0 |

Each switch is a single history in which both selectors chose the
same new report. Across the four matched rotations, 23,022 of
23,042 histories had more than one recommendation. At the same
time, widths varied with rotation on just 52 histories (51 screen,
one support), and four screen histories had crossing intervals
between rotations. Rotation 1 also gave two crossings relative
to the unwidened baseline in the screen tier. These re-ranked
crossings do not contradict nesting when the purchase is held fixed.

**Choices were sensitive; sign classification was not.** Every
rotation erased the same 14,976 exact-zero certificates (7,506
screen and 7,470 support), with no new strict signs and no change
in classification from one rotation to another. The additive and
constant controls erased the same zero certificates. There was no
held-versus-updated disagreement in any arm for a matched history.
These are history counts rather than unique cases.

### Worked case

With the conditioned lower/upper arm 2, key
`[[0,"separate",0],1049088,1768031,16,512,0,-2]`, the shared prefix
is [20, 21] after the original five reports [0, 1, 2, 3, 12].
Rotation 0 buys report 4 and returns [−4, 6]. Rotation 1 buys
report 18 and returns [−2, 8]. Both intervals include the true zero,
and neither contains the other. The modeled outcome is the same;
neither ranking certified it.

## Proofs and limits

Eight Lean 4.19 declarations and three examples check preservation
of valid indices and distinctness by circular translation on 25
indices, total cap-margin conservation for equal-size marked sets,
and a fixed-panel upper bound for additive versus uniform caps.
They do not prove anything about which purchase the ranking chooses
or whether the two ranking rules generally agree. These are
synthetic cap placements on the fixed CP300 reserve, not actual
measurement errors or human outcomes. Four placements do not
establish invariance across all possible placements.
