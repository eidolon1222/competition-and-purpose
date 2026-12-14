# CP273: Simultaneous loads raise the capacity floor, not the matched-cap stock minimum
[Registration](../configs/simultaneous-activation-load.json) · [Replay archive](../studies/archives/competition-purpose-cp273-simultaneous-activation-load.zip)

**Finite model result.** Across 30 scopes and four simultaneous-load arms, activating [1,3,3,8] and [1,3,4,7] with separate surcharges raises the globally feasible cap above the one-at-a-time benchmark in 96 of 120 conditions: 72 by one and 24 by two. The other 24 are exact-D controls. Across 216 incumbent reserve cases, 48 still need a repair after recalibrating the cap and 168 do not. In each blocked case one menu addition or one extra capacity unit suffices.

**Matched comparison.** At the same physical capacity, the simultaneous and one-at-a-time conditions have identical minimum additional stock counts and identical sets of minimizing additions in all 264 tested comparisons. One-at-a-time policies keep the same stock but may choose separate active plans depending on which single load occurs. At each comparator's own best cap, simultaneous loads require one fewer added label in 144 of 216 cases, with 72 ties; that is capacity substituting for new stock, not simultaneous loads making the same-cap constraints easier. The study does not claim that all feasible stock sets or active plans coincide.

**Worked example.** In the common paired condition at observation mask 2, the (+1,+2) simultaneous arm needs cap 16, versus 15 for either separate bump. At 16, reserve 5962847 still needs one extra label in either comparison, uniquely [1,3,3,8], or it can raise cap to 17 and keep its stock. At 16, the other incumbent reserve 5962335 no longer needs to add anything, whereas at the separate benchmark's cap 15 it must add [1,3,4,7].

**Verification.** Replayed unit and four single-load controls against CP271/272, using the same scope and fixed-reserve rosters. Both implementations verify complete cap-eligible global and restricted rosters and tied minimum addition masks. Every cap one below the optimized floor fails; the old unit cap fails in 96 simultaneous arms. Seven generic Lean declarations establish pointwise bounds, feasibility inclusion, and conditional minimum-cap and stock-cost bounds, not the computed numerical conclusions.

**Limitations.** The marks were pinned to these two menu labels whose individual perturbations mattered in CP271. Equality of stock minima is specific to those labels, caps and assumed stock opportunities. All additions are unweighted counts, no stock is discarded, and no new empirical evidence or causal estimate is supplied.

[Next study: screen all pairs at one-unit simultaneous loads](../prompts/273-next-research-step.md).
