# CP089: What the first renewal evaluation will test

**Prospective only.** This protocol locks a first comparison before
strategic outcomes are seen. No payoff matrix, best-response set, or
effect has been generated. The [machine-readable protocol](renewal-evaluation-protocol.json)
pins the independently checked [CP088 ledger](../studies/README.md#cp088-renewal-ledger)
and [CP087 design](dynamic-renewal-design.md). No change is made to
the physical game or to either competitor's opportunities.

A supplier gets one pilot and may compete for one additional paid
order. The aim is to see whether a stated public-benefit motive can
coexist with performance in that competition when the uncommitted
competitor can choose the same plans. This is not a test of survival
over many generations: the renewal payment is terminal, and the buyer
uses a fixed disclosed rule rather than choosing an optimal strategy.
The definition of a purposive vendor values realized add-ons, not its
record, promises or money paid to it.

## Registered support and coding

This first evaluation fixes the optional pilot add-on cost at one.
It crosses both opening balances, both settlement times, both record
accuracies, both investment settings and both renewal prices in the
protocol. That covers 32 physical settings and two purpose weights.
This reduced domain was chosen before outcomes to retain every
matched timing, financing, information and intervention control while
holding one technology cost fixed. The CP087 grid with cost two is a
separate future sensitivity, never an omitted adverse outcome to add
after inspection. The 14 CP088 checks are hand fixtures and not
strategic data, development calibration or a holdout.

Order settings by the listed product order, with indexes from zero.
The first axis changes slowest and the last changes fastest.
Within a setting enumerate all 48 named plan recipes in the registered
order, before applying the common opening affordability guard. Give
the same plan IDs and feasibility mask to each role and objective.
Here all 48 fit both opening balances, since the maximum pilot cost
is four with the add-on cost held at one. Verify this rather than
forcing all plans through the guard. Ties and variants differing only on a history that does not happen
are retained. The plan menu is constrained to CP087's sealed finite
recipes; it is not every adaptive policy a real actor could devise.

Use the same eight latent tapes and exact masses in each setting,
including tapes whose flip is ignored under perfect information. The
first two flags flip independently with probability one quarter; the
tie ticket is independent and fair, so the common denominator is 32.
A mirror swaps the two roles, their flags and plan IDs, and inverts
the ticket before comparing awards, balances and other outcomes.
Do not treat role swaps or chance paths as independent observations.

Actors score expected terminal cash for M, and expected terminal cash
plus the stated weight times actually delivered add-ons for P. Keep
both terms explicit. Reuse the type-blind physical ledger for M/M,
P/M at each weight, and the verified mirrored M/P. Buyer cash and
service value remain separate; buyer welfare and price are not
optimized. There are 96 non-mirror profile-settings. Do not copy
one profile's selected strategy into a different equilibrium claim.

## Three questions and what would change the conclusion

1. **Fixed-rival copy is a hard validity check.** For every feasible
   frozen M plan in role B, map every P best response in A into
   the separately constructed M menu by its full recipe,
   holding the rival, budget, rules and tapes fixed. Require that
   the copied recipe address the identical type-blind physical
   record for every tape. Objective scoring cannot mutate that
   record. Recompute the route independently on the declared
   oracle checks and reported witnesses, rather than assuming an
   enum label automatically yields the same plan. Compare its terminal material expectation with
   the maximum of **all** feasible A plans under M against that same
   opponent. A strict advantage over that maximum is a bug or scope
   violation. Never count that as a result. The copied plan need not
   be an M best response, and the opponent's behavior is not inferred
   after the role relabeling.
2. **Cash and capability channels.** Across each symmetric early/late
   pair of settings, compare the same plan pair and tape, including
   disabled investment as a separate matched pair. Capture relevant
   phase and action fields during each base ledger pass and join the
   symmetric timings by matching the four remaining axes, plan IDs
   and tape. Preserve these path fields during the base calculation,
   including the two anchor plan/tape combinations in all matched
   cells used for the anchor comparison. Six matrix moments alone
   cannot reconstruct these paths.
   Count the joint
   event that the focal vendor's upgrade is made early but not late
   and its paid renewal is delivered early but not late. Report this
   first as a physical path condition, not an optimized response.
   With both plans held fixed, trace final report, upgrade, ordinal
   rank, award, operating funds and actual delivery. The no-upgrade
   comparison can still move delivery solely through spendable cash.
   As a separate diagnostic, take the physical inputs and plans of
   the two named CP088 anchors, override only A's pilot timing from
   both-late, and compare symmetric early/late and focal early, with
   both upgrade states. Hold B's report, timing, capability and
   allocation rule fixed for the focal timing replay; B's ultimate
   award and service may change. These diagnostic paths are never
   separate equilibria or a test of natural causal mediation.
3. **Purpose recurrence and cash parity.** Enumerate the complete pure
   mutual-best-response support in each profile, with weak inequalities
   and no tie-break selection. In P/M report `Pr(d1_P=1 and paid
   renewal_P and d2_P=1)` and `E[C5_P-C5_M]` **on the same pair**.
   The registered possibility is an actual supported pair with the
   first quantity strictly positive and the second nonnegative.
   Report every pair meeting it, the smallest and largest joint
   probabilities over nonempty supports, and the per-cell number
   of qualifying pairs. If there are nonempty supports but no
   qualifying pair anywhere in this registered domain, the stated
   pure-plan possibility fails on the tested supports; empty supports
   remain unresolved. Never join maxima from distinct pairs.
   For each frozen rival separately, report the maximum recurrence
   across P's pure best responses, not across all feasible plans.
   Compare homologous A in M/M and P/M with ranges and overlap;
   changing both players' best responses cannot be identified as the
   causal effect of motive. Empty supports are recorded explicitly
   and never mapped to zero or to failure of mixed existence.

Retain negative paths, no award, voluntary refusal, inability to fund
base or add-on separately, awarded-but-unpaid events, verified and
unverified records, upgrade requested and not funded, capability,
actual paid renewal, terminal cash and cash at action deadlines.
Report buyer cash, buyer value, and each cost payer separately. The
matrix needs only exact sufficient statistics for choosing policies
and the joint result; supplemental pathway summaries should be
reproducible from the archived physical inputs and full plan IDs.
Always label the number of cells/support pairs behind any aggregation.

## Verification and resource bounds

No more than 589,824 undiscarded base-tape ledger evaluations
(32 × 48² × 8). Cache the objective-blind summaries; do not rerun
physical paths for different purpose weights. The two focal anchors
contribute at most 32 extra ledger calls (two anchors, two upgrade
states, eight tapes); symmetric controls use the matched base paths.
No horizon expansion is authorized here.

A direct representation for the solver can use six unsigned
two-byte integers per ordered pair: expected A/B cash, expected A/B
true add-ons, and joint repeated-delivery-and-paid-renewal probability
for A/B, each as a numerator over 32. Emit plan masks and per-cell
digest/index maps; keep full supports as packed bitmaps with a
fixed pair ordering, and retain every qualifying pair with its cash
and recurrence marginals recoverable from the matrix. Plan A changes
more slowly than plan B; the field index changes fastest. The
protocol specifies zero-based byte and bit offsets and byte order.
There are at most 884,736 bytes of matrix records and 27,648 bytes
of support bits before the separate report and checks. Cash, add-on,
and joint numerators are bounded by 384, 64 and 32. For cash
differences promote the two unsigned fields before subtracting.
Reject overflow or absent plan labels rather than saturating or
identifying duplicate recipes.
An independent checker must recompute the declared six plan pairs in
every physical setting on all eight tapes (at most 1,536 state paths).
Independently replay the lexicographically first qualifying A/B
plan pair in each qualifying P/M profile (at most 512 more state
paths); use only those rechecked pairs or the declared oracle and
focal anchor cases for prose examples. Independently re-run all
three timing arms in the named focal anchors, for both upgrade
states and all eight tapes (at most 96 ledger calls). Retain all
other qualifying pair IDs, not just the checked examples. Reconstruct
support from the recorded matrix independently and reject altered IDs, weights, cash, probabilities and support ties.
A spot-check is not an independent full reconstruction of every
physical ledger; report which work was done. If a separate full
optimizer rerun is too heavy for hosted tests, keep it exact and
local, and make hosted checks reproduce the bounded certificate and
registered primary report. State that difference transparently.

Proposed formal scope: fixed-rival copying, joint endpoint
conjunction, transfer conservation and role relabeling only. No
theorem or finite numerical result has been produced for this
strategic protocol. Linked timing, actual production, ability to
finance, competing offers and longer-run market data would be
necessary to interpret these mechanisms empirically.
