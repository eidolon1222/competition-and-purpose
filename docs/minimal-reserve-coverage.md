# CP270: Every minimal fixed reserve supports the tested active cap

[CP269](weighted-reserve-cost.md) found equal cheapest reserve
costs under all its single-label surcharges. It did not establish
whether other valuations could separate the fixed and contingent
policies. Here we test something stronger: whether the policies
can use exactly the same reserves, before attaching any prices.

**Design.** Keep the same five raw demand families, separate and
paired omissions, and 24 labels. A fixed reserve is
*inclusion-minimal* if it meets all demands but taking away
any one label would make it fail. Such a reserve can be larger
than the smallest fixed reserve, so we enumerate all of them.
Test masks 0 (no disclosure), 2 (whether `[1,3,5,6]` moves),
and 4 (whether `[1,4,4,6]` moves). For each, use its smallest
globally feasible common active cap, and one slot below as a
negative control. A reserve supports a policy only if each signal
has a feasible active subset inside that same reserve.

## The same stock works for either policy

Every inclusion-minimal fixed reserve supports recourse in
**all 54** reserve-level tests at a globally feasible cap.
For each of the 30 policy/cap conditions, this means every fixed
reserve is implementable: any larger fixed reserve contains an
inclusion-minimal one, and can reuse its policy. Conversely,
stock containing a feasible plan for each signal covers the
union of demands and is a feasible fixed reserve. The families
of feasible reserves are therefore identical in each tested
condition. In particular *any* shared monotone stock valuation
gives equal best reserve costs, not just the specific surcharges
in CP269. This does not equate how many labels have to be active,
or the cost of switching between active sets.

No larger-than-cardinality-minimum inclusion-minimal reserve
appeared in this grid. Each of the eight non-exact-D family/form
combinations has two inclusion-minimal reserves; each exact-D
combination has one. The independent enumeration checked larger
sizes rather than excluding them by construction. All 54 below-cap
reserve tests fail, as do the unrestricted policies at those caps.
There is no reserve-specific obstruction at a feasible cap, so
the positive additive separation certificate is not triggered.

**Worked example.** With paired omissions and the bit-2
disclosure in the common family, both fixed-minimal 16-label
reserves, 5962335 and 5962847, work at an active cap of 15.
Each supports exactly two ordered policies using only its stock.
For reserve 5962335, one pair is (1768031, 5960287). Their union
is the original reserve: the two active plans each use 15 menus
and differ by two toggles. There are six feasible pairs over
the full universe, four using one of these two minimum reserves.
At cap 14, neither reserve has an eligible no-move plan; each
no-move minimum is 15. Stocking more does not fix that cap.

## Verification and limits

Incremental minimal-transversal enumeration and independent
literal subset checks agree in five distinct fixed antichain
inputs, 66 within-reserve roster inputs, and all 108
reserve-level tests across 60 policy/cap conditions. The largest
fixed input incurred 257 primary checks and 1,048,576 literal
candidate checks after singleton pruning; the largest within-stock
input needed four literal subset checks. Full-universe active
rosters match CP268. Sixteen focused Python tests and eight Lean
4.19.0 declarations verify exact replay and the generic
structural implications (including the form of a separation
certificate if a reserve were blocked). Lean's equivalence is
conditional on complete coverage of the inclusion-minimal
reserves, which is an exact finite check here.

The result assumes these exact synthetic demands, truthful
signals and a common active cap with no cost or delay to deploy
a feasible subset. Different demands or timing could leave some
fixed reserve unusable. There are no measured prices, welfare or
empirical findings about Land's thesis.

Reproduce with `python3 studies/verify.py manifest`,
`python3 studies/verify.py python --archive-shard latest`, and
`python3 studies/verify.py lean`. See [registration](../configs/minimal-reserve-coverage.json),
[replay archive](../studies/archives/competition-purpose-cp270-minimal-reserve-coverage.zip)
and [continuation](../prompts/270-next-research-step.md).
