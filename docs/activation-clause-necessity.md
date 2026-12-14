# CP276: The original reserve forces both labels by demand, not just by capacity
[Registration](../configs/activation-clause-necessity.json) · [Replay archive](../studies/archives/competition-purpose-cp276-activation-clause-necessity.zip)

**Finite model result.** In all 640 blocked fibers from CP275, removing either marked label from the original stock left at least one demand clause with no available option. There were no cases where removing a mark still covered every clause but merely raised the minimum activation score. With both marks still stocked, one extra unit of capacity restored feasibility in all 640 fibers. That cap increase cannot make a missing alternative available.

**Why adding stock works.** The minimum singleton addition made exactly one of the marked labels removable at the original cap: 264 times the second mark could be dropped and 376 times the first. The other mark remained necessary to hit a demand clause, even without a capacity limit. Dropping both never worked in those blocked fibers. These are stock-relative necessities, not universal requirements for a label.

**Worked example.** At cap 16, removing [1,3,3,8] from reserve 1768031 empties clause mask 1536, whose other option is [1,3,4,7]. Adding [1,3,4,7] restores that demand and permits plan 1768543 at score 16 without activating [1,3,3,8]. Removing [1,1,1,12] still empties its singleton clause, regardless of the cap.

**Controls and verification.** The 424 unblocked fibers were retained. Sixteen allowed either mark to be dropped individually from original stock but not both; a concrete case has dead clause mask 3584 on joint removal. Both solvers agreed on 34,048 exact uncapped minima or dead-clause certificates, including all tied plans, and reproduced all CP275 diagnosis hashes. Seven Lean declarations prove generic positive-clause coverage and cap facts, not these numerical results.

**Limitations.** The clauses are stipulated, monotone requirements in a synthetic model. This does not establish empirical necessity, prices, or behavior. The availability diagnostic relies on the absence of constraints that would make holding the full remaining stock itself violate demand.

[Next study: compare permanent swaps with stock additions](../prompts/276-next-research-step.md).
