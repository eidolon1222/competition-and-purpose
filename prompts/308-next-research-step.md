# CP309: does the six-slot result survive unequal measurement costs?

Use only SofiyaGithub authenticated as eidolon1222, the authorized cloud,
and the existing safe fast-forward research branch of
eidolon1222/competition-and-purpose. Read all reservations and current
GitHub refs and Actions before work. Read AGENTS.md and the advisory
agreement. Reproduce [CP308](../docs/two-offset-repair.md) via:

    python3 studies/verify.py python --archive-shard latest-extension

Both CP308 training policies chose [6,9] in both held structures.
That pair repaired 1,022 four-slot misses, but only six of the 52
requiring two distinct new rows. Both training designs counted slots,
not heterogeneous burdens on measurements. Test a narrow, predeclared
price sensitivity rather than claiming the unit-cost assumption is
innocuous or empirical.

Use the same held folds, original four slots, and 21 legal unordered
two-slot pairs. The four slots are sunk and cost applies only to
additional positions. Use explicit synthetic cost families: uniform
cost 1; cost 1 plus a surcharge of 1 only at offset 6; and cost 1 plus a
surcharge of 1 only at offset 9. Use common integer budgets 2 and 3
and no other changes to emitted rows, cohorts or costs. Compare:
1. Constrained joint optimizer over all feasible pairs on the opposite
   structure and same held base, with CP308 objective/ties.
2. Constrained sequential policy retaining CP307's trained
   choice (offset 6, the fifth selected slot) when feasible, same
   objective/ties; record no legal pair as a distinct infeasible arm,
   never a dropped denominator. Do not silently relax the requirement.
3. Fixed nearest-midpoint feasible pair, lexicographically minimizing
   the sorted pair of (absolute distance to 12, actual offset) elements.
The unconstrained [6,9] original is a reference, only feasible where its
cost fits. Within each
feasible comparison use exactly two slots and the same cap, not
necessarily the same spend. Report realized cost and feasibility first.
Absent a pair, report the four-slot no-additions fallback only as a
different intervention, not as six slots. Do not buy extra slots.

Before viewing main outcomes, preregister named candidate sets, caps,
fixtures and reporting. Separate structural impossibility, fixed-base
row deficit and price affordability. Retain all unavailable and
zero-effect cells, all wins/losses/ties on common feasible histories,
restore the exact uniform CP308 arms and exact report, and independently
recompute feasible-gate and matched view logic for a bounded roster.
Include a case where increasing the cap restores a pair and one where
it does not repair remaining rows. Lean scope: adding feasible pairs
can expand the observable cover set, no cost claim for actual markets.
No novelty or empirical cost/deployment claim without separate evidence.

Keep the 300-second standalone and 810-second lane caps, preserve all
prior archive selectors and jobs, split only when measured need warrants
it. Obtain independent exact-tree review, run all checks, push normally
only at the exact parent, verify exact hosted Actions, and save the next
prompt. Report whether optimization actually improves over simpler
controls and why on the matched test histories.
