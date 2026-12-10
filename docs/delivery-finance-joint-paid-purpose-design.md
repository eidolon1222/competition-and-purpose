# CP123: preregistered same-policy cash and paid-purpose test

**Design only.** No new mixed outcomes were calculated. CP122 retained
separate supports, so a favorable cash strategy and a favorable paid
add-on strategy might be different equilibria. This test will ask
whether **one** held equilibrium can actually pay for the purpose
seller's add-on with positive probability while that same seller has
at least as much expected final spendable cash as its rival.

## Held game and the comparison

The [machine lock](delivery-finance-joint-paid-purpose-design.json)
pins CP118's physical packets and information, CP119's order and
projection definitions, CP120's pure maximum-cash receipts, CP121's
preregistration and CP122's solved strata. Use the same 360 physical
settings (120 balanced credit and 240 endpoints), three arms and
1,080 arm rows. The purpose seller can be either A or B and has held
weight 1 or 3. Report both orientations; the resulting 864 arm rows
test the target. The remaining 216 cash-only rows are physical
controls, not tests of a designated purpose seller. Preserve
both vendors' underlying paid add-ons and cash even there.

Keep one slot, identical action opportunities, all paid filing fees
including losers, the held priority ticket and common tie rules.
Conditional on the public cue available at filing, sellers use
independent private Bernoulli draws that are independent of hidden
tape components. No new recommendation or correlating device.
Work sees `z,s`, never the rival filing or priority ticket; apply
maximum own objective, then maximum own cash, then the common
decline/base/add-on order. The cash-only seller can take every
physical action open to the purpose seller. Nothing is selected
from the equilibrium correspondence.

For a positive-mass window and one coherent policy, record:

- `D = E(C_purpose - C_cash)`, where each `C` is the CP118
  terminal work plus reserve wallet, in currency units. Filed and
  lost fees and actual settlement are already reflected; do not
  add utility or count a receipt again.
- `Q = P(purpose seller's add-on is actually paid)`. The packet
  must identify that vendor as winner, actual add-on action, and
  paid status, not merely a submitted or accepted application.
- Diagnostics `R = P(C_purpose >= C_cash)` and
  `J = P(add-on paid and C_purpose >= C_cash)`, same terminal
  path, plus the exact cash-tie/strict-win probabilities and
  the two physical cash and paid-add-on values. These do not replace
  the target `D >= 0` and `Q > 0`.

For the cash-only control omit the designated cash comparison
and qualifier and set designated-event probability to zero by
definition. A pure or mixed seller's goal weight is not cash.

## Windows, witnesses and outcome comparisons

The unconditional test is primary. Compare `z0` and `z1`
as prespecified credit slices. Each conditions on its own
positive mass but uses the **same policy** from the arm. Report
existence for `all`, for every active `z` under one policy, and
for the conjunction of these targets. Every-active-credit already
implies unconditional qualification by positive weighting under the
same policy; check that identity rather than counting a new effect.
A single active slice is a degenerate control rather than
cross-credit robustness. Retain the
four `(z,s)` and eight ticket windows solely as diagnostics; zero
mass is null, not nonfiling. Retain the policy probabilities by cue,
tapes and filing profiles, posterior weights, exact packet join, and
closure provenance. Reconstruct witnesses at the original scores
and compare both arms for every matched setting; never equate one
arm's policy to another's information set by dropping a cue.
Under a seller swap reverse priority and swap roles, not public bits.

Check **all**, **some but not all**, or **none** of the
equilibria, preserving empty/inactive and negative outcomes. Show
whether mixtures add qualification when no pure policy qualifies;
a pure completion cannot disappear when the equilibrium set expands.
Compare true versus placebo, placebo versus neither and true versus
neither separately. A difference in attainability is not a predicted
difference in behavior. True credit at a constant endpoint and neither
must agree after cue relabeling on all physical outcomes. Report
marginal success without joint feasibility, explicit cash ties,
and any disparity between expected and event-wise parity. Do not
import broader recurrence or survival language from the pure archive.

## Geometry and predeclared failure gate

