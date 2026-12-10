# CP137: Register the last-tender response to one more upkeep charge

**Decision: register, do not solve here.** [CP134](continuing-tender-terminal-response.md)
let both sellers respond at H3. Against that H3 score, every reached
history had a singleton supported B value. [CP136](continuing-tender-post-charge.md)
then held choices fixed and found 40 zero-weight comparisons in which
the same ticket and paid-B indicator hid a one-unit difference in
financed capacity after L. The next test asks whether that difference
changes pure opening support and its score ranges when both sellers can
adjust, instead of evaluating only previously supported choices.
[Machine lock](../configs/continuing-tender-late-response.json).

## What changes, and what cannot

Take the 288 literal CP134 histories and 40 candidate keys. H1,
C's H2 policy and B's literal H2 actions, tickets and dispositions do
not change. Both H3 sellers observe the same full public prefix and
simultaneously pick their original opening actions. Keep the CP133
menu unchanged: wait, withdraw, kit-wait, ordinary or upgraded bids
at 3 or 4, base or add-on; only the new entrant has an outside option
and seed, and a previously withdrawn B has no operating action. A
legal menu applies the original individual status, kit and pre-award
cash gates, not an outcome-dependent screen. Both can bid, buy a kit,
imitate and make the same selected work choices when identically
situated. Sample no tickets: use the exact uniform physical tie support
with raw rank and identity, or a single null ticket when no award.
Other firms wait in H3 and L. In H3 a winner may execute or fail once;
failure refunds the buyer. No reoffer, credit, new price, side transfer,
priority change, or owner-payout tie-break.

The comparison keeps identical physical H3 outcomes. The reference
scores B by its own K3 plus (9/16) times w for a newly paid B add-on,
and D by its own K3. The late endpoint replaces K3 by K4 with no
other score change. Weights are 0 and 3; extra add-on input costs
are 0 and 1. K3 is financed capacity just after H3. On L, everyone
waits, the new founder stays outside, no order is placed, active firms
owe one, kits age after payment, and ordinary capacity is at most one
for three cash. Default records but does not pay any shortfall. No
new paid point or recapitalization is permitted. Prior H1 and H2
points are sunk in these conditional games. Track cash, payout,
status, capacity, and actual service separately.

## Why selected-work ties need not pick the rival's payoff

At a fixed legal opening and physical ticket, the execute/fail
toggle touches only the selected firm's production inputs and wholesale
settlement, the buyer's escrow/retail/dividend and the household's
payment/service. No posting credits or debits a nonselected firm's
cash before the charge. Its status and kit already follow its own
opening actions; its upkeep, sweep, expiry and following L transition
are functions of its own state only. The buyer's original escrow is
returned or settled before the next date and its opening balance is
restored by its own sweep in either branch. If B loses, B's own H3
paid-add-on indicator is zero in both branches. If D loses, D has no
paid-add-on term. Hence the nonselected player's objective at either
endpoint is constant under this toggle. At a maximizer tie the
winner's objective is constant by definition, so every retained
disposition has the same payoff vector *for this game*. Do not select
one disposition merely to report a unique delivery or cash outcome.
No award has one physical reading and no selected decision.

This is a ledger argument under the locked rules, not a new Lean
theorem. The execution must verify the losing role's H3 state, H4 state
and score invariance for **every** selected ticket, including off-support
tickets. Failure of that check is a stop, not permission to insert a
tiebreak or select a convenient continuation. Pre-award funding must
also be independent of the rival's unilateral move when own action
and prefix are fixed. If that check fails, the proposed feasible-action
best-response algorithm is not licensed.

## Response and comparisons to report

Per endpoint and weight, retain every winner-score-maximizing
disposition, average exact payoff vectors over physical tickets,
then test both players' unilateral deviations across **every legal**
opening with the other's opening fixed. Keep all equal maxima and
empty support; no probabilities over supported pairs. Separately
hold D to its kit floor/base opening and execution at both endpoints
and let B optimize subject to the same gates. This is a comparator,
not an equilibrium restriction or a hidden favored move. For each
history and weight, compare H3 vs H4 support identities, disposition
sets, B and D score sets and lower/upper endpoints, and held D
benchmarks. Empty sets stay empty, not zero; report singleton,
multiple, and empty cases and intervals without selecting a path.
The old H3 response, held score, and selected-work ties must reproduce
CP134. At CP134-supported dispositions, the H4 projection must
reproduce CP136 before any new response outcome is interpreted.

**Worked case:** On CP136's costly B-winning floor/kit ticket, B
executes or fails and leaves H3 cash 4 or 2 with capacity 2 in both
branches. At L it pays 1; ordinary capacity becomes 1 or 0, with no
new sale, and D's cash and score are unchanged by B's choice.
This predicts a local strict B work preference at weight 0, not which
openings survive. **Adverse control:** from B cash 4 with no carried
kit, if both wait and D joins with seed 3, H3 draws no award. B/D
cash is 3/2 after H3 and 2/1 after L; both still active with K4=0.
This is a hand-checked legal no-award branch, not a support claim.

## Exact coverage and budget

Inherited CP134 topology: 32 H2 roots, 288 H3 histories, 40 candidate
keys, 4,320 canonical and 34,176 literal attempted pairs. The literal
scan accounts for 19,680 rejected and 14,496 legal pairs, 16,640
tickets (2,848 no awards) and 30,432 dispositions. Compare every
normalized complete H3 and H4 matrix before deduplicating the 248
repeated keys. Store a lossless raw-rank map and literal dated ledger
digest per full history; do not hash away the raw ranks or collapse
distinct tickets with equal scores. Stop upon unexpected topology,
source or normalized matrix mismatch. Each literal paired ledger
path has five dates for H3 and six with L. At most one extra five-date
gate replay per attempted opening: 95,040 calls and 505,632 dated
rows per complete reconstruction. Separate legacy controls and
regressions have their own bounded, already registered gates.

Use exact integer scores multiplied by 32: physical scores have
denominator at most 16 and fair expectation adds at most a factor
of two. For both endpoints and weights scores are integers in
[0,118] on this scale. Prespecify a lossless receipt: ≤32 bytes for
each of 4,320 canonical attempted cells for gate codes, role order,
ticket/disposition masks, state records and payoff/check fields;
one raw-rank byte per literal ticket, plus ≤512 bytes of IDs and
verification hashes per history and ≤2,048 bytes per key for
axis support/bounds. Preserve physical postings through the pinned
source replay and non-importing receipt, not a claim that the
compact matrix stores every transaction. Combined with at most
1,100,000 bytes for code, reports and separately labelled controls,
the maximum uncompressed archive budget is 1,484,256 bytes,
below 1,600,000. Use pinned upstream archives instead of copying
every older report. Four workers total, 810 seconds per local
cold lane; if exact replay or archive gates cannot fit, report
indeterminate rather than dropping deviations or histories.

**Strongest objection:** this changes the endpoint's valuation,
not the available market. It jointly changes the valuation effects
of payment and kit expiration with no later demand or strategy.
It could remove a dominated work choice yet leave opening support
and every comparative score unchanged. Either result is useful,
but neither tests mixed equilibria, H1/H2 reoptimization, long-run
business survival, actual supplier behavior, or Land's broad claim.
Stop this line rather than adding more held dates if the opening
supports and score sets do not change; if the late endpoint does
shift them, isolate a co-signed witness and adverse case, not a
claim of persistence. Work still owns integration and recurrent
funded entry. [Execution prompt](../prompts/137-next-research-step.md).
