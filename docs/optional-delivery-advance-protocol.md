# CP111 preregistration: let either seller refuse the delivery advance

**Design only.** [CP110](priced-delivery-advance-support.md) found no
positive-fee qualifier in the fixed menu: 48 zero-fee qualifiers lost
best-reply support and 48 kept support but lost cash parity. That test
charged the fee whenever a plan mechanically borrowed. It did not ask
whether letting competitors forgo the loan changes the supported pairs.
This design does not predict which way the comparison will go.

## What changes, and what does not

Each seller seals its existing base recipe and one flag, **allow** or
**refuse**, simultaneously before phase 0, before any tape is observed.
The flag applies to that seller's own named paid work only; it is not a
choice after seeing a signal, offer, winning slot, cash shortage, fee
realization or rival's flag. The fee is already a public parameter and
payoffs are solved separately at every fee; there is no later draw in the
price. Neither seller chooses the fee. The buyer's rule never reads the
flag. Both objectives and both roles get exactly the same flags and the
same 36 existing recipes, with the same information. The rival does not
observe the flag and then change the already sealed work preference.

Keep the exact two CP108/110 cells (43 noisy, 47 accurate), cap zero and
one, four buyer rules (disabled, fixed, rising, falling), five objective
profiles and common eight tapes with integer weights over 32. Keep opening
seller cash 4 each, the ordinary buyer's 9, the separate restricted buyer
balance of 5 at delivery, early pilot clearance, progress costs and
mechanical grants unchanged. Phase 0–3 accruals, verification, reports,
upgrades and cash are unaffected. Choose both paid orders before phase 4
work: first by the original report/upgrade/tape priority, second via the
same rule and other eligible seller. The faces remain 5 and 4 (second only
if granted). Neither seller can displace an order, change its face, take the
other's funding or introduce a new loan by refusing. No reoffer, reassignment
or grant change after refusal, underfunding or declining the order.

In phase 4 the same sealed work preference tries preferred add-on then
base, or base alone, or declines, exactly as before. If refusal is sealed,
the local quote has own cash only. If allow is sealed, the quote may draw
only the needed unit from the seller's separate one-unit subaccount, and
only against the authorized face. Undrawn means fee zero. At phase 5 use
the same full-batch validity checks and clear against the same face; the
seller receives the remainder after principal plus its own fee. No loan
before the work clock, draw sharing, double charge, repayment option, or
release of one seller's obligation due to the other flag. A fixed price
`f ∈ [0,1]` per actual one-unit draw implies principal plus fee at most 2,
below either valid face. It does not change the feasible quote on these
held contracts. Retain the isolated exact-face and short-face guard checks
outside the strategic menu.

## Comparison and precommitted hand checks

Compare the automatic arm (one **allow** plan per base recipe) with the
optional arm (both flags per recipe) in matched cell/cap/rule/objective and
fee rows. Reproduce the automatic arm against CP107, CP109 and CP110
pointwise, **restricting both played plans and unilateral deviations to
allow** for the CP110 equality check. The same allow/allow pair may change
support once refusal is a legal deviation. Merely finding equal physical
paths is not sufficient to conclude the supports match.

- **Accurate A26/B0, cap one, rising/disabled.** First reproduce CP110
  under automatic credit: at weight 1 the held pair loses support for
  `f > 0`; at weight 3 it does not, but it loses parity in both. The
  inherited A26 quote has own cash 2 and no upgrade: base costs 2
  and the preferred bundle costs 3. Allow can fund the bundle with one
  unit; refusal leaves a funded base, removing the paid add-on on this
  held work quote. At own cash 3, both fund that same bundle without
  borrowing. These hand checks do not assign payoffs or solve the optional
  game. Include the separate cash-zero, upgraded quote where even base
  cannot fund without the one-unit draw.
- Keep accurate **A26/B26 falling** (two borrowers under allow) and
  **A29/B29 rising** (base-only, adverse buyer net under allow). Refusing
  a named advance cannot reverse the other seller's independently funded
  quote. Test all flag pairs and both orientations, including the swapped
  tape, rather than assigning recipients from slot totals.
- Keep both-record false-positive/no-pilot paths in cell 43 and accurate
  **A0/B0** (no ticket used for a paid order), plus awarded-but-unfunded,
  own-cash-funded, base fallback, unawarded, offer-withheld, cap zero and
  fee zero. No false-positive record alone supplies recurrence.

