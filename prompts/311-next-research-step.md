# CP312: Does an aggregate loss limit hide concentrated failures?

Use only SofiyaGithub authenticated as eidolon1222, the authorized cloud,
and the existing safe fast-forward research branch of
eidolon1222/competition-and-purpose. Read all reservations and current
refs and Actions before work. Read AGENTS.md and the advisory agreement.
Reproduce [CP311](../docs/offset-loss-allowance.md):

    python3 studies/verify.py python --archive-shard latest-protected

CP311 sweeps a pooled training allowance. Test whether a refit that
respects that total may spend the allowance in a single omission
family. Do not select constraints using held outcomes.

Preregister the same two held folds, original four offsets, all
21 two-offset additions, same cap 3, prices, anchor policies, and
training repair objective and tie-break. In each opposite-structure
training set, define six disjoint strata by scoring basis and omission
order. Keep selectors and depths as histories within each stratum.
Count the incumbent's exact base-miss repairs I_g and each candidate's
loss L_g in each stratum, with I equal to their summed incumbent
repair count. Base-complete histories incur neither loss nor repair.
At each integer pooled allowance K between zero and I, compare:

1. CP311 pooled optimizer with only sum(L_g) <= K;
2. same overall cap, plus each L_g <= ceil(K*I_g/I) for I > 0;
3. locked incumbent, unchanged.

If I=0, all L_g are zero, both gates coincide, and K=0 suffices.
Keep the aggregate constraint in both refits, so ceilings cannot
inflate allowable total loss. At K=I both menus coincide with the
unrestricted physical menu. Register exact thresholds and tie
handling, never claim equal realized variation or spend.

Derive the first local-guard inclusion threshold as the maximum of
pooled loss and the per-stratum integer inverse bounds; check boundary
neighbors independently by a literal allowance sweep. Preserve zeros
and any scoped loser where the pooled arm has better held performance.
Report the six loss counts for every candidate, each policy's
first unrestricted selection allowance, full training score/coverage
and held paired wins and losses at every distinct selected-arm range.
Report common cap and actual spend, and distinguish an unavailability
from a feasible pair that misses. Any held-best rule is hindsight,
not a fitted comparator. In Lean show the pooled cap is preserved,
ceilings are nested in allowance, and endpoint parity under the
registered bound; distinguish formal guarantees from synthetic
simulation and empirical evidence. Keep independent calculations,
exact frozen ancestry, bounded archive and report, no new data claims.

Keep standalone 300 seconds, historical lanes 810 seconds and actual
required coverage. Split a lane only if measured timing warrants it;
retain prior aggregates and fail-closed checks. Independently review
the exact tree, run every local gate, push only against the verified
expected head, and audit exact hosted checks.
