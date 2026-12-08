# CP091: isolate pilot cost from losing affordable plans

**Prospective only.** This sensitivity fixes its comparisons and checks
before computing any new payoffs or best responses. Baseline
[CP090](../studies/README.md#cp090-strategic-renewal) found no
cash-parity/recurrence pair in its tested pure support. This protocol
does not extend that result to the higher cost. The
[machine-readable registration](renewal-cost-protocol.json) pins the
published baseline bytes and the unchanged [CP089 protocol](renewal-evaluation-protocol.md).

## One cost, two comparison rules

The pilot add-on costs 1 in CP090. Here its alternative costs 2. Change
only that pilot cost; leave renewal add-on and base service costs,
payment and capability rules, the buyer's award rule, both opening
balances, both settlement times, both record accuracies, both investment
states, both renewal prices, and all eight latent tapes unchanged.
Neither role gets different opening opportunities when its motive label
changes. Both use the same sealed 48 recipe IDs in the CP089 order, with
unaffordable recipes marked unavailable.

**Worked opening check.** A balance of 4 can fund a base pilot (2),
pilot add-on (1), and verification (1). When the pilot add-on costs 2,
the total becomes 5. All 12 recipes that select both add-on and
verification then become unavailable at balance 4. They remain
available at balance 5. At balance 4 with the higher cost, both roles
keep exactly IDs 0–35; IDs 36–47 are unavailable. This is arithmetic
about the opening guard, not a payoff result.

| Arm | Pilot cost | Menu at opening cash 4 | Menu at opening cash 5 |
|---|---:|---|---|
| F1: full feasible | 1 | IDs 0–47 | IDs 0–47 |
| H1: held common | 1 | IDs 0–35 | IDs 0–47 |
| F2: full feasible | 2 | IDs 0–35 | IDs 0–47 |
| H2: held common | 2 | IDs 0–35 | IDs 0–47 |

The held menu is the intersection of feasible recipes at both costs,
not a new intervention on later spending guards. H2 is exactly F2.
H1 at opening cash 5 is exactly F1. Never reevaluate those aliases as
independent results. With cash 4 the F1→H1 menu check still requires
new best-response maximization on **both** restricted menus; filtering
the old support would miss plans that become best replies when a
deviation disappears.

1. **Held-menu cost, H1→H2.** Same available plans and tapes; only the
   pilot add-on cost changes. Later cash, capability and optimal
   choices can respond.
2. **Natural-menu total, F1→F2.** Each cost keeps its feasible recipes.
   This combines the change in cost with any change in available
   opening plans. It is not the identifiable cost-only comparison.
3. **Opening-menu check at cost one, F1→H1.** Changes just the opening
   menus under the cost-one ledger. Report it beside both contrasts;
   do not subtract different supports to call a gap causal mediation.

## Decision and reporting rules

Read the same 32 ordered physical cells at each cost. At each arm and
cell report all weak pure mutual best responses for M/M, P1/M, and
P3/M (M scores terminal cash; P adds 1 or 3 per delivered add-on).
Verify the mirrored M/P calculation without treating it as another
observation. Preserve all ties, including distinct IDs with
indistinguishable reached histories. Mark unavailable recipes
separately from available non-best replies.

On each supported P/M pair, check positive probability of delivering
the pilot and paid renewal add-ons **and** expected P cash at least
M cash, on that same pair. Store every qualifying pair. Report
qualifies / nonempty with no qualifier / empty and unresolved, with
counts for both denominators. A qualifying H2 pair disproves the
zero-qualification claim on this matched high-cost domain; it need
not imply a real performance advantage. If no pair qualifies, restrict
the conclusion to nonempty pure supports at this one sensitivity.
No empty case is a zero, evidence against mixed support, or a loss.
For each nonempty support record individual cash, signed gap, and
recurrence ranges; closest cash gap among recurrence-positive pairs is
undefined if there are none. Record every label transition and retain every changed support ID
across the three contrasts, not just favorable transitions. Decode
plan IDs by XOR of the full support rows and identify additions versus
removals from the corresponding source row; avoid expanding all
changes into verbose archive records.
Separately compare A's cash ranges between corresponding M/M and P/M,
and report maximal recurrence over all tied P best replies to each
fixed feasible B.

Fixed-rival copy keeps the cost, arm, roles, rival plan, and latent tape
unchanged. Check that the copied recipe addresses the same physical
record. Compare its cash to the maximum over **all arm-feasible**
A recipes at that B; a strict advantage over that maximum is a bug,
not a finding. Do not compare it to B's cash, a max in an unavailable
recipe, or a new equilibrium response.

## Pathway controls, verification and budgets

Use exact CP090 c1=1 bytes for F1 and H1. Use one c1=2 type-blind physical
matrix. Evaluate only feasible ordered pairs at c1=2; no zero-valued
records for infeasible pairs. Sum 16 cells × 36² × 8 and 16 × 48² × 8:
460,800 new base-tape calls, at most 691,200 bytes for the six uint16
moments per pair. Chance, index order and signed differences stay exact.
Support keeps 2,304 logical bits per row with unavailable IDs zero.
There are 96 fresh F2 support rows and 48 new H1 support rows, 41,472
bytes total. Dropping M/M gives 96 qualification rows, 27,648 bytes.
The report covers all 384 logical rows, 240 distinct including the
96 archived F1 rows. Keep aliases explicit. Preserve per-cell index
maps, masks, and path and matrix digests.

Within c1=2, match early/late by all other axes, plan pair and tape.
Retain timing transitions and negative paths in the same manner as
CP090, including investment-disabled controls, spendable balances,
delivery and funds at decisions, and buyer cash/value/cost separately.
For cross-cost comparisons, cached CP090 moments permit matched
**expectation** differences on common recipes, not arbitrary joint
per-tape cost effects. Compare full per-tape paths across costs only
for the already recorded focal anchors. Do not claim to reconstruct
those paths from six moments elsewhere.

The two CP090 declared anchors use the same plans (29,1) at opening
cash 4 and (40,1) at opening cash 5. Both are affordable at cost 2:
their focal opening debits are 4 and 5, respectively. Compare both
symmetric timing arms and focal-A-early, at both investment states and
on all eight tapes. Reuse the symmetric arms during the base traversal;
at most 32 extra focal-A ledger calls. If the pinned guard and actual
feasibility disagree, stop; never substitute another recipe.
Record the anchor as unavailable if required, not as no delivery.

Independently replay six prescribed ordered pairs per c1=2 cell,
identified by ranks in the sorted allowed IDs (−1 means last);
at most 1,536 paths. Independently replay the lexicographically first
qualifying pair in each of at most 96 distinct new P/M rows (768
paths) and the 96 anchor paths. If any lower-cost H1 first qualifiers
require review, those are individually budgeted spot replays (at most
256 of the 768 qualifier paths), not a cost-one base sweep. Use only
independently rechecked pairs for reported worked paths. Rebuild all support and qualification
bits from the recorded matrices with a separate checker; verify
weights, ties, unavailable bits, mirrors and the F1 cache. An exact
local repetition may verify the same physical sweep; it is not a new
arm. Hosted checks may reproduce the bounded certificate and
registered primary report instead of rerunning the whole traversal.
Archive at most 40 members and 4,000,000 uncompressed bytes.

**Strongest objection.** Holding the opening recipes doesn't hold
later liquidity, capability, or strategic behavior fixed. Further,
getting one terminal renewal under a fixed buyer is not the same as
routinely financing future production. Tests can localize sensitivity
to the modeled cost and opening menu, not explain real firm survival
or estimate market effects. This protocol contains no new payoff
matrix, strategic result, theorem or empirical evidence.
