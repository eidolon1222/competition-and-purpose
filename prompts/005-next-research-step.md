# Continuation 005: can private motives sustain noisy reputation?

## Recover and verify

Continue eidolon1222/competition-and-purpose with only SofiyaGithub
authenticated as eidolon1222. Check main and any unmerged checkpoint
before work. Read AGENTS.md, the advisory protocol, validation,
docs/voluntary-renewal-model.md and the previous research update.
Reproduce the exact published grid; preserve old models. Never
force-push, undo concurrent changes, alter access or contact other
people. Preserve the active execution lock and one scheduled workflow.

## Research question and strongest objection

Under perfect observation a return to delivery can induce the
material and purpose objectives to behave identically. When a
partner instead sees noisy evidence and decides whether to renew
based on the actual likelihood of delivery, does both-types
delivery remain credible? Can making the evidence more precise
create or eliminate a pure equilibrium? The key objection is that
a fixed reputation premium assumes what we want to explain.
Here renewal is valuable only if the partner's Bayesian response
makes it so. A second objection is that the restriction to pure
strategies can omit an important partially pooled equilibrium.
Report its absence from scope, not nonexistence of such equilibria.

## A bounded experiment to declare before results

- Nature assigns focal type P with common prior π strictly between
  zero and one, otherwise M. The focal actor knows its own type
  but the partner never sees it. Both can afford D at cost 1,
  and value own delivery at v_M=0 or v_P=3/4 (not a cash receipt).
  Delivery and no delivery are the same feasible actions for both.
- The partner observes signal + or −. Let h=P(+|D), f=P(+|N) with
  0<h,f<1. Use interior values in the main experiment so every
  signal is on path under every candidate pure type policy. Every
  signal's action posterior is calculated from the prior **and**
  the hypothesized actions of both types; do not use prior π as
  action prevalence except when the policy implies it.
- On renewal the partner earns +1 if the actor delivered, −1 if
  not; decline yields zero. At each signal compare exact expected
  surplus with zero. Keep both choices at zero. Optimize each
  actor type against a fixed partner signal-response policy when
  testing a deviation, not against a freshly recomputed posterior
  for that single deviation. Material renewal return r≥0 is the
  same after either true action. This isolates return from the
  partner's response, not a different external reward to each
  type. Treat r and the surplus scale as assumptions.
- Enumerate four deterministic type policies, and every credible
  deterministic partner response to both signals given each policy.
  Keep a policy only if each type has no profitable unilateral
  action deviation before the signal. Write all exact posteriors,
  partner incentive signs, actor margins, ties and feasible public
  histories. Separate pure Bayesian consistency from any assumption
  about equilibrium selection. A player with zero type probability
  is not in this experiment.
- Compare a separate committed receiver control: the same publicly
  offered binding mechanism renews after +, declines after −
  even if not ex post optimal. Label it a different institution,
  with no proof the partner will commit. Keep its payouts and
  partner expected loss alongside outcomes. Include equal
  likelihoods as a control, and if testing reverse evidence,
  do not disallow renewal after − by definition.

Suggested small ranges: π∈{1/4,1/2,3/4}; (h,f)∈{(3/4,1/4),
(2/3,1/3),(1/2,1/2),(1/4,3/4),(9/10,1/10)}; r∈{0,1/4,
1/2,1,3/2,2,3,4,5}. Preserve all cells. At π=1/2 with
(h,f)=(3/4,1/4), a separating candidate that has P deliver and M
refrain gives action posterior 3/4 on + and 1/4 on −. Discretionary
renewal then yields an action reward gap of r/2 before the expense;
the candidate must meet both types' inequalities. In contrast,
if both types deliver then renewal is valuable after either
signal in the interior model, eliminating differential incentives.
Verify rather than assume the resulting support and compare the
binding receiver control. The perfect-signal boundary may need an
off-path belief treatment and is explicitly not in the primary grid.

## Verification and report

Use exact fractions throughout. Implement an independent oracle
that builds the four type policies and joint signal/action masses
from scratch. Check both Bayes denominators, legitimate ties,
zero information, reversal, and a committed receiver willing to
renew after a losing signal. Try Lean bridge statements about
Bayes-sign classification with positive denominators and pooling
under common interior evidence; label them as conditional, not a
full equilibrium/solver proof. Inspect primary work on preference
observability and signaling, including the references already
cited in the renewal protocol, before claiming novelty. No empirical
or evolutionary inference follows. Do not ignore a negative result.

Document the exact example, strongest objection, numeric and symbolic
results, complete grid and proof/test boundaries. Independently
review exact staged files, verify the hosted Python and Lean jobs for
the published commit, and keep a durable branch if main changed.
Save the next detailed prompt, update the index, and continue
without repeating a finished increment.
