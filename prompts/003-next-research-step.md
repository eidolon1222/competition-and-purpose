# Continuation 003: can a useful commitment be copied without the purpose?

## Recover and verify

Continue eidolon1222/competition-and-purpose with the SofiyaGithub
connection authenticated as eidolon1222. Check remote head, open
research branches and the active checkpoint. Read AGENTS.md,
docs/advisory-protocol.md, docs/validation.md, the increment 003 update
and proportional-purpose protocol. Reproduce the prior outcomes and
proof audit. Never force-push, overwrite concurrent work, change access
or contact other people. Keep the existing hourly workflow; do not
create a duplicate. Stop if the pinned build or authorized write path
is unavailable; report which one.

## The question

The allocation assays measure a cost but give agents no opponent.
Move to the smallest explicit interaction with a common means of
commitment. Can a joint project make purpose-compatible cooperation
pay, and can a money-oriented rival copy everything that pays without
delivering the extra purpose? Distinguish evidence that a technology
induces cooperation from evidence that the extra purpose matters.

**Strongest objection before seeing the grid:** enforced cooperation
might exist only because we gave the game a contract technology with
exogenously perfect monitoring and funding. And a money-oriented
planner might copy the profitable commitment and omit any separate
costly delivery. Neither success under strong enforcement nor failure
in a setup that mechanically decouples delivery warrants a general
claim about motives or against Land.

## First interacting mechanism

Two identical material endowments and a one-shot simultaneous action
choice: contribute C or withhold D. Start with the explicit material
payoff matrix (C,C)=(3,3), (D,C)=(5,0), (C,D)=(0,5), (D,D)=(1,1).
Interpret it as a stipulated two-person project, not measured profit.
There are two stages with public offers before the simultaneous actions.

1. Simultaneously choose no offer or the common deposit contract.
   Activation requires both to choose it and both to finance the
   deposit L and the activation fee c from current endowments.
   No resources magically appear to cover the deposit. Failed matching
   uses the uncontracted stage game. Baseline has no submission fee;
   test a separately labeled nonrefundable reservation fee r.
2. On activation each pays c and posts L. The deposit is refunded unless
   a withholding decision is detected, in which case it is forfeited
   to a passive sink, not the other player's revenue. Start with exact
   detection, then retain explicit hit probability p and optional false
   positive probability f. Use exact expected payments with risk-neutral
   material preferences and document which risk and commitment channels
   are absent. A fee paid to nowhere is not a welfare calculation.
3. Give both objective types exactly the same choices, information,
   prices and deposits. The first purpose benchmark is behavioral:
   a purpose actor puts a stated value on contributing to the project.
   In a separate layer let either type fund an optional, measurable
   costly public delivery only after the project stage. It initially offers
   no financial or reputation payoff. A public-delivery type may value
   it, but a resource maximizer can omit it. Do not equate intrinsic
   utility with material resources, or interpret this intentionally
   decoupled control as a general impossibility result. Do not add a
   compensating benefit by type label.

## Analytical and computational targets

Before main results, derive the action-stage deviation conditions.
For material-only preferences with symmetric deposits, compare C vs
D separately against C and against D. In the baseline with perfect
monitoring, the deposit must offset respectively 5−3 and 1−0.
At equality preserve ties. With errors, check the exact differential
(p−f)*L; verify that a high raw hit rate does not ensure a net incentive.
Report the fee/participation boundary versus uncontracted outcomes
and the affordability constraint independently of the incentive.

Enumerate complete contingent pure strategies or perform an
independently checked backward-induction enumeration retaining all
credible continuation selections, including equilibria with no
activation. No-offer/no-offer must not be discarded just because
mutual activation can be better. If the full model needs mixed
equilibria, report which support is unresolved or solve exact
2×2 subcases; never substitute arbitrary tie breaking. Include
resource-oriented copies and deviations with the same technology.
Separately name utility, resulting cash and public delivery in outputs.

Lock a small integer/rational grid before inspecting main results:
deposits bracketing 1 and 2, fees bracketing the net mutual benefit,
insufficient endowments, perfect evidence, an exact tie under degraded
evidence, a false-positive case, and the optional submission-cost
sensitivity. Identify controls in which the outsider never delivers
public output even though contractual cooperation works, and in which
the best response is not to contract. Preserve all counterexamples and
multiplicities rather than drawing a single equilibrium picture.

## Verification and readout

Implement Python finite exact enumeration and an independent deviation
oracle without production payoff helpers. Include prepared test cases
for forfeiture, nonactivation, ties, equal opportunity, and pure
equilibrium selection sensitivity. Lean should formalize the small
deviation identities and strict-vs-weak thresholds, not claim to verify
the whole solver. Retain all allocation/storage/proportional regressions.
Document, visualize and independently review exact evidence; inspect
GitHub Actions for the actual published commit.

Contrast this design with [Tennenholtz's program equilibrium](https://doi.org/10.1016/j.geb.2004.02.002):
our escrow is a costly explicit institution with evidence and budget
constraints, not a general calculation with mutually inspectable programs.
Check other primary commitment literature before a novelty claim.
No empirical fit, evolutionary stability, or general theorem about
self-improvement follows. Separate the primary text, model definitions,
Lean, exact game outcomes and empirical claims.

Write the new protocol, one reproducible worked example, strongest
remaining objection and a detailed next prompt. Update the prompt index,
roadmap, README and validation. Recommend carefully testing where
purpose-linked delivery actually affects the partner or production only
after understanding the copyable baseline. Do not start a population model
during this increment.
