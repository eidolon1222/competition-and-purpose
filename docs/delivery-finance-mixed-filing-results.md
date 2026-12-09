# Mixed filing with independent private choices

The [CP121 design](delivery-finance-mixed-filing-design.md) specified a game. CP122 solves it. Two vendors can each pay a filing fee for a chance at one order. A common cue can tell them whether credit is available, convey an irrelevant public bit, or convey nothing. Within each cue, filings are independently randomized. Every applicant pays, including the loser. The winner chooses the work that best serves its own objective and uses cash to break objective ties. The unrestricted and minimum-cash work choices remain the [CP120 sensitivities](delivery-finance-tie-sensitivity.md).

## What changed when private mixing was allowed?

Across 120 primary and 240 endpoint settings there are 1,080 disclosure-arm records. Of these, 216 admit a policy with an interior filing probability, including 24 with a continuum. All 1,480 CP120 pure policy pairs reappear, including its 1,426 strict pairs. The 1,560 active cues have 14,040 candidate stratum pairs and 2,176 nonempty ones. Taking products across cues gives 2,064 nonempty policy cells. A single cell can contain infinitely many equilibria.

| First arm versus second, 120 primary settings | Identical count supports | First strictly lower | First strictly higher | Different, nonseparated | Identical no-award supports |
| --- | ---: | ---: | ---: | ---: | ---: |
| True credit vs. public placebo | 102 | 6 | 2 | 10 | 102 |
| True credit vs. neither early | 102 | 6 | 2 | 10 | 84 |
| Public placebo vs. neither early | 116 | 0 | 0 | 4 | 98 |

Each comparison uses sets of possible expected filing counts. A strict order holds for every pair of values across the two sets. The real notice can encourage or discourage entry depending on the setting. The public placebo changes the set of possible no-award probabilities in 22 primary settings. All 240 constant-credit endpoints match the no-notice arm after relabeling its single active cue.

## Three checks a reader can reproduce

* With work cash 3, finance fee 1/2, filing fee 3/2 and cash-only vendors, the payoff gain from filing is $1/2-r$ against rival probability $r$. Each cue supports exactly $(1,0)$, $(0,1)$ and $(1/2,1/2)$. Alternating the pure assignments on a fair public cue gives exactly one filer and award probabilities $(1/2,1/2,0)$ for A, B and nobody. Independent halves produce counts zero, one and two with probabilities $(1/4,1/2,1/4)$ and awards $(3/8,3/8,1/4)$. Both policies average one filing. Among orders actually awarded, each vendor gets half under both policies.
* With cash 2, zero finance fee, filing fee 3 and weights (3,0), the purpose vendor earns gross award gains of 2 or 4 depending on credit. The other vendor earns 2. At balanced credit the blind and placebo cues support the full edge $[0,1]\times\{0\}$. A blind half-filer matches the aggregate counts of filing exactly when funded. Conditional on credit its filing probability stays one half, while the informed vendor moves from zero to one.
* With cash 3, finance fee 1/2, filing fee 3 and weights (0,0), even a sole applicant loses one unit in expectation relative to abstaining. Both abstain on every cue. Expected filings are zero and the probability of no award is one.

## Exact evidence and scope

The [archive](../studies/archives/competition-purpose-cp122-mixed-filing.zip) contains the nine-cell descriptors (including empty cells), conditional payoff matrices, separate scalar support unions, the policy-to-event replay, and an independent checker. The matrix calculation uses CP118's held wallet transactions. For each strictly positive cue it subtracts terminal utilities at both rival pure actions. A filing probability of zero, between zero and one, or one requires respectively a nonpositive, zero, or nonnegative gap **at the rival's coordinate**. The resulting two constraint intervals form a rectangle. Cues can be optimized separately because a deviation can change just one positive-mass cue. All policies on the product of those cue supports are equilibria of this specified filing stage.

On each rectangle a scalar is a continuous bilinear function, so its closure extrema lie at corners and its image is an interval. An extremum in the relative interior of a face requires every incident vertex to have that value (a convex combination with positive weights). Testing each included face handles excluded corners. Across cues the independent policy coordinates give weighted sums of scalar sets. The archive retains holes and endpoint inclusion. Its seven scalar projections do not specify simultaneous values. The event command uses one common policy for awards, filing counts and actual terminal transactions.

The independent checker derives the gross award gain from operating costs, settlement and the vendor's objective. It reconstructs both matrices, partitions at exact roots, checks face attainment separately, and compares every cell, pure policy, mirror and endpoint. The eight accompanying Lean declarations concern the local sign conditions, flat edge, fair ticket and small counting examples. They do not connect the Python implementation to the Lean kernel. The strongest objection is equilibrium selection: observing an average does not reveal who coordinated, whether anyone privately randomized, or what motive the sellers had. These one-shot results measure neither repeated reinvestment nor real market survival.

Replay using `python studies/verify.py python` and `python studies/verify.py lean` with Lean 4.19.0. The archive's execution notes give the fast stand-alone commands.
