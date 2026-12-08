# Continuation 074: Certify the narrow hard-loss/count frontier

Use only SofiyaGithub for eidolon1222/competition-and-purpose.
Read AGENTS.md, the agenda, advisory protocol, and verification guide.
Ensure neither project is running. Verify research head, main and
PR #2 directly and through the authorized connector, and confirm
the exact CP074 hosted checks. Preserve main and PR #2. No force,
outreach, spending, or permissions changes.

Read CP074's archived design and README and replay the exact
solver, receipts and Lean audit. At fee 1/60, adaptive needs an
additional 107909267/3582879300 worst expected checks to keep its
hard optimum relative to meeting only the two easier caps. At
zero fee and under the matched common hard cap at fee 1/60 the
extra count is zero. This does not identify a tradeoff between
the two endpoints of the positive-premium interval.

## One bounded decision

Before computing new outputs, lock w0, fee 1/60, adaptive only,
both exact CP074 easier caps and the closed shared-per-composition
count-cap interval [299106091/275606100,29/26]. At those bounds
the two easier targets are feasible. Hold all worlds, fees, options
and information unchanged. At any probed guard, maximize attainment
and then minimize worst hard loss. Require full attainment.
The upper endpoint hard loss is 499/520; at the lower endpoint
reoptimize rather than taking the earlier selected witness's hard
loss as optimal. Use the common count threshold as a separate
guard feasibility control, not an equal-hard comparison on this
interval (it lies above the entire interval).

Try to certify the exact piecewise linear optimal hard objective
with at most 12 distinct LP solves, including the two endpoints.
Lower supporting affine bounds for hard loss can be derived
from duals of the equivalent minimization at fixed full attainment
(or a weighted dual with explicit treatment of the a=CAP slice).
Interpolation of the two endpoint feasible policies gives a
candidate upper secant. Certify a segment only when a valid
affine dual bound and that candidate upper bound agree on the
entire segment. Otherwise probe an exact intersection of supporting
lines if interior, or a deterministic rational midpoint and
recurse. Document the order, duplicate/tie handling and feasibility
certificates. Do not claim a complete frontier if a segment is
not closed when the cap is reached; publish any exact certified
segments and explicit unresolved gaps.

## Acceptance

Verify exact rational primal and dual certificates independently
at all solved guards, plus literal net and count feasibility of
the interpolation and validity of each affine lower bound over
its segment. Check monotonicity and convexity as consequences of
this fixed LP, not evidence of real response. Include any flat
segments and explain that no extrapolation below or beyond the
locked interval follows. Small Lean lemmas can support the
conditional secant/bound logic; they do not prove the generated
numeric frontier. Replay the adjacent and full repository gates,
obtain immutable review, register the result and an indexed next
prompt, use only a nonforce exact-head push, and verify hosted
Actions on the pushed SHA. No monetary, behavioral, or regime claim.
