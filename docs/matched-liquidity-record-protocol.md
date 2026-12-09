# CP103: preregister cash versus report accuracy on the same recipe menu

**Design only.** [CP102](../studies/README.md#cp102-capability-strata)
found no qualifying core pair, but at second price 4 its rising buyer
rule recovered the same 60 qualifying pairs as the disabled arm in two
continuity cells, per purpose weight. The contrast between old core 43
and continuity 63 changes opening cash, report accuracy and the original
menu. It cannot say which factor matters. This design changes only one
factor at a time in a fixed four-cell block, and separates the menu
comparison. No new contest was solved.

## 1. Freeze the block, plans, rules and information

Verify the zero-based CP098 physical order: pilot add-on cost, opening
cash, pilot receipt timing, record accuracy, upgrades, first price.
In every selected cell the pilot add-on costs 2, pilot clearance is
early for both vendors, upgrades are enabled, first face is 5, and
the enabled second face is 4. The record is accurate at (q=1);
at (q=3/4) an unverified report flips on its taped flag. A verified
report and the actual pilot add-on are distinct objects.

| Cell | Opening cash, each vendor | Record | Main recipes | Separate extension |
| --- | ---: | --- | --- | --- |
| 43 | 4 | noisy | 0–35 | none |
| 47 | 4 | accurate | 0–35 | none |
| 59 | 5 | noisy | 0–35 | 0–47 |
| 63 | 5 | accurate | 0–35 | 0–47 |

The 48 global IDs are the zero-based Cartesian product of four
booleans (real pilot add-on, verify, upgrade on negative report,
upgrade on positive report), then renewal mode decline, base,
prefer-add-on. Upfront pilot cost is `2 + 2*d1 + verify`.
The original 36 recipes exclude exactly labels 36–47: each costs 5
upfront in this high-pilot-cost block and is illegal at cash 4. The
main menu is the same for both vendors and every cell; the full menu
is compared **only within cash 5**, at the same accuracy and buyer
rule. A new better deviation when the menu expands is not a cash
effect at fixed choices.

Keep all eight tapes in CP102 order (flip A, flip B, first tie ticket
A/B), weights `9,9,3,3,3,3,1,1` over 32. Accurate and verified
records ignore the corresponding flags, but do not delete or
renormalize their tape mass. Opening accounts remain ordinary 9 and
restricted 5. Only the non-first, report-positive vendor is eligible.
Decision follows first award selection and precedes both work actions;
keep frozen phase-3 affordability, no fallback on refusal and no
ex-post veto. The sealed plans know the environment in advance.

| Buyer rule | Second face | Offer mask k0,k1 |
| --- | ---: | --- |
| disabled | none | 00 |
| fixed | 4 | 11 |
| rising | 4 | 01 |
| falling | 4 | 10 |

For rising, stipulated add-on beliefs are `r0=0, r1=1`, and falling
reverses them. At price 4 the offer score
`(3 + 2*r_k - 4)/2` is either −1/2 or +1/2, not zero. Buyer tie policy is
irrelevant here; retain vendor payoff ties and first award tie tickets.
Equal opening reserves do not fix outlay. A withheld or base-unfunded
second order does not spend, earn or clear; a cleared base-only order does
spend, but is not recurrent purpose delivery without a paid add-on.

## 2. Register the tests before reading new outcomes

**Fixed recipes and tape.** On the registered literal paths, retain
opening cash and actual stage-1 spending, reports, pre-delivery cash
and capability, first award and clearance, second eligibility,
withholding, unfunded work, delivery and clearance, and both buyer
accounts. Across all paired recipes report the exact cash, add-on,
joint and buyer moments and eligible/offered/withheld/paid masses
derivable from the packed basis; do not infer missing path history
from an aggregate. Keep the stipulated buyer score apart from modeled
net service minus spending. At common recipes, higher opening cash
adds exactly one unit to pre-upgrade cash for either role; the cheaper
arm has already received 2 and no eligible plan spent more than 4.
Both arms can pay any requested two-unit upgrade, so held-plan and
held-tape capabilities, reports, award and second gate decisions must
not change in the cash contrast. Only later affordability and realized
delivery can change; the sealed choices remain fixed. Where both vendors
have identical costs and receipts across arms, terminal cash rises by
one each and parity does not change; show both raw cash difference and
the change net of that endowment. At fixed cash, changing accuracy can
change records, capability and eligibility; retain first-slot changes
on the literal paths rather than mislabeling a second-slot cash effect.

For any exact numeric moment `Y`, compute cash differences
`Y59 - Y43` and `Y63 - Y47`; accuracy differences
`Y47 - Y43` and `Y63 - Y59`; and the signed interaction
`(Y63 - Y47) - (Y59 - Y43)`. Compare only common ordered
recipe IDs, same buyer rule and same tape, then weight. For set-valued
outcomes give membership changes on the common recipe IDs, not an
arithmetic interaction on one selected equilibrium.

**Hand checks, not new executions.** Lock pairs in the machine file and
their transposes. Under `A26/B26` on tape (no flip, no flip, A tie
ticket), both reports are positive and neither requests an upgrade,
so B is eligible at k0. After its cost-4 pilot and receipt of 2, B has
2 at lower cash and 3 at higher cash. Under fixed or falling, B can
deliver only base at 4 opening cash but can deliver base and add-on at
5. Rising withholds B in both arms. With B's taped flip set instead,
B's noisy report is negative and B is ineligible; accurate B is
eligible. Thus cash can affect work without affecting eligibility,
while accuracy can change eligibility without adding a unit of cash.
An independent false-positive countercheck uses A26/B1, B flipped,
A tie ticket: noisy B can earn a second base receipt without ever
delivering a real pilot add-on, while accurate B never becomes
eligible. No paid repeat-purpose count follows from a false positive.
For A29/B29 with no flips and A ticket, upgrades are funded in both
cash conditions, B is k1, and its pre-delivery balances 0/1 make B
unfunded/base-only under rising. With both recipes verified (12/12),
or with neither potential flag set, altering q cannot change a
matched trace apart from reporting its input configuration. Keep a
disabled/withheld ledger check even when final receipt totals match.

**Same rival, then complete reoptimization.** For M/M, P1/M, P3/M,
M/P1 and M/P3 compare every unilateral recipe including tied best
replies. Material maximizes own expected cash, purposeful maximizes
own cash plus integer weight (1 or 3) times total realized add-ons.
Purpose qualification requires a single supported pair with both
positive expected joint real pilot and paid renewal add-on and cash
at least the rival, for the purposeful side. Use the same rule and
support definition in the role mirror. Material controls have no
qualifier by definition. Report the full support and qualifier masks,
empty pure support separately, material and purposeful deviations
and ceilings, and which terminal/coupled chances drive the differences.
Do not declare a dominance, mixed equilibrium or survival result.
Compare CP102's historic A26/B0 and B25 as exact held recipes, not as
a prediction. Reuse earlier outcomes only for the identical cell,
rule, menu, timing and role; comparing cell 63's 48-menu output with
cell 43's 36-menu output never identifies liquidity.

**What would falsify an explanation?** If the common-menu qualifier
masks match across cash at the same accuracy, do not claim that cash
restores qualification for that contrast, even if a fixed plan spends
more. If they match across accuracy at the same cash, do not claim
record precision restores it there. If both pairs of contrasts are
null, say so, even if expanded menus differ. A change at only one
level of the other factor is conditional, not a general effect. A
nonempty support with no qualification is not an empty game. If a
supposed timing, tie, recipe or account invariant fails, stop and
report it instead of fitting a post hoc story.

## 3. Bounded execution contract for the next run

Pin CP099/101 JSON and CP095/098/100/102 archive bytes. A record is the
same capability-stratified 66-byte CP102 object. There are 5,184 unique
matched-menu pairs, plus 2,016 extra cash-five pairs, not 4,608
additional pairs. Total 7,200 records / 475,200 bytes. Use CP102's cell
43 and 63 exact records once, after verifying hashes, index and both
disabled/fixed projections against the earlier controls. CP102 cell
61 stays an archived no-upgrade endpoint control, not a fifth
factorial cell. The new basis needs exactly 28,800 legacy tape keys
from 47/59 and at most one equal-price extension per eligible key.
A changed dependency, missing record, or nonidentical predecessor
projection is a blocker; do not silently substitute a new sweep.

Check CP095's disabled/equal-price cash/add-on/joint moments and
CP098's overall paid slopes on all 7,200 records; reconstruct CP098's
price-4 fixed six moments too. Produce 80 primary and 40 full-menu
logical rows (including mirrors). For every basis record, verify all
caps, partitions, role and price invariants; independently recompute
all 120 rows of ceilings/support/qualification from the packed
basis. A second non-importing literal oracle checks the 14 opening
pairs in each of four cells, six higher-cash extension pairs at each
of two cells, all eight tapes, and four gates: 544 distinct tape
keys / 2,176 projections, plus the 24 pinned CP100 literal controls
separately. Gate projections are not unique legacy simulations.
The machine lock binds these lists; no cherry-picking from a new
solution. The canonical panel readout includes all heads/ties and
all matched moments on the common menu (reconstructible without
a second main replay); report incidence as counts of tested cases,
not empirical frequencies.

Bound archive to 40 members and 1,600,000 uncompressed bytes, excluding
the indexed existing input archives whose hashes are rechecked. At
most eight workers and a 15-minute hosted job; keep archive replay
compact (basis read + exact strategic and independent checks, no
second main ledger pass). Record actual call counts. If the gate
budget is exceeded, preserve the design and report the blocker.
Use exact arithmetic, independently review the published bytes,
perform current core/Python/Lean/archive gates and register a new
prompt. A scoped Lean check in the implementation may certify the
budget and hand thresholds only; this design adds no theorem.

**Strongest objection.** Better records, ample opening cash and an
exogenous buyer score do not create a competitive market. Planned
outside orders, buyer substitution, adaptive contracting, funding
costs, joint demand and long-run selection are absent. An empirical
design would need independently varied early cash versus information,
observed fee obligations and cleared receipts, report truth and
errors, eligibility, alternatives not purchased, and buyer/vendor
behavior against common opportunities. Do not equate reported
truth, a purchased order, repeated purpose, welfare, growth or
evidence for/against Land. These are prospective finite contrasts.
