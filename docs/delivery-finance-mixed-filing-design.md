# CP121: preregister independent mixed filing

**Design only.** No new solver, exhaustive result, Lean theorem or
empirical finding is claimed here. The exact [design lock](delivery-finance-mixed-filing-design.json)
pins the inputs, comparison geometry and hand checks before the solve.
[CP120](delivery-finance-tie-sensitivity.md) showed that a public placebo
could change which seller wins at a fixed filing count even under strict
pure filing. But a strict best reply is not a selection mechanism, and
non-pure behavior is not covered by that comparison.

## Hold the game fixed

Keep CP120's 120 primary and 240 credit-endpoint settings, its underlying
eight tapes (credit `z`, independent public placebo `s`, independent hidden
fair tie ticket `t`), its objectives and common action menu, work cash,
filing wallet, fee and payment rules. Use the same three arms: true
credit bit before filing, placebo before filing, neither before filing.
Discard zero-mass tapes. At work both bits remain observable; neither
the losing filing nor the priority ticket is observed. Use maximum
cash **only among own objective-maximizing work actions**, breaking any
remaining exact cash tie by decline/base/add-on. The two other work
rules remain named later outcome sensitivities, not extra primary stages.

Allow a vendor to choose a filing probability in each positive-mass
common prefiling cue. Both vendors have identical access to private
randomization. Their private draws are independent conditional on
that cue and contain no extra information about the underlying tape.
Different cue rows are choices at different information sets of a
one-shot game; this does not assert independent decisions across
firms in real markets, across counterfactual cue values, or over time.
Do not add private signals, a mediator, a correlated recommendation,
new payoff, exploration noise or a selection criterion.

## Exact solution geometry to implement later

For each cue `c` use the CP120 held transactions and locked terminal
continuation to write both vendors' payoff differences from filing
rather than abstaining against the rival's two pure actions:
`d_i(c,0)` and `d_i(c,1)`. The primary calculation should form these
by subtracting exact conditional expected terminal objectives from
the two-by-two matrix including losing fees, not by using rounded
notices or comparing only winners. Draws conditional on a cue give
the affine gap against a rival entering with probability `r`:
`D_i(c,r) = (1-r)d_i(c,0) + r d_i(c,1)`.

For each vendor partition its own filing probability into the disjoint
strata `{0}`, `(0,1)`, `{1}`. On these strata the gap against the other
vendor must be `<= 0`, `= 0`, `>= 0`, respectively. For each of the
nine pairs of strata, intersect each coordinate interval with the
constraint it must satisfy for the *other* vendor. Exact rational
root, endpoint and flag arithmetic gives an empty cell or a product
of two intervals, possibly points. Preserve an identically zero gap,
constant nonzero gaps, roots of either slope, and roots exactly at
0 or 1. Never create an interior solution by rounding a boundary.
Use a disjoint open/closed stratum representation: keep the exact
boundary point once in its own stratum, and never close an open
interval simply to make plotting easy. Report counts of nonempty
strata separately from sets or cardinalities of equilibria. All
active cues must be supported by the same collection of cue policies,
so the conditional cells combine by Cartesian product; an inactive
cue contributes no free coordinate.

In this particular ledger, CP120 suggests a separate exact oracle
`D_i(c,r)=g_i(c)(1-r/2)-e`, where `g_i(c)` is the conditional gross
award gain and `e` is the fee even if the vendor loses. It is not a
general identity for other allocation or wage rules. Check complete
two-by-two payoff matrices, coherent work choices, pure endpoint
support and undisturbed other-vendor payoff independently before
using this shortcut as a cross-check.

## Readouts frozen before solving

1. Preserve every arm and active cue, the two complete payoff matrices,
   exact half-open response cells, pure-support endpoints and strict
   endpoint labels. Save either an exact cell or its replayable
   compressed receipt. Be explicit whether a finite count is settings,
   cue cells, pure corners or nonempty descriptive strata.
2. On each active tape evaluate the four **joint filing events**
   with masses `(1-p)(1-r)`, `p(1-r)`, `(1-p)r`, `pr`. The unique
   filer wins; if both file, the held priority ticket chooses the
   winner. Retain the joint vector of filing identities, count and
   award identity conditional on the eligible observation; report
   no award separately. Do not separately optimize entries and then
   combine their moments as if both come from one policy.
