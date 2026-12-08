# CP101: preregister strategic execution under the public buyer gate

**Design only.** CP100 checked 12 original and 12 mirrored traces,
not how vendors change their plans. This is a freeze for testing that
response later. There are no new ledger traces, strategic outcomes,
theorems, fitted beliefs, or empirical observations in CP101.

## 1. Hold the competition fixed

Use the exact CP099 cells `2,3,10,11,34,35,42,43` as the core
and `61,63` as separately reported continuity controls. The 48 global
labels, 36/48 held masks, three vendor profiles, all eight exact weighted
tapes, first price, clocks, 9 ordinary/5 restricted opening accounts,
and phase-3 affordability all stay unchanged. Both roles have the same
menu. This compares a disabled second slot (one shared reference per
cell, no second price) and, at each second price 3/4/5, a fixed offer
plus five CP099 belief schedules with two uniform tie choices each.
Preserve all named rows when a rule duplicates another. There is no
strategic buyer, ex-post veto, fallback supplier, order displacement,
new pricing margin, or belief updating.

Comparison holds first-slot chronology fixed for the **same** pair and
tape, not for selected plans in a reoptimized regime. An announced
rule can indirectly change first-slot outcomes by changing which seller
plans are chosen. Never compare across price or liquidity changes
without labeling those contrasts separately.

## 2. Store the eligible capability cut, not only paid weight

For each cell, ordered feasible pair and common tape, compute a
single legacy first-slot path. Let `D` denote the disabled-slot
projection. From the same pre-delivery state generate the fixed-offer
extension `F(P1)` at the first-price face; P1 is always one of
the registered second prices. If eligible, store the candidate's actual
public capability `k` just after first award selection and before
either renewal delivery action. Do not recover `k` from a paid
outcome or use any hidden plan or cash in the buyer rule. There is at
most one eligible candidate, so the two capability strata are disjoint.
If no first offer or no other positive report, there is no eligible
extension. An eligible but declined or unfunded offer still belongs in
its original stratum; a paid-base-only path may have wanted an add-on.

Use tape numerator `w` over 32. For each pair accumulate the baseline
`B = sum(w * D)` and the weighted same-tape difference for each eligible
capability: `delta[k] = sum over k of w * (F(P1) - D)`.
The vendor vector is terminal cash A/B, total pilot and renewal add-ons
A/B, and joint earlier pilot add-on plus paid renewal add-on A/B.
Also retain gross buyer service, ordinary outlay, no-first and
other-report-negative weights, and a per-role outcome histogram in each
eligible stratum. Count the five mutually exclusive forced outcomes:
declined, base unfunded, paid base by choice, paid base with add-on
unfunded, and paid base plus add-on. Paid weights `W[r,k]` are the sum
of the last three bins for vendor `r`; eligibility is the sum of all
five bins. The total of the two ineligible bins and every eligible bin
is 32. Invalid openings on a held menu are blockers, not missing rows.

Let `h[k]` be the announced policy's offer indicator at P2 and public
capability k (registration includes which way ties go). In the disabled
arm both indicators are zero and there is no price; they are both one
in the fixed arm. At a fixed pair, each unweighted field expectation is
its selected numerator divided by 32:

```text
add-ons, recurrence, gross service:
    N[field] = B[field] + h[0]*delta[0,field] + h[1]*delta[1,field]
terminal cash of vendor r:
    same projection + (P2-P1)*(h[0]*W[r,0] + h[1]*W[r,1])
second outlay:
    P2 * sum over both roles and capabilities of h[k]*W[r,k]
```

The price adjustment and second outlay are zero when disabled.
Ordinary outlay has zero increment and needs only the baseline.
The price adjustment is valid only because the second price cannot
finance the work that earns it, base cost and the award do not depend
on the invoice amount, and clearance is after delivery. If any of
those antecedents fails, stop instead of using the shortcut.
Restricted close is 5 minus the actual second outlay numerator divided
by 32. Ordinary close is 9 minus the unchanged expected ordinary outlay.
Gross service minus actual outlay is a **model** net, separate from
the buyer's stipulated expected score. Count withheld by the entire
omitted eligible bin mass, not just by omitted payments. Never subtract
refusal from eligibility.

Two hypothetical aggregates with the same paid total need not respond to
the same policy: if one has A's paid weights `(4,0)` and the other
`(0,4)` for `(k0,k1)`, the common fixed-offer slope is 4 either way.
A k1-only rule retains respectively 0 and 4 of that paid weight.
This is hand arithmetic, not a result about any simulated equilibrium.
The CP100 archive separately verifies a stipulated model trace with a
positive 1/2 forecast but base-only net −1, and a matching withhold;
it does not calculate the weight of either history in strategy.

## 3. Bound the calculation and its fallback

The 14,976 ordered feasible pairs are sorted by cell then ascending
global A/B label. Store one fixed-width little-endian record per pair:
eight unsigned weighted baseline fields (16 bytes), two unsigned
one-byte ineligible weights, then for k0 and k1 each seven signed
weighted increments (14 bytes) and ten one-byte outcome weights
(five per role, A then B). Therefore each record is 66 bytes and the
basis is exactly 988,416 bytes. The JSON freeze fixes exact field
order. Reject noncanonical lengths, offsets, masks, and an integer
overflow; use arbitrary precision for arithmetic before packing.

