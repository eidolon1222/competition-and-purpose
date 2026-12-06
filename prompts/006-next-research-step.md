# Continuation 006: partial pooling without pretending pure choices suffice

## Recover and verify

Continue eidolon1222/competition-and-purpose with only SofiyaGithub
authenticated as eidolon1222. Check main and any unmerged checkpoint.
Read AGENTS.md, the advisory protocol, docs/noisy-reputation-model.md,
the increment 006 report and validation. Reproduce old outputs and
theorem audit. No force pushes, overwriting concurrent work, access
changes or outreach. Keep the existing single schedule and avoid
overlapping work. Do not start a population model yet.

## Why this test

The noisy-evidence fixture checks all pure policies, but a partner
indifferent about renewal at a particular belief can mix, and a type
can randomize delivery. Ask whether **stable partial delivery in this
one-shot game** is feasible at high returns even when pooling on
delivery is not a pure discretionary outcome. “Stable” here means
mutual best responses with consistent beliefs in this stage game only,
not evolutionary stability, learning convergence or equilibrium
selection. The biggest risk is that solving a coarse probability
grid hides knife-edge intervals or invents equilibria that are not
exact. Preserve ties, connected regions, and open/closed boundaries.

## Initial scope and exact method

1. Hold the prior noisy-evidence model fixed: private type M or P,
   common liquid feasibility, s_D=+1 and s_N=−1, both signal
   likelihoods interior, v_M=0, v_P=3/4, cost 1, common nonnegative
   renewal return r. Start with h>f; reversed evidence can be handled
   by a documented signal relabel, or excluded. At h=f no receiver
   signal rule gives a material action-return differential.
2. Let a_M,a_P be delivery probabilities, q_+,q_− renewal probabilities,
   and m=(1−π)a_M+πa_P. The partner mass comparisons reduce to m
   against two cutoffs:
   m_+=f/(h+f) and m_−=(1−f)/(2−h−f). For h>f, m_+<m_−.
   When m is below a signal's threshold q is 0, above it q is 1,
   and at it any q in [0,1] is admissible. Derive and verify these from
   positive denominators; do not treat posterior probability as a
   free decision. Actor utility gap for a contemplated D rather than
   N is r(h−f)(q_+−q_−)−1+v. For a∈(0,1) it must be zero; a=0
   allows nonpositive, a=1 allows nonnegative.
3. At most one actor type can mix because their gaps differ strictly
   by 3/4. Use the complete branch cases a_M=0/a_P mixing,
   a_P=1/a_M mixing, and the already enumerated pure maps.
   Justify exclusion of the opposite ordering; don't omit equality
   faces. Subdivide by the two receiver thresholds (below, equal,
   between, equal, above). Solve the exact linear equalities and
   inequalities for fixed rational parameters, report intervals and
   points with strict/open-face handling, and provide realizable witnesses
   instead of a sampled grid approximation.
4. Illustrative check at π=1/2, h=3/4, f=1/4, r=4:
   with P delivering always and M mixing at 1/2, prevalence is 3/4,
   receiver renews on + for sure and renews on − with probability 1/2.
   The receiver is indifferent after −; M is indifferent between D/N;
   P strictly delivers. Verify every corresponding inequality and
   compare the pure no-delivery outcome. A binding R+/X− control
   remains separate and can lose money; no commitment technology is
   proven to be adopted.

## Validation and delivery

Predeclare finite priors, signal pairs and returns spanning both receiver
cutoffs and actor ties. Retain the previous pure grid as regression.
Build a separate rational active-set/constraint oracle, or enumerate
all linear face candidates and check vertices plus relative interiors
with a documented completeness argument. Quantify exact support
intervals without claiming observed take-up, specify when different
receiver coin choices produce the same mixture, and report
material gains and losses separately from intrinsic utility.

Try Lean lemmas for threshold order, at-most-one mixing, and
the explicit example with independently cleared denominators.
Those are not a proof of the complete Python solver or a claim about
evolution. Compare primary signaling and Bayesian equilibrium literature
before a novelty claim. Include the strongest objection, worked example
and negative cases. Test and independently review exact staged
artifacts, verify actual GitHub Actions for the released commit,
update the prompt index and leave a precise next continuation.
