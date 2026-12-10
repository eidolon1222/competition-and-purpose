# CP141 source decision: upstream finance is not cleared supplier cash

**Decision.** Stop the intended U.S. supplier-liquidity calibration.
[Appendix J] supplies an aggregate comparison, not a row-level bridge
from an advance to the same supplier's usable balance and next work.
The official PDF host returned HTTP 503 for both originals in the
cloud; its published page index was readable, but the original bytes
and visual chart could not be pinned. We therefore do not publish a
DoD data fixture, PDF checksum, a repaired chart, or a calibration
parameter. The report below distinguishes an access limit from the
missing link in the publication as indexed. It does not assert DoD
itself never obtained the underlying records.

## What the public source does and does not show

The indexed [Appendix J methodology][Appendix J] describes a selected
review of 22 prime contracts, two progress payment requests each,
and 745 associated subcontract invoices across the two reviewed
periods. The requests came from early 2020 and the latest submitted
before March 2022. These are selected reviews, not a matched-invoice
panel. In particular 745 is not the denominator of the 2022 late share.

- **Dollars (printed pp. 3–4 / PDF pp. 251–252).** The indexed
  narrative describes about $517 million of additional progress
  payments in the review, including about $13.3 million in additional
  progress payments reported for nine first-tier subcontractors.
  This is financing, not all supplier invoice payments. Reimbursing
  costs to the prime does not mark a supplier receipt. Indexed chart
  labels differ from the separately printed total by $1 when summed;
  absent the original visual, neither the exact reconciliation nor
  the reason for the difference is verified. Do not assign that
  difference to a recipient or estimate a dollar pass-through rate.
- **Timing (printed p. 5 / [PDF p. 253][timing]).** As indexed,
  average observed invoice-to-payment days were 32.4 and 34.4.
  Reported average terms were 32.0 and 34.6, respectively. Using
  the report's own comparison to terms, that is 0.4 days later than
  terms versus 0.2 days earlier, even though elapsed payment time
  rose by 2.0 days. Terms are stated relative to invoice receipt;
  the paid clock was described as invoice date to paid date. These
  subtractions describe the printed means, not matched invoice
  lateness or a bank-clearance clock. The [main report][main-study]
  states a separate selected 2022 late share; it is not the same
  statistic. We do not infer missing period counts.
- **Linkability.** The inspected public tables/figure do not expose
  identifiers tying a prime award or payment request to a named
  subcontract invoice, actual payee bank clearance or cash release,
  the supplier's dated input/investment purchase, and accepted later
  work. Published means and ranges are not row-level dates. None of
  these missing links is a zero, failed delivery, or no receipt.
  Selection, changed terms, dispute/acceptance delays, composition
  and independent sources of cash can explain patterns without the
  proposed financing mechanism.

This complements rather than repeats [E01's payer-quarter evidence][e01]
or [Work's Colombia pilot][work-pilot]. Work's pilot links 60 invoice,
supplier and contract keys and still lacks dated investment and
independent invoice-level acceptance. It is not a fallback DoD sample.
[Work PR6][work6] owns the separate continuing-market claim; neither
review branch is changed here. No new equilibrium calculation.

## A separately verified synthetic comparator

The [UK reporting guidance][uk-rule] distinguishes receiving the full
amount without a finance fee from a supplier bearing a fee or receiving
less than the full amount. In the latter case the reported clock can
use the payer's settlement with the finance provider, subject to the
guidance's qualifications. The availability question records the
existence of an offer, not whether one particular invoice used it.
The two rules were checked in an original dated HTML capture, SHA256
`2ca459e8a74990904b94290cb129019dcd58543d8793d7e46415939063575129`,
282,631 bytes acquired 10 Dec 2026 UTC. This is a measurement example
under the stated rule, not advice about current filing or a U.S. rule.

One invented £100 invoice allows optional day-15 finance at a £3
deduction, otherwise paid direct on day 60. The buyer settles on day
60 on either path. Assume no other reserves, transfers or bank delays
and an input costing £90 at day 30.

| Path | Finance available | Reported days | Usable at day 30 | Can fund £90? |
| --- | --- | ---: | ---: | --- |
| Accept fee-bearing finance | Yes | 60 | £97 | Yes |
| Decline | Yes | 60 | £0 | No |
| Accept full, fee-free finance (control) | Yes | 15 | £100 | Yes |

Equivalence applies to the two reporting fields in the synthetic
example and its identical other reporting inputs, not to all documents
or every finance product. A verified receipt timestamp, net credited
amount and financing terms would break this particular ambiguity.
Having the cash only makes the outlay feasible. It does not establish
investment, accepted delivery, valuation of purpose, or survival.

**Verification.** Five focused Python checks and four standalone
Lean 4.19.0 declarations verify the comparison. Lean proves there is
no classifier from this *modeled* observation pair alone that correctly
recovers affordability for every synthetic path; this is not a proof
of the guidance itself or its empirical prevalence.
[Archive](../studies/archives/competition-purpose-cp141-reported-cash.zip).
Keep the U.S. no-go separate until original bytes and sufficient
linked fields can be verified. [Next bounded decision](../prompts/141-next-research-step.md).

[Appendix J]: https://www.acq.osd.mil/asda/dpc/pcf/docs/finance-study/DoD%20Study%20Appendix%20G%20-%20J.pdf#page=251
[timing]: https://www.acq.osd.mil/asda/dpc/pcf/docs/finance-study/DoD%20Study%20Appendix%20G%20-%20J.pdf#page=253
[main-study]: https://www.acq.osd.mil/asda/dpc/pcf/docs/finance-study/FINAL%20-%20Defense%20Contract%20Finance%20Study%20Report%204.6.23.pdf#page=61
[uk-rule]: https://www.gov.uk/government/publications/business-payment-practices-and-performance-reporting-requirements/duty-to-report-guidance-to-reporting-on-payment-practices-and-performance#reporting-these-statistics-when-supply-chain-finance-is-used
[e01]: https://github.com/eidolon1222/competition-and-purpose/blob/1656cd5e5ca4e8928d666a66a34264080d489e43/docs/payment-timing-evidence.md
[work-pilot]: https://github.com/eidolon1222/competition-and-purpose/blob/daddf115af750a392f722a70c8da08dc42fbef16/docs/supplier-linked-payment-pilot.md
[work6]: https://github.com/eidolon1222/competition-and-purpose/pull/6
