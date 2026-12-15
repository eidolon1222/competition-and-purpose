# CP279: Most forced removals cannot be repaired with any available additions
[Registration](../configs/forced-removal-coverage.json) · [Replay archive](../studies/archives/competition-purpose-cp279-forced-removal-coverage.zip)

**Finite model result.** Of 9,336 incumbent-label removals across the same 640 gap cases, 640 admitted a singleton replacement. The other 8,696 did not just need two menus: each exposed a demand clause with **no remaining or outside option**. Adding any number of other labels from the fixed menu universe could not cover that clause while the removed menu stayed unavailable. The 5,384 structural two-menu covers all belonged to cases already repairable with a singleton.

**Forced marked removals.** There were 1,280 cases, one for each marked label in each gap. At both the original cap and cap plus one, 640 had one unique minimum singleton repair and 640 were structurally impossible. No case needed two additions to become feasible. The absence of a two-menu-only case is a finite result; a separate test fixture deliberately requires two.

**Worked example.** At cap 16 in the common no-signal case, removing [1,3,3,8] exposes clause mask 1536. Its outside option [1,3,4,7] restores feasibility and permits plan 1768543. Removing [1,1,1,12] exposes its singleton clause instead. Another capacity unit or more menus from the same universe cannot satisfy it without restoring the missing label.

**Verification.** Replayed CP278 byte-for-byte, checked all singleton and two-menu structural covers against a literal test on the original clauses, and independently verified complete capped activation rosters for candidate repairs. Cap tests retain the same stock in every demand condition. Seven generic Lean declarations establish the exposed-clause equivalences, not the numerical results.

**Limitations.** “Impossible” refers only to the same positive demand clauses, the remaining stock, the 24 modeled labels, and the specified removal. Changing what demand accepts or adding a new menu outside the universe can change the answer. No observed price, empirical demand, or causal effect is measured.

[Next study: count demand waivers separately from capacity shortfalls](../prompts/279-next-research-step.md).
