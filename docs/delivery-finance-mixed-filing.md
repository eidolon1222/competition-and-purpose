# CP122: exact private mixed-filing support

**Result in the frozen model, not an empirical finding.** An unrelated
public bit can change the possible **distribution** of filings even
when it does not change the possible **average**. It does so without
changing the conditional payoff matrices. CP122 executes the
[preregistered CP121 comparison](delivery-finance-mixed-filing-design.md)
without changing any money, work menu, observer, tape mass or
equilibrium selection.

## What was solved

The same 120 balanced-credit and 240 credit-endpoint settings were each
run with early credit, early independent placebo, or no early cue.
Both vendors can privately randomize their filings independently
conditional on the early common cue. The hidden priority tie ticket
stays fair and independent. Work observes both public bits but not the
losing submission or ticket. Work first maximizes own objective, then
cash, then uses the existing common work-action ordering. Neither
seller gets a larger opportunity set or a new signal.

On each of the 1,560 positive-mass cue rows, form two complete terminal
objective matrices from the held ledger, including the fee paid by a
losing entrant. For each of the nine pairs of own strata (abstain,
strictly interior probability, sure filing), intersect with the
opponent's affine gap sign required at that stratum. The result is a
union of disjoint rectangles with rational endpoints and explicit
open/closed flags. Empty cells disappear; a flat gap may leave an entire
interval. The 2,176 nonempty rectangles are **descriptive strata,
not a count of equilibria**. The equilibrium policy uses one pair of
probabilities per active cue, with no free coordinates for inactive cues.

The pure restriction reproduces all 1,480 weak and 1,426 strict CP120
filing pairs, including the signed margins used to distinguish zero from
strict improvement. A separately built monetary matrix and root-partition
oracle agrees on all 1,080 complete rows. All 240 constant credit
endpoints match the no-early-cue control, with only the constant cue label
renamed. Swapping the vendor roles swaps the meaning of the priority bit.
No arm lacks pure support; an arm without strict pure support is not
classified as no demand.

## Separate scalar supports

For each modeled outcome variable, project each cue's complete response
set onto that single scalar. The Nash inequalities are closed (each
player must earn at least either endpoint deviation payoff). Closing
a nonempty descriptive stratum therefore adds only points already in
the complete equilibrium set. The implementation checks every closure
corner against the exact inequalities. Multiaffinity bounds the scalar
at corners, and continuity on the closed rectangle fills the interval
between them. Keep the union rather than its hull. Unconditional sums
combine compatible per-cue choices using their positive tape weights.
This argument gives exact **separate scalar sets**, not per-open-cell
attainment or a joint rectangular range.

| Matched unconditional comparison | Balanced credit (120 settings) | Credit endpoints (240 settings) |
| --- | --- | --- |
| Placebo vs neither: different no-award support | 22 | 42 |
| Of those, same expected-filing support | 18 | 42 |
| True credit vs placebo: all expected counts strictly lower / strictly higher | 6 / 2 | 0 / 0 |
| True credit vs placebo: same expected-count support / different but not strictly ordered | 102 / 10 | 240 / 0 |

No award is exactly the same event as zero filings here; the other
retained scalar sets are expected filings and the probabilities of
exactly one and exactly two. “All lower” and “all higher” require
strict separation of complete sets. Different nonseparated sets are
not called a robust directional effect. The 18/120 result does not say
that exactly 18 real settings would change, or that a public placebo
necessarily shifts behavior.

## Worked example: one expected filing hides 1 in 8 no awards

With work cash 3, finance fee 1/2, entry fee 3/2 and cash-only
objectives, each vendor's gain from filing is 1/2 minus the opponent's
filing probability. Exactly three strategies are supported per cue:
A alone, B alone, or both using 1/2 independently.

- Coordinating opposite solo choices on two equally probable public
  cues gives exactly one filer, and award shares A=1/2, B=1/2.
- Independent half-half on both cues gives zero/one/two filings with
  probabilities 1/4, 1/2, 1/4. Awards go to A=3/8, B=3/8, or nobody=1/4.
  The winner split is half-half **conditional on any award**, not
  unconditionally.
- Choosing the half-half equilibrium on just one cue and a solo
  equilibrium on the other gives probabilities 1/8, 3/4, 1/8. All
  three policies average one filing. Without the public cue, no award
  at probability exactly 1/8 is not attainable under the maintained
  independent equilibrium assumptions in this setting.

The flat control has the full `[0,1] × {0}` support at each blind or
placebo cue. A half-probability blind policy matches the overall counts
of the true-cue policy that enters only when credit is available, but
not its credit-conditioned counts. The all-abstain control gives
identical outcomes in all arms. The tape recipe retains both identities,
the exact filing event, the winning ticket, and no award using one
coherent policy. Do not mix separately optimized projections to infer
joint cash and service outcomes.

## Verification and evidence limits

The [archived payload](../studies/archives/competition-purpose-cp122-mixed-filing.zip)
contains the design, source, full rows, report, independent replay, and
Lean. Each row orders matrix/filing events as neither/A/B/both; ratio
fields are exact strings, and interval flag bits 1 and 2 mark included
lower and upper endpoints. Its `scalar` vector is ordered
mean/zero/one/two/no award. The work vector follows vendor/credit/placebo
order, and its inactive entries are null. The index and audits replay
under `python studies/verify.py python` and
`python studies/verify.py lean`. Eight Lean 4 declarations check local
affine gap, sign/flat conditions and the hand arithmetic, not solver
correctness or the projection implementation.

[Nash's original paper](https://www.jstor.org/stable/1969529) and
[Aumann's paper on correlation](https://www.sciencedirect.com/science/article/abs/pii/0304406874900378)
are theoretical context. No correlated recommendations or equilibrium
selection were modeled. The strongest objection is that independent
randomization, common payoff knowledge and the fixed work tie rule
are assumptions: different mechanisms can generate the same aggregate
observables. This neither establishes recurring paid purpose at cash
parity nor predicts seller behavior, survival or welfare. It makes no
novelty claim and neither proves nor refutes Land's competitive thesis.

[Next prompt: preregister a coherent cash and paid-purpose comparison](../prompts/122-next-research-step.md).
