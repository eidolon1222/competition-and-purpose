# CP113: refusing credit does not restore paid recurrence at cash parity

**Exact finite computation.** When both sellers can refuse delivery
credit in advance, refusal can support a plan that pays better but drops
the recurring add-on. Across the frozen cases, no positive fee lets the
purpose seller both deliver the add-on in the pilot and a paid renewal
with positive probability and match the rival's expected cash on that
same best-reply pair. This is a result about the sealed-plan model, not
evidence that actual borrowers refuse credit or that purpose loses in
real competition.

## Matched comparison

Replay [CP112's audited ledger](optional-delivery-advance-ledger.md)
without changing any physical path. For each of 80 setting/profile rows,
compare the CP110 allow-only strategies and unilateral deviations with
the common sealed allow/refuse menu. Paid buyer orders, eligibility,
repayment certainty, buyer rules, working costs, and report tapes are
unchanged. Neither seller can decide after learning the tape.

For each rival plan, a seller's weighted score is
`(cash numerator + weight × add-on numerator − fee × draw numerator)/32`.
Group deviations with the same draw numerator, retain the highest
intercept and all IDs tied there, and intersect the resulting exact
closed inequalities. Intersect both sellers' weak best-reply bands.
On the same pair, separately require positive joint pilot-and-renewal
add-on delivery and nonnegative expected **cash** difference after fees.
A tie at exactly zero is not support at a small positive fee.

## What changes and what does not

- The allow-only control reconstructs all 103,680 CP110 records
  byte-for-byte, all CP107 zero-fee masks, and the 48/48 split between
  losing strategic support and retaining support but losing cash parity.
- All 80 optional rows have at least one pure pair for every fee in
  `[0,1]`. In the cap-one arm, after projecting each set of four flag
  combinations back to its base-recipe pair, 120 row/pair memberships
  appear on the whole domain that were empty in the automatic arm and
  72 expand from zero-only to the whole domain. These are counts of
  finite possibilities, not shares of a market.
- The **qualification** union does not change, even at the base-pair
  level. All 96 original zero-fee witnesses remain. Each has two labels
  because either flag of the non-drawing rival works; the count of 192
  labels does not imply twice as much delivery. Only the eight accurate
  cap-one disabled/rising purpose rows qualify at all, and only at zero.
  No noisy or cap-zero row qualifies, and neither fixed nor falling
  qualifies even with accurate reports.

### Work one pair by hand

Use the accurate cell, rising rule, and recipes A26/B0. A allows and
draws once; B never draws. Final expected cash is `4−f` versus `4`; A
completes two add-ons, one in each period. A can instead refuse in the
same recipe: cash becomes `5` versus `4`, but only the pilot add-on
remains. With purpose weight 1 the two scored payoffs are `6−f` and
`6`. The no-borrow plan is one of the tied best replies at zero and is
strictly better than borrowing at every positive fee. The refuse pair
is supported on the whole interval but never qualifies. With weight 3,
borrowing remains supported on the whole interval (`10−f` versus
`8` for refusing), but the purpose seller still has less **cash** for
every positive fee. The game has not selected a pair or forecast take-up.

## Evidence boundary and review

The compact result has 207,360 cap-one records, plus 207,360 logical
cap-zero labels recovered by exact lifts of 51,840 representatives. The
Farey-32 encoding has 325 reduced prices and 52,975 nonempty closed
bands. Zero encodes empty, not the singleton at zero. Independent code
uses exact upper envelopes for 414,720 cap-one role/rival/plan reply
intervals and literal full deviations at 25,680 endpoint and open-cell
probes. Both decoded cap streams and the weak-reply stream match.
The archived reports also retain changed base-pair images, gaps, held
cases, and every encoded tie.

**Machine-checked:** eight standalone Lean declarations cover signed
affine comparisons, same-slope strict dominance and equal ties, closed
bounds, the separate same-pair cash comparison, and inactive-credit
flag invariance. They do not certify the Python solver or a real
lending system.

**Empirical context, not calibration:** [QuickPay](https://doi.org/10.1111/jofi.12955)
studies accelerated approved payment, whereas [factoring](https://doi.org/10.1016/j.jbankfin.2006.05.001)
is a receivables sale. Neither supplies a price or adoption rate here.
The strongest objection is that the game seals refusal before the award
and assumes collectible invoices; it omits application, post-award
information, lender response, default, and selection. It cannot
establish welfare, long-run competitive survival, or a verdict on Land.

For replay, run `python studies/verify.py python` and
`python studies/verify.py lean` after installing the pinned Lean toolchain.
See the [archive](../studies/archives/competition-purpose-cp113-optional-support.zip)
and [next research prompt](../prompts/113-next-research-step.md).
