# CP275: The tested stock gaps are shared-plan overloads
[Registration](../configs/activation-gap-diagnosis.json) · [Replay archive](../studies/archives/competition-purpose-cp275-activation-gap-diagnosis.zip)

**Finite model result.** All 640 strict stock gaps from CP274 had exactly one blocked demand fiber. In every blocked fiber both separate load assumptions permitted the same single incumbent plan. No blocked fiber had disjoint separate plan choices. In all 640 common plans, both marked labels were active and the number of active labels was one below the capacity cap. Either one-unit load filled the last unit; both together exceeded the cap by one.

**What an extra label does.** Each gap had one minimum added-label set, a singleton. After that addition, every feasible plan in the blocked fiber used exactly one mark: 264 repair rosters retained only the first marked label and 376 only the second. Neither keeping both marks nor dropping both was feasible in a minimum repair. “Forced” means present in every computed plan at the stated cap, not intrinsically required by customers or by a particular clause.

**Worked example.** With cap 16, both separate load cases select mask 1768031 in the common separate no-signal condition. It uses [1,1,1,12] and [1,3,3,8], scoring 16 separately and 17 together. Add [1,3,4,7] to the incumbent stock. Plan 1768543 draws on that addition and keeps [1,1,1,12] active, not [1,3,3,8], so its dual score is 16. The inactive marked label is still held in reserve.

**Verification.** Reconstructed all 30 CP274 scope digests and 14,904 reserve comparisons, including 14,264 non-gap controls. Independently enumerated all 1,064 fibers belonging to gap cases, 424 of which were already dual-feasible. The archive retains exact first witnesses and per-scope diagnosis hashes. Lean proves the overload characterization for a common plan and gives a generic disjoint-plan toy: adaptability may matter in another model even though it did not explain these gaps.

**Limitations.** No new demand, prices, behavior or empirical evidence. The 640 classifications are exact for the fixed 24-label, 30-scope unit-load model. The proofs do not establish numerical counts or that all marked-label necessities arise from individual demand constraints.

[Next study: separate clause necessity from cap necessity](../prompts/275-next-research-step.md).
