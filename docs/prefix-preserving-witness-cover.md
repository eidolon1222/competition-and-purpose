# CP189: Exact funded witness cover, still over budget

The smallest full per-prefix audit for the new price-choice histories takes
**10,040 funded witness tickets**, not the 13,484 selected by the earlier
first-cover rule. We found an actual cover of that size and a matching
lower bound. It still cannot fit the 18,000-call ceiling under this audit
design: the funded tickets alone require 20,080 original/amended calls.
With the registered setup and dry controls, the minimum forecast is **23,897**.

## Why counting buyer outcomes was not enough

A ticket is a joint legal H5 action and an actual eligible nominee, or
genuine no award. It can cover one buyer outcome and one component from
each of four sellers. For a successful award, the key for the paid seller
records the price and the actual production recipe. A witness that pays a
seller for ordinary base cannot also show that seller producing base
with a kit or delivering paid extra at the same price. Failing after a
nomination does not deliver either recipe. Multiple tickets may be useful
for other nonpaying components, but cannot make these mutually exclusive
obligations share one ticket.

For each named public prefix, count one key for no award, one for each
possible named failed nomination at a given price, and one for each
distinct named **paid** recipe at a given price. Every such key is
achievable: for example, let all rivals wait for the intended bid to be
the only one. A funded ticket realizes exactly one of these keys. Across
the 768 new prefixes, refining the 5,888 buyer-only classes adds 4,152
obligations. These are additional distinct paid recipe keys, not a count
of extra-work deliveries or an observed frequency.

### Worked case

Take the early offers (3, base at 3, 4), first seller paid, charge 0, and
all three earlier sellers retiring before H5. Only fresh f5 can bid and
it has cash 3. There are two prices and three affordable successful
recipes at each: ordinary base, kit base, and kit extra. Six paid keys,
two refund keys, and one no-award key require **nine** tickets, compared
with five if only the buyer is checked. The achieved cover also checks
f5's unpaid states: an ordinary failed bid shows no kit, a kit-funded
failure shows kit purchase without payment, and no award after retirement
checks withdrawal. This example does not count failures as delivery.

## Coverage certificate

The [registration](../configs/prefix-preserving-witness-cover.json)
pins CP188's source and receipt. The native program regenerates the
full CP188 direct receipt byte for byte, including the 13,484 first-cover
total and raw named roster hashes. It compresses candidate coverage
signatures only within exact menu shapes, retains actual action and
nominee witnesses, and chooses one per mandatory key. No repairs were
needed in any of the 81 menu shapes. The independent program obtains
key counts from legal production and exact clearing, verifies actual
witnesses and tie weights, and checks every remaining buyer and seat
component. It retains all 1,104 distinct public keys, including 336 held
and 768 new. Identical menus share a witness **plan**, not a physical
ledger result. Failed and losing arrangements remain in the full
deterministic roster, not all in the sampled witness subset.

| Forecast component | Calls at exact minimum |
|---|---:|
| Funded checks, 10,040 × 2 | 20,080 |
| Setup and prefix audit | 2,281 |
| One dual dry control per new prefix | 1,536 |
| Total | **23,897** |
| Excess over the cap | **5,897** |

Keeping setup and dry costs fixed permits 7,091 funded tickets; the exact
cover is 2,949 above that. Even dropping both overheads would not fit
the funded checks alone. This is a minimum **under the specified
prefix-preserving dual audit**, not a lower bound for all possible audit
designs or a statement about market feasibility. No new H5 settlements,
strategic scores, equilibria, or empirical observations are produced.
The Lean proof establishes the abstract distinct-key cardinality bound and
seven arithmetic statements. The Python checks establish the mapping
from legal model tickets to those keys and validate the exhibited cover.

[Next: test a physically justified terminal audit reduction](../prompts/189-next-research-step.md).