Cap production at 119,808 distinct base tape keys, 359,424
fixed-price extensions, 3,594,240 optional-policy path projections,
340 named environments and 1,020 vendor-profile rows. The preferred
implementation uses at most 119,808 equal-price extensions and
projects aggregate records, rather than replaying each price and
policy. Choose and lock one production mode before execution; keep
cost counters for calls, unique keys, and projections separately.
If the accelerated implementation cannot be trusted, a direct-price
fallback can walk the same legacy state once and compute three fixed
priced extensions on that same key, then select by the public gate
**without replaying** per rule. It has the same environment/profile
limits; this is a replacement mode, not a second run appended to the
first. It still must agree with the canonical basis, so an archive
need not ship three full price tables. An actual failure of affine
repricing, first-slot, eligibility or optional-vs-fixed/disabled
identity blocks publication in either mode.

Independent physical probes: four common feasible global ranks
(first, second, floor(menu size/2), last, zero-based) in both roles
as a 16-pair product per cell, all eight tapes. This is at most
1,280 independently reconstructed base keys and 3,840 fixed-price
literal extensions; optional decisions can select from these full
traces without another base replay. Report this verifier budget
separately, and include the CP100 frozen cases as unchanged semantic
controls. Don't search for replacement samples after observing results.
For every capability stratum that the production basis calls nonempty
but the deterministic probes miss, report this coverage gap and audit
the lexicographically first eligible production key recorded for
that cell and capability, reconstructing its trace independently; at most 20 extra base
checks and 60 extensions, not evidence about the proportions of the
other paths. Require an exhaustive structural scan of every packed
record, the eligible/paid status identities and recorded first witness
keys, but distinguish that scan from the bounded independent physical
reconstruction. If no auditable witness or raw chronology is available,
stop before a strategic headline. Require fixed/disabled, both ties and both opposed
schedules to agree on their same-tape projections, plus explicit
unfunded and refused controls. Reuse earlier physical replays only for
literal comparison; do not infer missing strata from overall slopes.

## 4. Fixed plans and all mutual best replies

For all 1,020 environment/profile rows, compare weights under the same
pair first, then compute exact vendor payoffs from cash plus the
registered purpose weight times total add-ons (material weight zero).
Both players can deviate to any plan in their common held menu. Compute
each player's exact ceiling at every opponent recipe, check both role
orientations by swapping plans, tape flags, tie ticket **and the role's
objective** (P/M becomes M/P), and retain **every** tie. Do not expect
P/M support to be symmetric when objectives differ. Do not use the joint add-on moment as the additive
objective; it's a separate recurrence check. A purpose pair qualifies
only if it is mutually a weak best reply, the purpose vendor has
positive joint recurrence probability, and its own expected cash is
at least its rival's **on that same pair**. Report M/M as an unlabelled
role-symmetric control with an all-zero qualification mask, not a
purpose result. For purpose profiles keep three classes:
at least one qualifier, nonempty support with none, and no pure pair
(unresolved). Report min/max of relevant supported outcomes when
nonempty, not a choice between tied solutions.

Report separately same-pair transitions at common P2, then movement
in the full sets after seller reoptimization, and show both outcomes
when rising and falling disagree (most directly at P2=4). Keep old
A26/B0 and B25 deviation accounting in 61/63 as continuity only.
No stable ranking from empty pure sets, no all-price or all-belief
headline from a single configured score, and no tail-risk claim from
an expected value. For all selected fixed and disabled cases, reconcile with exact
CP098 reference support and qualification wherever the profile applies.
The independent strategy check must compare the exact ceilings and both all-pair support/qualification masks, not a
sample of selected equilibria. At 48×48 dense indexing, two 288-byte
masks per row total 587,520 bytes; leave unheld indices zero and keep
lexicographic row order. Precompute the ordered two-bit offer masks for
every public rule and price. Prove through exact row aliases that 00 gives
the disabled physical projection and 11 gives fixed, distinguishing policy
metadata from physical equality; 01 and 10 pick only k1 or k0. Never
collapse named rows or ignore opposite selectors. Bounded archive space
is part of execution: the basis, both dense masks and maximum report
reserve 2,025,936 bytes of the 4,000,000-byte budget. Verify the remaining
space against exact compressed nested inputs (which count at their ZIP
file sizes inside the outer archive) and every other member.

## 5. Strongest objection and stop conditions

The gate responds to beliefs we stipulated, not beliefs inferred from
vendors or buyers. A new qualifying pair might owe its existence to
withholding by construction, or just to a buyer refusing an extra
order with no replacement. Buyer belief updates, repricing, plan
revisions, and displaced sales are excluded. Data to separate these
mechanisms would need eligible offers and nonoffers at comparable
posted prices; public information as known at decision time; vendor
pre-expenditure cash, attempted and actual delivery/settlement;
and documented substitution or market exit, including those who
never received an offer. This design cannot identify those effects.

Freeze the exact reconstruction formula, role bounds, and verification
rules before running the strategy analysis. Reject a result on price,
role or mask mismatch, an untracked or overlapping stratum, a skipped
counterfactual gate, a failed literal/independent strategic audit,
or publication and test limits. No novelty or verdict on Land is
asserted. [Frozen schema](buyer-strategy-execution.json) and
[Prompt 101](../prompts/101-next-research-step.md) define the next scope.
