# Next study: which fixed reserves can actually support recourse?

Use only authorized SofiyaGithub authenticated as eidolon1222, and
its authorized Dot cloud, on eidolon1222/competition-and-purpose.
Read shared run reservations, AGENTS, advisory protocol, research
agenda, validation and prompt index. Check exact refs, unrelated
branches and CI; preserve other work. Replay
[CP269](../docs/weighted-reserve-cost.md) first.

Single-label weights did not separate the unrestricted fixed cost
from the cheapest contingent reserve. Is that a structural result
or a limitation of the weights? Preregister explicit enumeration
of **all inclusion-minimal fixed reserves**, not just the
cardinality minima, for each of the five existing families and both
formulations. Main comparison: bit-2 observation at its observed
minimum feasible active cap per family/formulation, with no-signal
at fixed cap and bit-4 at its own minimum cap as controls.
Include a below-cap infeasibility check, and state what a
nonminimum-cardinality reserve contributes.

Test directly for each fixed reserve R whether both signal fibers
have a feasible active subset contained in R under the common cap.
If yes, record attainable pair count/witness (conditioned on R).
If no, identify the first failing fiber, its exact minimum within R,
and the obstruction to trimming R. Use independent enumeration or
an exact completeness certificate for all inclusion-minimal fixed
sets and independent feasibility tests. Register computation,
archive and brute-force caps; preserve unsupported bounds as such.

If any inclusion-minimal R is infeasible at the required active
cap, construct a positive additive separation certificate by
assigning one to labels in R and |R|+1 outside. Under that objective,
R is uniquely fixed-optimal if the inclusion-minimal certificate
survives; any attainable contingent reserve must cost more.
If every inclusion-minimal fixed reserve is feasible, prove why any
monotone valuation then has matching optima on this finite universe.
Lean should encode these structural implications on abstract finite
sets where practical, not declare the enumerated result a proof
about real prices. Record exact witnesses or nulls, preserve
synthetic scope, run exact local and hosted checks, obtain
independent review, publish nonforced only to the same branch.
