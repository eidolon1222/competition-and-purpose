# CP272: One additional menu repairs each blocked reserve
[Registration](../configs/activation-repair-frontier.json) · [Replay archive](../studies/archives/competition-purpose-cp272-activation-repair-frontier.zip)

**Finite model result.** Keeping the incumbent reserve intact, every one of CP271's 96 exclusions had exactly one single-menu addition that restored feasibility at the original global activation cap. With no additions, 48 cases needed one extra unit of activation capacity; 48 needed two. None had a nondominated intermediate combination. The other 2,550 cases required neither repair.

**Worked example.** The common paired case at observation mask 2 holds reserve 5962335 and starts at cap 15. When menu [1,3,3,8] costs an extra unit to activate, the two undominated options are adding [1,3,4,7] without raising the cap, or raising the cap to 16 without buying anything. With a two-unit bump the same addition works, or the cap must reach 17. Raising the cap by one alone does not solve the latter. At cap 16 the two bumps have disjoint individually cheapest additions (empty vs the singleton), but the singleton serves both; there is no extra cost in added-label count above the larger of the two individual minima.

**How checked.** Preserve all 30 scopes, 49 arms, and 2,646 reserve tests. Enumerate every feasible active plan through the old unweighted cap plus two, then apply the weighted cap. Take the union of active plans across fibers and remove the incumbent labels to find exactly which new stock must be added. In the independent check, enumerate literal additions by increasing size and test for feasible active subsets separately in every fiber. Minimum additions count stock sets, not policies. Of 144 shared-repair slots (48 matched bump pairs, three increments), 48 had no common individually optimal set, but none needed more additions than the worse of the two individual minimum counts. The two bumps share a marked menu; this is not a result about concurrent bumps on different menus.

**Formal scope.** Seven Lean declarations cover growth in stock or cap, monotonic minimum, the one-unit plateau and dominance, and lower bounds or nesting for common repairs. They do not prove the numerical enumeration.

**Limitations.** The frontier counts menu labels and capacity units; neither is an empirical price. The reserve is sunk and held. Different prices, incumbent disposal or replacement, availability restrictions, simultaneous perturbations, or new demand can change the conclusion. No new empirical observations, behavioral estimates, or causal claims.

[Next study: stress simultaneous activation bumps](../prompts/272-next-research-step.md).
