# Research increment 009: the value of a better report without changed delivery

Giving the partner better evidence and getting people to deliver more
are not the same effect. This comparison asks how much of the earlier
purchase result survives if the two technologies are compared at the
same underlying delivery rate.

## Exact model results

The four technology comparisons reuse the 720 CP008 settings; 420
are affordable. Seventy-five distinct physical continuations and the
existing mixed-equilibrium support determine the comparisons.

| Rule for pairing continuations | Affordable cases where strict buy is possible at a tested positive fee |
| --- | ---: |
| No matching restriction | 92 |
| Delivery rates differ by at most 25 percentage points | 22 |
| Exact same overall delivery rate | 0 |
| Exact same delivery probabilities by type | 0 |

The 92 include designed controls, not 92 independent examples of an
information improvement. The 22 relaxed successes all come from the
stronger-from-informative technology pair at a fee of 1/4. The
identical-report placebo has no gain at an exactly matched delivery
rate. The weaker-to-informative comparison and its label swap still
have no gain after a positive fee even under the 1/4 relaxation.

**A worked example.** With purpose-type prior 1/2, actor renewal return
4 and fee 1/4, the basic uninformative report versus the 3/4 hit,
1/4 false-alarm report had strict purchase and refusal possibilities
of +1/4 and −1/4 when each side was allowed different behavior.
Matching behavior leaves only −1/4. The free basic technology never
induces delivery here, so holding m fixed does not let the paid arm
draw on a delivery response absent from the free arm.

**An important exception.** The zero in the table is a result for the
tested price grid, not a general impossibility. For the informative
2/3-versus-9/10 hit-rate comparison (both have complementary false
alarm), prior 1/2 and renewal return 1, the matched gross difference
is exactly {0, 7/30}. Thus 1/5 can pay in the favorable continuation,
with net gain 1/30, even though 1/4 cannot. At price zero the three
strict-buy design cells are that one physical pairing repeated for
the three independent budgets.

## What this checks

- **Calculation:** compares exact sharp payoff sets and preserves
  gaps. Independent arithmetic checks the same controls.
- **Formal proof:** Lean checks a coordinate-ordering implication and
  uniqueness at common prevalence for the ordered sender path, not
  equivalence of the Python solver or a generalized selection theorem.
- **Evidence:** none about real verifier purchases, welfare, or
  competitive survival. The stronger signal could matter precisely
  by changing behavior; matching is a diagnostic rather than an
  argument for ignoring that channel.

See the [design and proof boundary](../matched-verification-model.md),
the [candidate artifacts](../../examples/matched-verification/), and the
[detailed next investigation](../../prompts/009-next-research-step.md).