At every active cue, a player's payoff with filing probability `p`
differs from abstaining by `p*d` and from filing for sure by
`(p-1)*d`, where `d` is the exact payoff gap conditional on the
other probability. Both deviations give closed polynomial inequalities.
The complete Nash set is the finite union of the original nonempty
strata. Each closure is contained in the complete closed set and
contains its source cell. Consequently the union of closures is
exactly that set. This does **not** make a point on the closure edge
attainable *within the original open stratum*. Keep its source flags
and confirm both inequalities on closures and exact original Nash
membership of eventual witnesses.

Before any new payoff projection, verify that each held cue cell
has at most one nonconstant filing probability. With one free
coordinate, every statistic is affine in it. A tuple of one cell per
active cue uses a single policy box. Its weighted outcome image is a
point, segment or (possibly degenerate) parallelogram in any
two-dimensional window. The other windows have different coefficients
but share those same coordinates. Preserve the union over cell tuples
rather than the overall hull. Feasibility uses rational linear
inequalities: first intersect with all needed cash half-spaces, then
maximize the minimum required paid probabilities via one common
lower-bound variable. Only a strictly positive maximum counts.
Necessity fails if there exists a violating policy; never combine
projection extrema from different policies. Keep and independently
replay attaining policies, including zero/strict boundary cases.

If a held rectangle genuinely has two free coordinates, retain its
exact multiaffine parametrization and stop a complete-result claim.
A corner hull is not a valid general fallback. For example, on
`[0,1]^2`, the map `((x+y)/2,xy)` has `(1/2,1/2)` in the
corner hull, but at `x+y=1` the real second coordinate is at most
`1/4`. Resolve with a separately verified exact affine reduction
or a preregistered, certified semialgebraic feasibility method.
Never discard the difficult cell or substitute a sampled result.

## Hand controls locked before the solve

All six controls are constructed, not outputs of the economic grid.
They test geometry, accounting or quantifiers, not an observed entry
equilibrium. In the first, the same policy yields two equal-mass
paths: purpose cash 5 versus rival cash 6 when it pays the add-on;
7 versus 6 when it does not. Thus `D=0,Q=1/2,R=1/2,J=0`.
It passes the expected target while **never** paying purpose on a
cash-parity path. Treating the two paths as separate credit windows
would fail the every-active-credit test.

In the disconnected control the only attainable `(D,Q)` pairs
are `(-1/2,1/2)` and `(1/2,0)`; each marginal succeeds but no policy
does both. A fake convex average would offer `(0,1/4)`. A third
control qualifies separately in both slices by switching between
policies but not under one policy. An all-abstain cash tie fails
the positive-paid requirement. A seller/priority mirror preserves
the first control's oriented values. The rectangle above catches
incorrect corner-hull logic.

## Verification to require and what it would mean

Before drawing new conclusions, replay all 1,480 CP120 pure policy
pairs including 1,426 strict flags. Rebuild the maximum-cash
receipt (index 1) including path count, recurrence mask, joint
mask and the canonical projection digest in all 15 windows.
Each CP120 fixed work choice must belong to CP119’s full
objective-maximizer set; it need not exhaust that set. CP120's known maximum-cash reference found paired positive paid
activity and unconditional expected parity for 2/120 primary
settings per arm and 0/240 endpoints, not a result for mixtures.
Its priority-averaged `(z,s)` comparison had no qualifying pure
case; an individual ticket was not such an average. Use the
machine lock and [implementation prompt](../prompts/123-next-research-step.md)
for exact inputs, independently assembled packet matrices,
exact feasibility checks and artifact budgets.

[Aumann's original correlation paper](https://www.ma.huji.ac.il/raumann/pdf/Subjectivity%20and%20Correlation.pdf)
is context for the strategy restriction; neither it nor the model
supplies field evidence. The strongest objection is that the work
selector, payoff knowledge, one slot and one-shot setting are held
assumptions. Even a positive joint outcome might average a cash
loss on exactly the paths that pay purpose, and it would not show
durable competition, growth, or recurrent purpose. This increment
does not measure behavior, prove a new Lean claim, establish novelty,
or decide Land's thesis.
