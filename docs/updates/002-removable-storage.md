# Increment 002: letting every planner buy more storage

We asked whether the first model's zero-cost purpose survived once it was
possible to buy more space instead of throwing away surplus. Both planners
can buy the same expansion at the same price. They pay from the same
budget, and the extra space becomes usable next round. There is no special
income bonus or privileged action for either objective.

## What changed in the model

The solver keeps storage-purchase status alongside cash and capability,
retains paths for the best purchase and decline, and reports unaffordable
offers, deliberately declined offers, ties, and positive value
separately. It preserves the original comparison at a common capability.
The [protocol](../removable-storage-model.md) states the design, the
minimum-goal proof, and the isolated break-even condition.

## Exact finite result

At goal floor one, every no-offer control ties the reference. Of the
40 cells with an upgrade offer, **26 break the tie** and 14 still tie.
Positive-cost counts by horizon are 4/10 at two rounds, 6/10 at four,
and 8/10 at both six and eight. The price-six offer was unaffordable at
every reachable prefix in this grid. At horizon two, the price-two
offer ties declining for the reference, whereas price four is feasible
but inferior. At goal floor two the feasible four-round cases end
at zero resources, and all six- and eight-round cases are infeasible,
including their no-offer controls. Zero resources is not infeasibility.

**Worked example.** Take eight rounds, a one-unit price, and four added
storage slots. The unrestricted policy starts with 4, earns 2, owes 1,
and pays the last 1 for the upgrade in round one. It still closes with 4:
without purchase it would discard that extra unit. The new cap of 8 is
available in round two, and subsequent surplus fills it. The goal
policy spends that unit every round and optimally stays at 4. Both end
at capability one. The four-unit gap is the opportunity cost in this
model. With eight added slots at the same price, the reference ends
at 11 instead of 8; the goal policy still ends at 4.

The [whole grid and witnesses](../../examples/storage/) retain the other
prices, tying and declined purchases, and infeasible cases. The stronger
claim that every affordable expansion kills the tie is false: price
and time can make buying uneconomic or leave it a tie. The weaker claim
that the fixed bottleneck can conceal a real modeled opportunity cost
survives.

## Strongest remaining objection

This remains a single-planner allocation comparison. The capability cap
deliberately removes productive research from the headline grid. A
positive cash gap does not establish that purposeful agents get selected
out. A zero gap may show only that a constraint is slack, not that
someone can bear a disadvantage and survive. And a one-unit goal can
become negligible as the economy grows.

The [formal account](../../formal/README.md) checks delayed activation,
accounting, same-schedule monotonicity and the isolated fixed-surplus
boundary. It does not certify the Python optimizer, predict actual
behavior, or use empirical data. See [validation](../validation.md)
for the actual checks, and the [next prompt](../../prompts/002-next-research-step.md)
for a denominator-aware comparison of absolute and proportional floors
before moving to interacting rivals.
