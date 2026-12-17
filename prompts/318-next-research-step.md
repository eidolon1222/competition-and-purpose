# CP319: Do near-optimal departures survive equal expected spend?

Use only the authorized SofiyaGithub connection authenticated as
eidolon1222, the authorized cloud, and the existing safe research
branch. Read all reservations, refs and Actions, AGENTS.md,
advisory protocol, research agenda, validation and prompt index.
Reproduce [CP318](../docs/continuous-tolerance-curve.md) and its
exact pinned ancestors before extending it.

The preceding model held an individual affordability cap of 3,
not equal expected expenditure. For every one of the 128 original
rows, at score-loss tolerances 1 and 5, add a tenth linear constraint:
expected actual spend at most that row's unique delta=0 lottery's
expected actual spend. Use the actual pair costs from CP312, don't
substitute maximum cap or impose equal physical spend on each draw.
Keep all original nine feasibility constraints, same menu, same
outside-tight-roster objective and same holdouts, no held selection.

Compare the exact CP318 unconstrained-spend values with this new
feasible bound. The delta=0 witness is always a known feasible
lower bound. Unchanged-cost CP318 witnesses confirm cases with no
tradeoff. If over budget, try exact mixtures with the anchor,
and optionally additional feasible witnesses on matched dual-tight
faces; audit all ten constraints. To certify upper bounds, start
with the preceding bound, then search zero/one/two nonnegative
price certificates on the expanded features. Test three-price
candidates only in a narrowly predeclared subset or defer and
retain unresolved lower/upper intervals. Report exact matched
cases, strict losses certified by a reduced upper, and unresolved
cases separately. Include controls where same cap masks unequal
spend, where equal-spend leaves the optimum intact, and where a
specific affordable near-optimal improvement remains.

Lean should cover validity of the extra affine expected-spend
constraint and feasible interpolation down to an exact spend
limit. No new empirical, held performance or welfare inference.
Keep the 300-second standalone and 810-second job ceilings,
exact historical coverage, independent exact-tree review and
verified GitHub Actions before reporting publication.
