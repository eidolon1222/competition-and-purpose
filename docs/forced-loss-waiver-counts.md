# CP280: Counting unmet clauses depends on how demand is written
[Registration](../configs/forced-loss-waiver-counts.json) · [Replay archive](../studies/archives/competition-purpose-cp280-forced-loss-waiver-counts.zip)

**Finite model result.** After either of the two forced stock losses in each of 640 cases, an active plan at the original cap can meet every remaining coverable clause, in all 2,128 demand fibers and both clause representations. There are no additional misses due to capacity in this grid. The extra unit changes neither the minimum number of misses nor the minimizing plan sets.

**Representation changes the answer.** Counting distinct original clauses versus keeping only inclusion-minimal original clauses gives different minimum miss counts in 776 of 2,128 fibers at each cap. The exact minimizing plan sets also differ in 16 fibers at each cap. The two forms preserve the same hard requirement to meet every clause, but counting violations after stock loss is a different objective.

**Worked examples.** After one forced loss, a plan leaves both clause 131072 and its superset 393216 uncovered. Reducing the original conjunction drops the second clause as logically redundant. The same plan then counts one miss instead of two. In the common paired condition at observation mask 2, cap 16, both objectives count one miss after removing menu mask 2048, but the raw objective has one minimizer (5960287); the reduced objective also accepts 1765983. That extra plan misses five raw clauses, not one, so it does not optimize the original soft objective.

**Verification.** Replayed CP279 and kept both the substitutable and structurally irreplaceable marked losses. Both implementations compare both bases and caps, for 8,512 exact minima and complete tie sets. Seven Lean lemmas prove generic unavoidable misses, hard conjunction equivalence and cap monotonicity. The finite counts are not proved in Lean.

**Limitations.** The clauses are stipulated synthetic requirements. Their number is not a measure of customers affected, revenue, legal waiver authority or welfare. Neither representation is asserted to be the correct real-world soft objective.

[Next study: isolate live clauses before simplifying demand](../prompts/280-next-research-step.md).
