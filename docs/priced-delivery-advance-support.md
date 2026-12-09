# CP110: the purpose qualifier exists only at zero fee in the fixed menu

**Exact finite model, not an empirical finding.** CP109 showed that a
fee changes the borrower's own cleared cash without changing its held
service or the buyer's outlay. This step solves both players' responses
at every fee in the frozen interval `[0,1]`, rather than presuming the
same plan pair will be chosen. The fee is per one-unit draw, not APR.

## Result

Across 80 matched cell/cap/rule/objective rows and 1,296 common plan
pairs per row, 808 pair-row memberships have weak pure support at some
fee. Of these, 688 remain supported across `[0,1]`, and 120 are supported
only at `[0,0]`. There are no positive-fee entrants in this design.
**All 80 rows still have pure support at every fee.** This is not a
failure of equilibrium existence.

A purpose qualifier is stricter: both plans must be best replies,
the purpose-oriented seller must complete positive pilot-and-paid-renewal
recurrence, and it must have at least its rival's terminal cash **on the
same pair**. There are 96 qualifying pair-row memberships at zero,
including mirrored roles, and no qualifiers at any positive fee. These
are not 96 independent firms or distinct recipes. Of the 96, 48 lose
pure support at positive fees; the other 48 remain supported but no
longer meet cash parity. Zero-cap, noisy, fixed and falling cases have
no qualifiers at any fee; all 96 zero-fee cases occur in the accurate
cell with credit available under the disabled or rising second-slot
rule.

## Same borrowing, different reasons to fail

Hold the accurate, cap-one, rising case A26/B0. At no fee both end
with four. A alone borrows. At a positive fee A still completes the
same work but ends with `4 − fee`; B stays at four. At purpose weight
1, A25 and A31 tie A26 at zero without borrowing. Any positive fee makes
either a strictly better reply for A at this rival plan. The exact
support interval of A26/B0 at weight 1 is `[0,0]`.

At purpose weight 3, the same A26/B0 remains a pair of best replies
throughout `[0,1]`: the increased weight on completed add-ons is enough
for the modeled choice. But the cash comparison is again `[0,0]`.
Stronger purpose can preserve the behavior as a best reply without
preserving cash parity. CP109's both-borrower case also shows that
paying the same fee can preserve price-adjusted parity, but parity
alone does not turn a non-best reply into support or create recurrence.

## Verification and limits

One exhaustive solve checks 7,257,600 nonself deviation inequalities
from the exact, joined CP107 and CP109 bases. The independent alternative
reduces same-slope deviations to upper envelopes and matches 103,680
interval records byte for byte, plus 3,564 independent endpoint and
adjacent-cell checks. All 80 fee-zero masks match CP107. The 40 no-credit
rows are unchanged for all fees, and mirrored roles and objective
profiles match. Empty records and singleton ties are kept. Six focused
Python tests and 17 standalone Lean statements check the interval
arithmetic, positive/negative/zero slopes, closed intersections, and
same-pair cash test. Lean does not prove Python refinement or the
institutional assumptions.

Both sellers have the same menu, but affordable borrowing is automatic
on a plan that needs it, and repayment is certain. The result is
conditional on those terms and on pure, one-shot plan comparisons, not
on how real competitors select strategies, finance work or survive.
It neither settles Land's broader claim nor estimates a market fee.
[QuickPay](https://doi.org/10.1111/jofi.12955) studies earlier federal
payments and employment; [Klapper](https://doi.org/10.1016/j.jbankfin.2006.05.001)
studies factoring receivables, not this automatic delivery advance.

Run `python studies/verify.py python` and `python studies/verify.py lean`.
To check just this archive, extract it to a new directory, run
`python hydrate110.py /path/to/this/checkout`, then
`python -m unittest -v`, `python solve110.py`, and `python oracle110.py`;
compare the last two outputs to `REPLAY.json` and `INDEPENDENT.json`.
The 829,440-byte `INTERVALS.bin` is eight bytes per pair in frozen row
order, four per interval `(lo numerator, lo denominator, hi numerator,
hi denominator)`, first support then qualifier. A four-zero block is
empty; `[0,0]` has positive denominators and is not empty. Endpoint
fractions are reduced, exact and closed. [Next design](../prompts/110-next-research-step.md)
separates the fee from compulsory use of credit.
