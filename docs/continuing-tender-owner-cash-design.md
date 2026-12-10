# CP139: Register a symmetric cash tiebreak for the final tender

**Decision: register, do not solve here.** [CP138](continuing-tender-late-response.md)
found that material rival D could wait rather than submit an otherwise feasible
bid in some supported final tenders. Its post-upkeep financed
capacity could be zero either way. That result is about an objective
with a coarse capacity score, not a finding that cash returns cannot
affect competition. Test the smallest change that separates those
explanations: keep the exact checked H3/H4 ledger and both primary
scores, then compare net cash only when a seller's primary score ties.
[Machine lock](../configs/continuing-tender-owner-cash.json).

## What counts as each firm's cash

Measure the same H3-through-L window for both roles. Let X be opening
operating cash, Y be terminal operating cash, and P be the change in
the cash balance of that firm's owner account across these two dates.
S is the H3 founder seed, 3 for entrant D whether it joins or stays
outside, and 0 for incumbent B. The secondary score per physical
disposition is **Y + P − X − S**. Keep the four components and
the role's identity/audit trail separately. X is B's spendable balance
at the end of H2, not its historical owner distributions. D has no
H2 firm account; X is 0. Any B owner cash already collected before
H3 is excluded by the change-of-balance window.

Derive P from actual net postings to the precise owner account, then
reconcile it to the ledger balance difference. Include firm sweeps
and estate exit payouts, and include D's outside founder receipt if
it does not join. Charge S once in both D branches: receiving the
three units outside is then exactly zero net, not an extra return
or an extra loss. The seller's operating and owner cash together
are counted once, so a transfer between its two accounts cannot
improve its secondary score. A buyer payout, household refund,
another founder's allowance or recorded unpaid charge is not a
seller receipt. Use only actual paid charges; default does not
impute a new liability or value for an expired kit. Never classify
a founder who stayed outside as a firm that exited.

The CP138 compact table alone does not store enough owner cash to
do this. Its recoverable literal ledger does: the pinned CP127
source supplies each firm's identity, dated account postings,
initial outsider reserve, founder allowance, sweep, charge and
exit payout. The complete raw-rank mapping and paired replay
recover the corresponding cash before and after each disposition.
Carry every older firm's posting through reconciliation, but score
only the two H3 players. Preserve CP138's initial outside-reserve
normalization. H3 and H4 fund the same market paths as before.

## One tightly controlled comparison

- **Placebo:** reproduce CP138 under its unchanged H3 and H4
  objectives, including all legal moves, raw ranks, disposition
  masks, pure supports, held D values and complete score sets.
- **New arm:** only the H4 evaluation with neutral and costly
  add-ons (0/1), both caps and origins, and B's weights 0/3.
  Primary B is K4 + (9/16) × w for its own new paid H3 add-on;
  primary D is K4. For both, the second key is the net cash
  above. Compare pairs of exact expectations lexicographically,
  not a weighted sum and not a frequency over equilibria.
  Re-optimize selected work at each physical ticket, then
  average both score components over the original fair tickets,
  then test every unilateral **opening** deviation. Fix the
  rival action within each deviation, not an old selected outcome.
  Retain every joint tie in work and opening and any empty pure
  support. A cell with no award is a single null ticket.
- Continue to report B's optimized values against D's fixed
  kit/floor/base and committed execution separately, under both
  objectives. Do not equate that fixed policy with mutual
  support. Report each seller's complete primary/secondary
  score pairs and coordinate projections; do not combine
  unmatched extrema. Compare score ranges and response sets
  directly rather than propagating any choice to H1/H2.

**Why ties do not require a choice on the rival's behalf.** At
fixed opening and raw ticket, only the winner incurs input costs
and receives the wholesale proceeds if it executes. The buyer's
cash and retail/refund postings touch no other seller wallet.
Nonselected sellers' H3/H4 states, charge, sweep and payout
depend only on their own opening and balance. Their founder
allowance and owner balance change are therefore invariant to
the selected seller's work; their own paid signal is unchanged.
Both payoff coordinates of the losing role must be checked
for every toggle, before analyzing support. Stop if that fails
or if the original separate pre-award funding gates fail.
The argument does not assume that cash or actual service is
unchanged for the winner, even when its primary score ties.

