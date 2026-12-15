# CP281: Simplify demand after stock loss, not before
[Registration](../configs/conditional-live-demand.json) · [Replay archive](../studies/archives/competition-purpose-cp281-conditional-live-demand.zip)

**Finite model result.** At one unit below the original cap, simplifying demand before dropping impossible clauses falsely reported zero misses among coverable clauses in 16 of 2,128 demand cases. Removing impossible clauses first, then projecting onto remaining stock and simplifying, agreed with the original live clauses on whether full coverage was possible in every case.

**Limits of the fix.** At the original cap and one unit above, the conditioned basis and original live clauses chose exactly the same zero-miss plans in all cases. At cap minus one, 128 cases could not meet all live demand; the conditioned and raw live counts matched, but minimizing plans differed in 128. At cap minus two, 1,536 cases had live misses; the two bases had different minimum counts in 68 cases and different minimizing plan sets in 1,476. Logical equivalence under full coverage is not equivalence when coverage is partial.

**Worked example.** In the common paired condition at observation mask 2, dropping menu mask 2048 leaves one original clause inherently impossible. At cap 15, simplifying first and then dropping that clause reports zero additional misses with plan 1765983. That plan actually misses four still-coverable original clauses. The conditioned and raw live objectives instead each require at least one miss in their own basis. The conditioned basis fixes the false zero, but still includes 1765983 among its ties: a safe full-coverage test does not make it the right partial-coverage ranking.

**Verification.** Replayed CP280, kept the same 640 gap cases and both forced drops, and compared 25,536 exact minima with all ties across three live objectives and four caps. Two implementations agree. Seven Lean lemmas prove generic projection and hard equivalence, not the numerical results.

**Limitations.** The three live counts are representation-dependent scores of stipulated clauses. They are not empirical harm, welfare, prices, or legal authorization to waive a demand.

[Next study: measure loss from using a different basis to pick a plan](../prompts/281-next-research-step.md).