3. For the first implementation, derive the exact **separate scalar
   supports** of expected filing count and each of the probabilities
   of zero, one or two filings or no award, for the unconditional
   and cue-conditional comparisons. Store means and the coherent
   joint tape recipe; do not claim independent scalar ranges form
   an attainable joint rectangle. Each scalar is multiaffine on a
   rectangular support cell; use rational limits at cell corners,
   distinguish infimum/supremum from attainment, and merge precise
   interval unions. Boundary inclusion can occur along a flat face
   even when its corners are open. Either implement exact attainment
   by checking faces or use the compact complete equilibrium set
   together with proof that its endpoint values are retained; do not
   silently close incomplete strata. Use the same response-cell
   descriptor for any cash/delivery readout in a later increment.
4. Compare supports with both arms nonempty, use the same underlying
   tape probabilities, and retain nulls rather than interpreting them
   as no demand. No cause, prevalence, mixed versus pure probability
   of selection, or interpretation of seller purpose follows.

## Hand checks, fixed in advance

**Averages and award shares can hide different entry patterns.**
At work cash 3, advance fee 1/2, filing fee 3/2 and cash-only
weights (0,0), each vendor's gain against a rival filing with probability
`r` is `1/2-r`. At each cue the complete equilibrium set is
`(1,0)`, `(0,1)`, and `(1/2,1/2)`. Unrestricted pure placebo
rotation takes opposite pure corners on the two equal-mass public cues;
there is exactly one filer each time, unconditional award probabilities
are (A=1/2, B=1/2, none=0). Independent half/half at a cue has an
expected one filing too, but filing count distribution (zero=1/4,
one=1/2, two=1/4), award probabilities (A=3/8, B=3/8, none=1/4).
**Conditional on an award**, the winner split is half-half in both.
Do not state the unconditional award rates are the same.

**Empty strict support is not absence of equilibrium.** At work cash 2,
zero finance fee, filing fee 3 and weights (3,0) under the balanced
credit prior, the purpose seller's gross award gains are 2 and 4;
the cash-only seller's is 2. At a blind or placebo cue the cash seller
strictly stays out for all rival probabilities, and the purpose seller
is indifferent at that boundary, giving the whole set
`[0,1] × {0}` per positive cue. Under the true cue the unique pairs
are `(0,0)` without credit and `(1,0)` with credit. The blind uniform
`(1/2,0)` can match aggregate expected filing and the unconditional
filing-count distribution but not filing conditional on credit.
The two constant real-notice endpoints must instead match neither
exactly after renaming the single cue.

**No differences are possible in a degenerate filing control.**
Work cash 3, advance fee 1/2 and filing fee 3, weights (0,0):
both have gain at most `2-3=-1` under every rival mix. All three arms
have a unique all-abstain continuation, identical no-award and filing
distribution on every active tape. The positivity of filing costs does
not imply work opportunities or observed take-up.

## Evidence boundary and stopping rule

A public signal coordinates decisions conditional on a common cue;
independent private coins allow within-cue mixed Nash strategies.
Neither picks an equilibrium. [Nash, *Non-Cooperative Games* (1951)](https://www.jstor.org/stable/1969529)
is the foundational equilibrium concept; see also [Aumann (1974)](https://www.sciencedirect.com/science/article/abs/pii/0304406874900378)
and [Cass and Shell (1983)](https://www.journals.uchicago.edu/doi/abs/10.1086/261139)
for related extrinsic signals and coordination. These are theoretical
references, not evidence that vendors toss independent coins or coordinate
on public information. No claim of novelty or result about Land is warranted.

Strongest objection: independent mixing and common knowledge of
the model's payoffs are assumed, and many observable averages may be
consistent with different selection rules and information structures.
One-shot entry and held work do not establish sustainable purpose over
time. Stop or narrow the implementation if exact pure endpoint
replication fails, a zero-slope or endpoint case is unrepresented,
the independent checker disagrees, or the pre-existing regression
and resource caps cannot be met. This preregistration makes no claim
about eventual additional mixed-support differences across the grid.

[Next: build the exact cue-wise response sets](../prompts/121-next-research-step.md).
