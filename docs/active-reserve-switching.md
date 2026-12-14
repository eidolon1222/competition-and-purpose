# CP268: A smaller active plan still needs the full reserve

[CP267](partial-transfer-disclosure.md) found that one truthful
transfer indicator reduces the common paired worst-case active
portfolio from 16 to 15. Does that also reduce the number of menu
labels that must be available before the transfer is disclosed?

**Design.** Keep the same five raw requirement families and both
omission formulations. Compare no disclosure and each of the six
one-label disclosures. At each active cap, enumerate every feasible
plan for each signal, including plans larger than a signal's own
minimum. A reserve must contain both plans; its smallest possible
stock for that pair is their union. Switching counts labels that
turn off or on, not abstract swaps. Without a signal, compare a
plan only with itself. For each of 70 family/form/observation cases,
include one cap just below the feasible minimum, plus every cap
through the fixed optimum.

| Paired case | No disclosure: active / reserve / toggles | Revealing `[1,3,5,6]`: active / reserve / toggles |
| --- | ---: | ---: |
| Common union and weak base/max | 16 / 16 / 0 | **15 / 16 / 2** |
| Strong no-quote and weak full list | 14 / 14 / 0 | **13 / 14 / 2** |
| Exact-D tier | 4 / 4 / 0 | 4 / 4 / 0 |

All six singly observed labels leave the separate-family and
exact-D active guarantees unchanged. Every feasible cap has a
single nondominated reserve/toggle point, but some points have
several tied policy pairs. No feasible pair needs fewer distinct
labels in reserve than the no-disclosure optimum. In the four
cases where disclosure saves one active slot, the original
fixed-size reserve is still enough, with two toggles.

## Worked case and a misleading comparator

In the common paired case with cap 15, the bit-2 disclosure gives
two feasible no-move plans and three feasible move plans. Four of
the six ordered pairs tie at the best point, 16 stocked and two
toggles. In one pair (masks 1768031 and 5960287), 14 active labels
are shared. When the signal changes from no-move to move, turn off
`[1,3,5,6]` and turn on `[3,3,4,5]`. The union, mask 5962335,
is itself a fixed plan. At cap 16 the same union can be active
under both reports, making switching zero. This uses the same
advance reserve.

Optimizing each report's active set separately would rule out
the common 16-menu plan at cap 16 for both bit-2 reports: each has
a 15-menu minimum. That restriction incorrectly makes two toggles
look necessary even when 16 active slots are allowed. Across
16 slots it removes the true nondominated point and all 32 tied
zero-switch pairs (counted by slot), while not changing the
minimum reserve sizes in those slots. The other 58 feasible slots
do not have this minimum-only frontier distortion.

## Why the floor is general, and what remains empirical

Each active plan hits the demands in its own report group.
Their union therefore hits the combined demands and is feasible
as a fixed plan. A larger stocked reserve also hits them. This
proves a lower bound, not that every fixed-optimal reserve can
support a smaller cap; the size-16 and size-14 attainments above
come from enumeration. If each active plan has size at most
`c` and their union has size `r`, switching changes at least
`2(r-c)` labels. Identical plans give zero switches.

Two implementations agree on all 144 slots (74 feasible,
70 infeasible), 70 distinct bounded roster inputs and 3,774
ordered feasible pairs, including each exact point count and
ordered tie digest. Per roster, primary search inspected at
most 69 nodes/candidates and the independent literal layer
enumeration tested at most 470 subsets. Sixteen focused Python
tests and eight Lean 4.19.0 declarations verify replay and
general reserve/zero-switch/arithmetic lemmas, not the numerical
enumerator by formal proof.

**Limits.** Menus are unweighted labels, not measured prices or
inventory units. No stocking costs, reporting delays or activation
costs are modeled; two toggles need not have similar costs, timing
or consequences. There are
no empirical observations, irreversible decisions, strategic
reports or welfare estimates; this is not evidence for or
against Land's thesis.

Reproduce with `python3 studies/verify.py manifest`,
`python3 studies/verify.py python --archive-shard latest`, and
`python3 studies/verify.py lean`. See [registration](../configs/active-reserve-switching.json),
[replay archive](../studies/archives/competition-purpose-cp268-active-reserve-switching.zip)
and [continuation](../prompts/268-next-research-step.md).
