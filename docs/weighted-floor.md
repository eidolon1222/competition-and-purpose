# CP288: wider activation weights create crossings, not policy switches

**Question.** Does widening the activation-floor spread make it possible
to recover the conditioned benefit of full subtraction at a strict
interior weight? In this exact roster, no. The widest spread does create
the half-weight line crossing that CP287 ruled out on its unit roster.
But every such crossing was inactive for selection, including ties.

## Comparison

We replayed pinned CP287 before running the new comparison. The raw and
conditioned bases at cap offsets −2 and 0 are matched across the same
2,128 demand fibers per arm. Physical eligibility, optimizer rosters,
all exact and one-bit-flipped reports, compatible two-mark repairs,
alternate losses, and the cross-aware bound remain fixed. Only the
last-step activation proxy changes. It adds marks present in both a
plan and a repair to the plan's cardinality. The three public weight
schedules are all marks 1, all marks 2, or even catalog IDs 1 and odd IDs
2 (zero-based). Doubling the mark term does not double the whole score.

For each arm, compute the minimum activation within the given roster
separately for each compatible repair. For any common rational weight
λ, choose a plan minimizing its worst activation after subtracting
λ times the same repair's minimum. Use the smallest mask only after
computing the full optimizer set. Alternate losses do not select
winners. Compare each arm to its own λ=0, with matched unit-weight
comparisons separately.

Any two compatible repairs share a mark, so their two-mark difference
is at most one replacement. Per-plan activation changes by at most
two and the same-roster minimum preserves that bound. With integral
intercepts, the only possible strict interior crossing for distinct
affine lines is therefore λ=1/2. Fractions verify actual roots rather
than assuming they are effective. The common grid (0,1/4,1/2,3/4,1)
represents every endpoint, open cell and point tie across all arms.
No ex post per-report weight choice is pooled as a policy.

## Exact results

The integer evaluator and independent Fraction implementation agreed
on 638,400 rank occurrences and 2,051,944 exact arrangement strata,
plus 3,192,000 common-grid decisions. Unit outcomes matched the CP286
endpoint sets and CP287 statistics and open-cell invariance. The
68,372 half-weight crossings were all spurious: the optimizer set
was the same immediately before, at and after the crossing. There
were no isolated point-only ties or persistent transitions at 1/2.
No unflipped report had a strict interior root. Endpoint changes are
distinct from roots inside the interval.

| Basis and cap | Unit crossing rows | Double crossing rows | Parity crossing rows |
| --- | ---: | ---: | ---: |
| −2 raw | 0 | 1,508 | 8,008 |
| −2 conditioned | 0 | 2,512 | 2,152 |
| Nominal raw | 0 | 16,288 | 10,808 |
| Nominal conditioned | 0 | 16,288 | 10,808 |

The two nominal bases contribute separate matched evaluations, not
independent evidence. Their alternate loss stays zero under every
schedule throughout. Parity still changes 112 nominal picks per basis
at full subtraction, without changing their alternate losses.

At −2 conditioned, doubling mark weights reproduced the unit choices
at all weights. The worst alternate loss was 17 until full subtraction,
then 11. Full subtraction improved 3,744 flip outcomes and worsened
10,072, compared to no subtraction in that same schedule. Odd-label
parity retained worst loss 17 even at full subtraction, although 588 of
2,128 fibers had lower worst-report loss and none rose at that endpoint.
In that parity arm, full subtraction improved 1,860 outcomes and
worsened 4,844; nothing short of full subtraction changed a pick.

At −2 raw, doubling reduced the equal-roster alternate loss sum from
1,508 (unit) to 944 (double) at λ=0. Relative to its own zero baseline,
double had no improvement or regression in the interior, and 528
endpoint regressions with no gains. Parity had 120 regressions and zero
improvements for any strict interior weight, compared with its own
zero, as 188 selected masks changed. At full subtraction parity had
548 regressions and no gains. The raw maximum remained 1 in every arm.
Counts and sums are descriptions of this synthetic census, not
probabilities or utility.

## Worked crossing

For −2 raw, catalog scope `(0,separate,0)` and observed mask 1,
parity's winning numeric mask 1735262 has, among others, the repair
lines `14−13λ` and `15−15λ`. They meet at `7.5` when λ=1/2.
But the same plan also has the line `15−13λ`, which is `8.5`
there. The first pair's crossing cannot change that plan's worst
score locally. The complete 11-plan minimizing set remains the same
across the half-weight crossing and both endpoints for this report.
The numeric pick and alternate loss 0 stay fixed.

## Formal result, finite result, strongest objection

Eight standalone Lean 4.19.0 declarations check the one-replacement
bound, its implication for minima over the same roster, and that
a nonparallel integer-intercept crossing between bounded slopes
strictly inside [0,1] needs exactly half weight. Lean does not prove
that all executable crossings are inactive. Full-set agreement
and inactivity are exact finite results, with eight focused tests,
not a formal theorem about every roster.

**Strongest objection.** The parity assignment is arbitrary and
only three weight schedules on one fixed roster were tested.
The domain can admit real half-weight switching: costs (0,3) and
(2,2) with repair floors (0,2) give worst scores
`max(0,3−2λ)` and `2`, which reverse order there.
No new empirical evidence or fitted weights, social causal result,
or test of Land's historical claim follows. Relabeling while keeping
the weight multiset fixed is the next robustness check.

[Registration](../configs/weighted-floor.json) ·
[Exact source, replay and proofs](../studies/archives/competition-purpose-cp288-weighted-floor.zip) ·
[Validation](validation.md) · [Next run](../prompts/288-next-research-step.md).
