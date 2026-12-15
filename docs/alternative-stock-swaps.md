# CP278: Higher capacity does not open a second permanent swap
[Registration](../configs/alternative-stock-swaps.json) · [Replay archive](../studies/archives/competition-purpose-cp278-alternative-stock-swaps.zip)

**Finite model result.** For the same 640 gap cases, CP278 tested every outside singleton and every one-for-one swap with the incumbent. Across 87,080 candidate swaps, the original 640 were the only feasible swaps, one per case, both at the original optimal cap and at cap plus one. No new incoming or outgoing menu appeared. All 86,440 failed candidates left some demand clause uncovered, not merely above capacity.

**Why capacity helped additions but not swaps.** At the original cap, 640 of 6,024 stock-addition candidates restore feasibility. At cap plus one, all 6,024 addition candidates are feasible because the intact incumbent already fits and adding stock does not force activation. That fact does not make the added menu an adequate replacement for a deleted incumbent menu.

**Worked example.** In the common separate no-signal case, the incumbent scores 17 under both loads. At cap 17 it can be kept as is, and adding [1,1,6,7] without removing anything leaves that plan available. But swapping in [1,1,6,7] while removing [1,1,1,12] leaves the latter’s singleton demand clause empty at both caps. The pinned viable swap instead adds [1,3,4,7] and removes [1,3,3,8].

**Verification.** Replayed CP277, independently checked complete local capped rosters and empty-clause certificates for all variants, and retained per-scope ordered digests. The only possible optimal-cap addition supplied the only viable incoming menu there, both by inclusion and by enumeration. The seven Lean checks prove generic containment, cap bounds and the logic of a unique incoming label, not these particular counts.

**Limitations.** The count covers one-for-one swaps in a fixed stock universe, not multiple simultaneous substitutions, changes in demand, transaction prices, or empirical outcomes. A permitted addition can remain inactive and need not produce any benefit.

[Next study: audit coverage certificates and forced removals](../prompts/278-next-research-step.md).
