# CP292: what does a five-report audit actually certify?

**Claim CP292.** A partial audit can be used to bound the change in
the difference between two schedules' worst losses, even when it
cannot determine the sign. Substituting sampled maxima for full
maxima is not a certificate. A panel chosen using baseline losses
must be judged separately from one with no access to those losses.

## Design

Use [CP291](worst-support.md)'s 2,128 demand fibers per basis, same six
weighted schedules, same paired `−2` feasibility and 25-report universe
per fiber, with exact weight grid `0, 1/4, 1/2, 3/4, 1`. Higher loss
is worse. The target is the **signed** shift
`(max A_new − max A_0) − (max B_new − max B_0)`: positive means
A changed less favorably than B, not that A's new worst loss is
necessarily greater than B's. Index 0 is the exact report; 1–24 are
one-bit flips in ascending bit order.

A fiber's common cap U is the maximum alternate loss over **all**
eligible plans for its basis, not over inspected reports or over a
particular schedule's optimizers. The full eligible-plan loss vector
is assumed available before report ranking. For each of the four
maxima, use the largest inspected loss as a lower bound (0 when
empty), and U as the upper bound unless the maximum is known exactly.
Add or subtract endpoints in the direction required by the target.
An interval wholly above or below zero certifies its sign; a singleton
zero certifies no change; overlapping zero otherwise is unclassified.
At zero weight the comparison is identically zero, even without
queries. All other signs are tested separately.

| Panel | Indices inspected at the new weight | Baseline information |
| --- | --- | --- |
| Empty | None | None beyond the structural cap |
| Exact only | 0 | Report 0 |
| Fixed five | 0, 1, 7, 13, 19 | Same five reports |
| Fixed five, baseline known | Same fixed five | Both exact baseline maxima and the same five report values |
| Baseline-ordered five | 0 plus four flips | All baseline values for selection and both exact baseline maxima |
| Full census | All 25 | All 25 |

The ordered panel selects the nonzero indices with the four largest **paired
baseline maxima** by score, with lower index breaking equal scores.
It uses one common panel for both schedules without seeing any new
losses. It is not a five-query baseline design. The two five-report
panels with known baseline maxima need not be nested. Empty, exact,
fixed, known-fixed and census form one information chain; empty,
exact, ordered and census form another. The sample-only estimate
always uses just sampled maxima at both endpoints, even when the
certificate is additionally allowed exact baseline maxima.

The strongest objection was fixed before interpreting results:
the roster and complete eligible-plan loss cap already supply
substantial structural information, yet a common cap ignores
coupling between omitted outputs. Box endpoints are conservative
outer bounds, not statements that a completion is physically
reachable. Failure to certify a sign is not proof of intrinsic
non-identification in the complete model, and the synthetic scores
do not measure institutional behavior or establish Land's thesis.

## Exact finite results

Independent exact rankings, separate corner enumeration and the pinned
parent tables reconcile 638,400 rank occurrences and 3,192,000 grid
decisions. Six arms per paired comparison give 383,040 interval
checks in 63,840 paired comparisons, including weight zero. Coverage
and every nested containment check hold. The following table excludes
weight zero (51,072 comparisons across bases, pairs and weights).
Widths are sums in alternate-loss units; the denominator is the same.

| Panel | Certified zero | Unknown | Total interval width | Wrong sample points |
| --- | ---: | ---: | ---: | ---: |
| Empty | 33,072 | 18,000 | 544,128 | Not applicable |
| Exact only | 34,608 | 16,464 | 458,208 | 1,084 |
| Fixed five | 35,168 | 15,904 | 433,932 | 1,172 |
| Fixed five, baseline known | 35,406 | 15,666 | 213,164 | 1,172 |
| Baseline-ordered five | 40,800 | 10,272 | 68,768 | 32 |
| Full census | 49,988 | 0 | 0 | 0 |

Only the full census certified any **nonzero** sign: 624 negative and
460 positive. All 1,084 occurred at weight one, in the conditioned
lower/upper (480) and block-complement (604) pairs. The ordered
panel sharply tightened the bounds and its sample-only point
captured every nonzero shift on this roster, but it **certified
none** of those nonzero signs. It also returned a spurious nonzero
point in 32 otherwise-zero cases. Fixed five missed 1,076 nonzero
shifts, gave 88 false nonzero shifts, and gave the wrong nonzero
direction in eight. Exact-only plug-in missed all 1,084.
The two five-report selections never coincide; they share one or
two indices in conditioned fibers and two or three in raw fibers.

At full subtraction the fixed and ordered certificates settle every
raw comparison as zero. In conditioned fibers they certify zero for
804/800/804 (odd/even, lower/upper, block-complement) without baseline
data, and 900/900/900 with baseline ordering. Even the empty arm can
certify zero when the known support-wide cap is zero. No observed
nonzero shift is dismissed by a sound interval.

## Worked case

At full subtraction in the conditioned lower/upper pair, scope
`(0,paired,2)`, true mask 8,704 and removal 8,192, the fixed five
observe A's maximum go from 1 to 3 and B's from 2 to 3. That plug-in
says `+1`. The real model maxima are A `4 → 3` and B `9 → 9`:
the census shift is `−1`, the opposite sign. The preregistered
fixed-panel interval `[−13,14]` refuses to call a sign; even
providing exact baseline maxima only tightens it to `[−1,11]`.

## Proof and reproducibility

Eight Lean 4.19.0 declarations verify lower and upper maximum bounds,
four-component interval arithmetic, nesting, sign interpretation,
identity at zero, preservation of a plan-support cap, and an explicit
missed-report counterexample. These statements do not prove the
synthetic incidence counts. The Python evaluation checks those counts
independently, matches every paired CP291 worst-change histogram, and
keeps first deterministic witnesses in the archive. Eight focused
tests cover cases including opposite signs, asymmetric intervals and
baseline information separation. Replay `python studies/verify.py
python --archive-shard latest-current` and `python studies/verify.py
lean` from the repository root. No empirical data were added; no
claims about real audit coverage, behavior or philosophical novelty follow.

[Registration](../configs/sparse-audit.json) ·
[Archive](../studies/archives/competition-purpose-cp292-sparse-audit.zip) ·
[Validation](validation.md) · [Next run](../prompts/292-next-research-step.md).
