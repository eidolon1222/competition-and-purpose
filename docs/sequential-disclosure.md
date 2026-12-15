# CP296: choose the report that can still change a bound

The [frozen CP295 audit](frozen-disclosure.md) starts with a five-report panel
and knows the baseline maxima for both schedules. Ranking omitted reports
by their highest modeled cap helped sometimes, but it can waste an
observation on a high cap that cannot move either schedule's maximum.
CP296 compares that rule and lower index against a sequential alternative.
At each step, the sequential rule sees only the given caps and the
values of reports already disclosed, then buys both exact schedule losses
for one new report. It must spend the same 1, 3 or 5 extra purchases.

Per schedule, the current upper bound is the larger of the sampled
maximum and the largest omitted cap. The **potential drop** for an
omitted report is the difference to the corresponding bound without that
report's cap, floored at zero. A cap tied for highest cannot reduce that
bound on its own. Rank reports by larger potential drop, combined drop,
larger excess over the sampled maximum, combined excess, then lower index.
Excess provides a fallback for tied leaders; the rule does not predict
the outcome of revealing a report. Census outcomes never enter the
selection rule, and bounds are compared at the same nested prefixes.

The primary tier uses the same sharp-three caps as CP295. The
support-only tier supplies the same support-wide upper bound at
every report and never uses the sharper caps in its decisions.
Both start with modeled alternate-loss envelopes built from the true
synthetic marks and stock and all baseline losses. Neither tier is
a recipe for building a genuinely blinded audit. Marginal bounds
combine into a conservative box, not a set of jointly attainable
completions. This is a finite comparison, not empirical calibration
or new evidence about Land.

## Exact finite results

For 51,072 positive-weight pairs, the five-report screened baseline
left 10,272 undecided. The table gives newly certified exact zeros
relative to that baseline. None of the three policies certified any
of the census's 624 negative or 460 positive effects.

| Extra reports | Frozen index | Frozen maximum cap | Sequential | Sequential strictly contained the frozen-cap box |
| ---: | ---: | ---: | ---: | ---: |
| 1 | 0 | 64 | 192 | 176 |
| 3 | 0 | 168 | 376 | 336 |
| 5 | 0 | 376 | 508 | 172 |

Every gain was in the conditioned basis. At five extra reports the
sequential rule left 9,764 unresolved, versus 9,896 for frozen caps.
Another 24 matched pairs had crossing boxes rather than containment:
the sequential lower endpoint improved while its upper endpoint
worsened. Eight of these were narrower and 16 tied in width, so
width alone would obscure this tradeoff. Each policy still missed
every maximizer of at least one schedule in 96 comparisons at each
budget. The support-only tier gave identical selections and boxes
across all policies and certified no additional zeros.

The one-draw advantage cannot come from sequential feedback.
It comes from using the five already revealed observations and
prioritizing a cap that could change an endpoint, not ranking
its absolute size. The multi-draw comparison mixes that score
change with feedback; it does not isolate a value of adaptation.

## Worked case and tradeoff

For conditioned odd versus even at weight 1/2, in the separate
scope with true mask 1,049,088 and removal 512, the prior paired
box is [−8,0]. With one extra report, the frozen cap rule chooses
2 and leaves [−8,0]; the sequential score chooses 21 and certifies
[0,0]. Same observation budget, different potential effect on the
upper end of a schedule's maximum.

For conditioned lower versus upper, same scope, mask, removal and
weight, the prior paired box is [−8,6]. At five extra observations
the frozen cap rule buys 4, 5, 7, 20, 21 and gives [−4,2]. The
sequential rule buys 20, 21, 18, 4, 5 and gives [0,6]. These boxes
have the same width and both contain the true shift zero. The first
retains a negative possibility; the second retains a larger
positive possibility. Neither dominates.

## Verification and cost

The full run retained all 63,840 pairs and verified the parent CP295
result bytes unchanged. The two tiers produced 638,400 adaptive
draws, 11,491,200 modeled adaptive candidate-score opportunities and
1,149,120 policy/budget arms. A literal oracle independently checked
2,880 predetermined pair-tier inputs, including the sequential choice
path and interval corners. These are counts of algorithmic work,
not elapsed time or new source measurements. The screened tier
inherits CP295's 3,891,268 plain, 2,885,568 weighted-reference and
15,082,968 candidate gross cells; the support-only decisions use
none of the sharper cap rows. The executable replays the screened
ancestor for provenance regardless.

Eight focused Python checks exercise ties, information order and
nesting. Eight Lean 4.19.0 declarations verify sound upper and
lower bounds, distinct charging and the potential-drop bound.
They do not prove observed superiority. Re-run
`python studies/verify.py python --archive-shard latest-observe`
and `python studies/verify.py lean`.

[Registration](../configs/sequential-disclosure.json) ·
[Archive](../studies/archives/competition-purpose-cp296-sequential-disclosure.zip) ·
[Validation](validation.md) · [Next run](../prompts/296-next-research-step.md).
