# Increment 006: when a valuable reputation stops distinguishing behavior

The [previous model](005-voluntary-renewal.md) let the partner see
delivery directly. Now the partner sees only a noisy report and
decides whether to renew based on what it thinks actually happened.
We hold the prior, material return from renewal, and signal accuracy fixed to
compare that choice with a binding rule: renew on positive reports,
decline on negative ones.

## Worked example

Half the actors are purpose-motivated. A positive report occurs for
three quarters of deliveries and one quarter of nondeliveries.
If only the purpose type delivers, the partner's probability of a
real delivery is 3/4 after a positive report and 1/4 after a negative
report. Renewing only after a positive report is then in the partner's
interest.

At a renewal return of 1, delivery raises the chance of renewal by
one half, bringing the material actor an extra half-unit, too little
to pay the unit cost. The purpose type values delivery by another 3/4
and does deliver. That is a credible separating outcome, but even
here both types refraining is also supported under discretion.

At a return of **3**, the material type would copy a separating
purpose type. If both types delivered, both reports would then
come from deliveries, so a discretionary partner would renew
after either report. Any actor can save the dollar by deviating
to no delivery without changing renewal. The **only pure discretionary
outcome at this setting is no delivery**. Under the binding rule the
partner still renews only on positive reports, so both types deliver.
This says nothing about whether a partner will accept that rule.

## Exact results across the locked grid

- Discretion admits both types refraining in all 135 cases; 34
  additionally support purpose-only delivery. No case supports
  material-only delivery or both types delivering under discretion.
- Binding renewal after a positive report supports both types
  delivering in 36 cases. Its support contains a negative
  expected payoff for the partner in 82 cases, and every supported
  outcome has a negative partner payoff in 78. At zero return in
  the worked example both types refrain, but the binding receiver
  still renews on a quarter of the reports and loses 1/4 in expectation.
- Positive is only the name of a report. On the reversed-evidence
  cases a discretionary partner can correctly renew on a **negative**
  report; the binding rule cannot take that response.

The [complete artifacts](../../examples/reputation/) retain exact
signal posteriors, ties, sender deviations and partner payoffs.
These are counts of support across predeclared cases, not predicted
frequencies or measured reputational effects.

## Strongest limitation

Pure policies exclude people or firms that sometimes deliver.
The analysis does not show that discretionary renewal eliminates
delivery at high returns once mixed choices are allowed. The
binding arm also assumes a real enforcement mechanism, and some
of its gains in delivery lean on a rule the partner would not
want to follow. This is a finite conditional comparison, not
evidence of actual motive, welfare, or evolutionary survival.

[Design and accounting](../noisy-reputation-model.md) ·
[Validation](../validation.md) ·
[Next detailed prompt: exact partial pooling](../../prompts/006-next-research-step.md)