## Hand controls before any new solve

Use the [CP138 worked key](continuing-tender-late-response.md):
fresh origin, cap 4, extra cost 1, incumbent B cash 4 with no
carried kit. Against B's kit floor/base bid, D can stay outside:
it gets 3 outside, subtracts S=3, and scores (0,0). D joining
and waiting pays one at H3 and one at L, has terminal cash 1
with no owner receipt, and scores (0,−2). These are two direct
deviation readings, not a new game solve. Under the tiebreak,
waiting loses to outside at that fixed B bid. But outside already
allows B to score 1 in the CP138 capacity-only support at weight
0. Losing one waiting configuration need not eliminate B's
upper endpoint. A D founder who instead joins and withdraws at
H3 pays the charge and receives estate cash 2; S=3 makes its
score (0,−1), distinct from both other routes.

**Adverse control:** hold D waiting at that same key and take
weight 3. B executing its kit floor/base bid has Y=3, P=0,
X=4, S=0: primary 1, cash −1. Executing its kit floor/add-on
has Y=2 and primary 27/16 from the paid point, cash −2. The
higher primary still wins the comparison despite worse cash.
Neither reading asserts that the opening sits in pure support.
As boundary controls preserve a prior B withdrawal, a recorded
unpaid charge, a cap sweep and a kit expiry; validate receipts
and net cash once, not as new owner recapitalization.

## Coverage, budget and stop rule

Keep CP138's 32 roots, 288 full histories, 40 candidate keys,
4,320 canonical attempted and 34,176 literal attempted openings,
14,496 literal legal cells, 16,640 raw-rank tickets with 2,848
nulls, and 30,432 physical dispositions. Reuse the paired
ledger traversal (80,832 calls and 434,304 dated rows in CP138,
hard caps 95,040 and 505,632); no extra economic run per objective.
CP138's normalized matrix and both no-secondary endpoints must
first reproduce byte-for-byte. Require equality also for the new
normalized receipt over repeated keys, with separate literal
postings digests. Source and budget mismatch are no-go conditions.

The largest closing cash cap is 8. By seller-local cash
conservation net is at least −(X+S) and at most the maximum one
wholesale award of 4. Hence conservative −8 through 4 per
seller (including D seeded 3), and −16 through 8 at expected
scale 2. B/D each have independent owner account and cannot use
the fresh founder allowance on L. Primary expected scale stays
32, up to 118. Extend the 32-byte CP138 cell with exactly eight
signed secondary bytes (two sellers × up to four dispositions)
and two lexicographic support/work mask bytes (one per weight).
Unused fields zero; full raw-rank span remains one byte per
literal ticket. Allow up to 512 bytes per literal history and
2,048 per key, plus 1,100,000 bytes for code, reports and
separate controls. The ceiling remains under 1,600,000 unpacked
bytes; use four workers and 810 seconds per local cold lane.
Independently verify entire receipt, one arithmetic implementation
with no production imports, and both actual paid and unpaid
entries. Halt on incomplete coverage rather than sampling moves.

**Strongest objection.** This makes liquid cash worth one per unit
in both the firm and owner wallet only as a secondary preference.
It ignores capital depreciation beyond the locked L, liability
valuation and risk, and may deliberately favor staying outside
when funded participation loses cash. It does not identify a
real profit objective. If waiting drops but another opening gives
the same upper score, report the changed mechanism without
claiming the score range collapsed. If no qualifying set changes
beyond already irrelevant work ties, stop this endpoint line.
If it matters, report exact cases and nulls, not persistence,
empirical selection, or a claim about Land's general argument.
[Execution prompt](../prompts/139-next-research-step.md).
