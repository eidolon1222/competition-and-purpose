# CP120: strict filing can rotate winners; work ties drive most parity cases

**Exact finite model results, not measured behavior.** CP119's shared random
cue could change which vendor gets the award even when the expected number
of applicants did not change. CP120 separates that finding from two kinds
of indifference: barely profitable filing and equally valued ways to do
the work. The first is not necessary for most rotations; the second is
important to the model's paid-purpose result.

## Frozen comparison

The [lock](delivery-finance-tie-sensitivity.json) pins the successful
[CP119 run](https://github.com/eidolon1222/competition-and-purpose/actions/runs/48356034892),
its source and exact inputs. This analysis uses its same 120 primary and
240 endpoint settings, eight weighted tapes (credit `z`, placebo `s`,
hidden fair priority ticket `t`), three disclosure arms, budgets, fees,
objectives and feasible work. Both bits are visible at work regardless of
the filing arm, but priority and the other vendor's filing decision are
not. There is one action per winner and signal pair.

First hold work fixed to the set of actions that maximize own cash plus
one's weight on a paid add-on. Keep all those actions, keep only the
highest-cash action, or keep only the lowest-cash action. Both secondary
rules give the same fixed final priority to decline, base, then add-on
and never override a strict objective ranking. Minimum cash is an
adversarial sensitivity check, not a behavioral theory.

Separately, a strict filing pair must have a positive payoff difference
against flipping each vendor's action on each active cue. This filters
the weak pairs after the same opportunity set is solved. In this ledger
a work tie changes neither the winner's objective nor the nonwinner's
payoff. Thus the weak and strict filing masks, margins and award schedules
are identical across the three work rules, including after deviations.
The filters are not a model that eliminates the filing action or makes
an indifferent firm stay out.

## How many award differences survive?

| Matched settings | Weakly different placebo/no-cue award sets | Still different under strict filing | Equal under strict filing | Cannot compare: an empty strict set |
| --- | ---: | ---: | ---: | ---: |
| 120 primary | 26 | 22 | 2 | 2 |
| 240 credit endpoints | 46 | 42 | 2 | 2 |

Every surviving difference has the **same support of expected filing
counts** on both sides, across all work rules. No previously equal
award-set comparison becomes different with both strict sets nonempty.
The real credit signal still strictly lowers the supported expected counts
in 6 primary settings and raises them in 2 relative to placebo or neither;
108 are equal and 4 are null instead of the weak solve's 4 nonseparated
differences. At all 240 endpoints, the real (now constant) notice and
neither match, allowing for the different label of a single active cue.
The audit finds 1,480 weak pairs, 1,426 strict pairs and 74 exact zero
vendor/cue deviation gaps across weak pairs. Each arm has two empty strict
rows in each pass. Empty does not count as zero filings.

**Worked strict rotation.** Give two cash-only vendors 3 units of work
cash and set the filing fee to 1.50. An award's operating gain is 2:
filing alone is better than abstaining by 0.50; challenging a filer
is worse than abstaining by 0.50 because it gives only half the award
chance. On either public coin value, both are strictly best responding
when only one files. A can file on 0 and B on 1, or vice versa, with one
filing on every tape. With neither bit known before filing, either can
be the constant winner, but that same rotation is not possible. No
filing margin is zero and both vendors strictly prefer base work.
Without a public coordination device neither rotated outcome is selected
by the model; with it the two constant assignments still also survive.

**Worked filing boundary.** With opening cash 2, no financing charge,
filing fee 3 and weights (3,0), the purpose seller's award gain is 2
without credit and 4 with credit. The placebo and neither leave a mean
gain of 3, making it indifferent between never and always filing.
Both actions are weakly supported, and the placebo also supports
filing on just one cue. Those two arms have empty strict support;
the true credit cue still strictly supports filing only when funded.

## Work tie sensitivity is different from filing sensitivity

For each primary disclosure arm, a policy with positive paid add-on
delivery and same-pair cash at least as high as the rival's, in the
unconditional average, exists in **10/120** settings under unrestricted
work; that falls to **2/120** under maximum cash and **4/120** under
minimum cash. At credit endpoints the comparison is **14/240, 0/240,
0/240** per arm. These counts are the same in the corresponding strict
filing analysis. The paid-purpose/cash-parity readout never qualifies
in any priority-averaged joint `(z,s)` cell under any rule. Individual
tickets are not joint averages; their results are preserved separately.

For example, with opening cash 3, advance fee 0.50, filing fee 1.50 and
weights (1,0), a sole purpose filer has 6.50 after base work and 5.50
after add-on; its rival has 6 either way. Adding the purpose value of 1
makes both private scores 6.50. The unrestricted policy can use the
two observed bit values to deliver the add-on half the time and tie
the rival on average. Maximum cash chooses base and delivers no add-on;
minimum cash chooses add-on, but falls short on cash. Neither change
affects filing. By contrast, at opening cash 2, advance fee 0.50,
filing fee 2.25, weight 3 and available credit, the funded add-on is
uniquely optimal and survives both cash tie rules.

## Evidence and how to verify

[Exact archive](../studies/archives/competition-purpose-cp120-tie-sensitivity.zip):
1,080 arm rows, every supported pair's signed gap per seller/cue,
tape-wise awards, and three policy-specific digests of all 15
cash/delivery projections. Each projection comes from one coherent
work vector and same pair, never separate optima for cash and purpose.
The independent checker constructs terminal payoff matrices and
single-cue flips rather than using the production thresholds, then
reproduces all rows including active states, exact gaps, work masks, cash
and recurrence. The separate Lean file checks eight local claims including
strict solo filing, the two work cash tie directions, preservation of a
strict work optimum and invariance of ticket-weighted gaps. Lean does not
prove the full Python enumeration or these aggregate counts. Run
`python studies/verify.py python` and `python studies/verify.py lean`
with Lean 4.19.0; the archive includes standalone reproduction instructions.

**Strongest objection:** strict best responses do not choose an
equilibrium. The shared cue must be commonly understood, and tied work
may respond to bits that vendors would ignore in practice. The cash
tie rules are unmeasured. The analysis does not estimate take-up,
market shares, actual firm survival, or a verdict on Land. This is a
finite illustration of familiar extrinsic information and correlation
mechanisms, not a novelty claim or empirical evidence. See [Aumann
(1974)](https://www.sciencedirect.com/science/article/abs/pii/0304406874900378)
and [Cass and Shell (1983)](https://www.journals.uchicago.edu/doi/abs/10.1086/261139)
for related theory, not a result about these vendors.

[Next: lock and audit a comparison that admits mixed filing](../prompts/120-next-research-step.md).
