# Increment 007: partial delivery returns when choices can be mixed

In the [pure model](006-noisy-reputation.md), a discretionary partner
never supported both types delivering, and at high returns some
settings supported only no delivery. We kept the same actors,
costs and signal reports but allowed exact probabilities for delivery
and renewal. No one was assigned a probability of picking one
equilibrium over another.

## What changed

Positive discretionary delivery is attainable in **78 of 135** cases
with mixing, versus **34** with pure choices alone. The extra 44 cases
would have no positive delivery if one looked only at pure support.
Full delivery is still impossible under discretion, and zero remains
an equilibrium everywhere. The binding rule still supports full
delivery in 36 cases. In 37 settings every supported binding outcome
delivers more than every discretionary one; in 28, some binding
outcome delivers *less* than some discretionary outcome. This is not
a ranking of evidence institutions or a selection prediction.

## Worked example: not everything between zero and three quarters

With a half-purpose prior, a three-quarter hit rate, a one-quarter
false positive rate and renewal return 4, discretionary delivery
prevalence is exactly **{0, 1/4, 3/4}**. The binding rule supports only
**{1}** in this case.

- At zero, both types refrain and the partner does not renew.
- At one quarter, the material type refrains, the purpose type
  delivers half the time, and the partner renews after a positive
  report with probability 1/8. A positive report is exactly
  balanced between actual delivery and nondelivery, so the partner
  is indifferent there.
- At three quarters, the purpose type always delivers and the
  material type delivers half the time. The partner renews after
  every positive report and half of negative reports. Negative
  reports now imply exactly one-half probability of delivery.
  The material type is indifferent, while the purpose type strictly
  prefers delivery.

This explains why a single min/max range would mislead. One-half
prevalence, between zero and three quarters, is **not** supported in
this worked example. Across the locked discretionary grid, 78 cells
have disconnected prevalence sets. The code stores whole exact
regions, not frequencies rounded onto a grid.

## Evidence and limits

The [design](../mixed-reputation-model.md) gives the arithmetic and
region construction, and [validation](../validation.md) records the
checks. There is no data on what people actually do, no forecast of
which equilibrium is selected, and no explanation of why a partner
would pay for more accurate evidence. Even the binding benchmark
can put the partner at a loss.

The [next detailed prompt](../../prompts/007-next-research-step.md)
makes verification a priced option chosen before the actor acts.
It tests when buying better evidence is possible but not robust to
which continuation is played.
