# CP277: Each stock gap admits one permanent equal-size swap
[Registration](../configs/permanent-stock-swaps.json) · [Replay archive](../studies/archives/competition-purpose-cp277-permanent-stock-swaps.zip)

**Finite model result.** For each of the 640 stock gaps, the previously identified singleton addition can replace exactly one incumbent label and still cover every demand case at the original simultaneous-load cap. There were 9,336 addition/removal candidates: 640 succeeded and 8,696 failed. Every failed swap's first obstructing demand case had a clause with no stock option. Increasing capacity by one did not change any swap outcome. Keeping all incumbent stock without adding anything still needed the extra capacity unit.

**Local versus permanent repair.** In 104 candidates, the swap repaired the originally blocked demand case but failed another case. That did not prevent any of the 640 gaps from having a globally valid swap. A permanent swap holds the same replacement stock across conditions; it does not discard different labels after observing which demand case occurred.

**Worked example.** In the common paired condition with observation mask 2, at cap 16, adding [1,3,4,7] and removing [3,3,4,5] allows the no-move plan 1768543. It fails the transfer condition, where [3,3,4,5] is the only stock option for a demand. Replacing [1,3,3,8] with [1,3,4,7] instead preserves feasibility across both conditions. This is a fixed-stock decision, not a claim that the swap is free.

**Verification.** Replayed CP276, kept all 640 gaps, and considered every incumbent label for removal with its pinned singleton addition. Both solvers verified complete feasible rosters, uncapped minima, and empty-clause witnesses, including the one-below-cap controls. Per-scope digests preserve the full ordered replay. Seven Lean lemmas prove generic containment and distinguish a swap fixed in advance from different swaps by case.

**Limitations.** The result is exact for stipulated positive demand clauses, the selected stock additions and unit loads; other addition prices, returns, restrictions or demands could change the decision. No empirical prices, causal claims or institutional behaviors are measured.

[Next study: screen alternative additions after a capacity increase](../prompts/277-next-research-step.md).