At zero cap all four flag pairs must lift exactly from one physical
record, and all optional strategies retain their labels and tie status.
An allow/refuse physically identical row is still a valid duplicate; do
not treat a tie as a failed action or infer adoption from how a duplicate
was encoded. At cap one don't collapse plans globally based on a matching
payoff against one opponent. Do not retune a fee, cell or profile after
observing results. Report support and qualification coverage by matched
row and base-pair images with explicit flag lifts, not raw multiplicity
as a share of firms. A same-pair qualifier still requires both weak best
replies, positive pilot-and-paid-renewal add-on recurrence, and purpose
terminal cash at least rival terminal cash on that very pair. The M/M
control has no designated qualifier.

## Bounded execution, in two later increments

**Physical stage first.** Cache 20,736 unchanged phase-0–3 keys
(2 cells × 36² × 8). At most 82,944 rule/tape menus select both offers.
Check that a seller has at most one order per tape, buyer escrows are
distinct and funded by their original payer, and phases 4/5 share no
funding across sellers. Under those guards, compute each authorized
slot's local quotes at effective cap 0 and 1 on the same phase-3 cash
(at most 331,776 quotes), and combine them. Keep one cap-zero canonical
flag pair plus all four cap-one pairs: at most 414,720 combinations of
rule/tape/cap/flag pair, and 51,840 weighted coordinates before any
cap-one quotient. The uncompressed new basis can be exactly
`51,840 × 12 = 622,080` bytes: `<2H8B`, cash A/B, add-on totals A/B,
joint recurrence A/B, draws A1/B1/A2/B2, over 32. Retain recipient
identities, expected terminal cash, purpose utility inputs and full
report/ledger controls. Prove/check that compact moments do not replace
transaction-level guard and conservation checks. No full event dump.
Only consider affine pricing after the named and independently replayed
literal contests agree, including positive fees 1/4, 1/2, 1.

**Later strategy stage.** Solve both closed weak-reply intervals and
their intersection with the cash condition in every matched row.
Use integer amounts scaled by 32. At fixed rival option, group all legal
own payoff lines by their draw numerator (0 through 32), keep the maximum
intercept for each slope and retain every tied maximizer ID. Against
each candidate line, use these representatives as complete inequalities;
a strictly lower same-slope candidate has empty support and a tied
candidate is not dropped. Fix rival option and role before grouping.
Lift cap-zero duplicates exactly or check the full labeled expansion.
At most 17,107,200 slope inequalities across the 40 cap-zero and 40 cap-one
rows using that representation; audit both endpoints and adjacent open cells
and retain empty vs singleton intervals. The complete logical optional
table has 414,720 records; the 259,200 cap-zero-compressed records already
take 2,073,600 bytes at eight bytes each. Encode cap-one intervals with a
fixed ordered table of the 325 reduced fractions in `[0,1]` with denominator
at most 32. Rank each inclusive pair of endpoint indices lexicographically
by `(lo, hi)` with `lo <= hi`, starting at 1; reserve 0 for empty.
Each interval then fits in an unsigned 16-bit word; one little-endian
`<2H` record holds support and qualifier, in the frozen row and plan order.
The 207,360 cap-one records take exactly 829,440 bytes. Reproduce cap zero
from the exact CP110 stream with all four flag lifts. Additionally stream
canonical decoded row hashes, counts, unions, gaps and ordered named literal
certificates; replay must reproduce every pointwise record from pinned
inputs, and unknown codewords fail closed. No arbitrary loss of plan IDs or illustrative-only
test substitutions. Independent code must use a different geometry (literal
inequalities on preregistered pairs and an independently constructed
piecewise envelope for all weak-reply records).

For each new archive: at most 1,600,000 uncompressed bytes, four workers
and 15 minutes for each complete hosted job including prior gates. Require a
timed cold replay of the exact full gate before staging each executable
increment, with a 90-second reserve against the timeout; no new timing claim
is made here. Keep the two stages separately gated, and stop if a guard,
sample cross-check, deterministic lift, encoding bound or runtime budget
fails. Do not solve a favorable subset. [The lock](optional-delivery-advance-protocol.json)
pins the exact inputs, counting conventions and hand-audit samples.

## Strongest objection

The flag is sealed before the work need is known, so it models access to one
particular loan rule rather than bargaining or deciding whether to borrow
after receiving an offer. The invoice is protected and repayment is
perfect. Even if refusal preserves some purpose qualifier later, the
result would say nothing about actual take-up, profitable lenders, long-run
competitive survival or Land's broad claim. It is also possible that
equilibrium selection changes even if the set is unchanged; this study
does not model selection. [Barrot and Nanda](https://doi.org/10.1111/jofi.12955)
measure employment responses to earlier federal payment. [Klapper](https://doi.org/10.1016/j.jbankfin.2006.05.001)
describes sale of receivables. Neither is this pre-work advance or a
calibration of its fee, refusal or default rate. This is a preregistration,
not a new simulation, theorem, result or empirical estimate.
