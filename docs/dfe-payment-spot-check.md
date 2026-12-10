# DfE payment spot checks: a contract link is not a receipt link

**Source decision (10 December 2026).** Close the public-data fallback registered
in [Prompt 141](../prompts/141-next-research-step.md). The [DfE publication]
reports outcomes of particular contract checks, one level more specific than
payer-quarter totals. Its [July–September 2026 workbook] has three distinct
prime-contract procurement identifiers, but no public invoice rows. For the
proposed payment-to-investment-to-accepted-output study, this still leaves
no observable link. No model parameters or claims about Land's thesis change.

## Observed, not modeled

The original 6,496-byte workbook was retrieved 10 December 2026 and pinned
as SHA-256 `d5ec910f754496261b840e09e46dd13aadfb5062938d7a665bbdc17cdba1bf14`.
It has one sheet, Outcomes, with 13 columns and three populated data rows
(2–4), all with **8 September 2026 as the check date**, not payment date.
All three OCIDs are distinct, as are the observed prime/contract/date
keys. Empty template rows and validation lists are not checks.

| Contract label in publication | Checked | Stored rate paid within agreed terms | Check follow-up |
| --- | ---: | --- | --- |
| Media buying call-off | 0 | Nil, no rate | No; notes report no subcontract invoices yet |
| Early Years Delivery Partner (SENCO) | 32 | 0.4375, implying 14/32 (displayed 44%) | Yes; notes describe a planned discussion of accuracy and compliance |
| Teach.Lead.Change. | 4 | 1, implying 4/4 (displayed 100%) | No; notes say all four were paid within 30 days |

A denominator of zero is observed in the first row; the rate there is
undefined, not 0%. The blank further-information cell in the second row
is a different field state. The adjacent nil-return periods named on
the publication page are not observations of zero prompt payments;
their files were outside this check. Mathematically the two nonzero
rows imply 18/36 within **agreed terms** on these checked invoices.
This is a reconciliation, not a population rate, not a finding of
36 individual dates, and not an estimate of compliance with a common
30-day threshold. For example, 44% of 32 is 14.08; the raw exact 43.75%
implies 14. The publisher flags a planned accuracy discussion, so even
that count is conditional on the published rate and denominator.

## Why the join stops

- The OCID and prime-supplier fields permit identification of the
  procurement record, not of the subcontractor receiving any payment.
  The company-number column is preserved as labeled, without asserting
  a company-register crosswalk or linking it to a payee.
- No invoice number, recipient/tier, invoice/due/payment/clearance date,
  amount, fee, net usable cash, scheduled input spend, capacity event,
  or separately accepted later delivery is published in this workbook.
  The conditioning denominator for the intended causal comparison is
  therefore not available. Zero linked public records is **not** zero
  successful deliveries, late receipts, or actual transactions.
- The strongest alternative is that the authority obtained more than it
  published. [PPN 021, paragraphs 12–19] calls for a random sample of at
  least ten invoices when available, permits several evidence types
  including bank statements, and distinguishes that review from online
  outcomes reporting. The workbook alone does not establish which
  evidence each check used, representative selection of contracts,
  the full invoice universe, or that private records are absent.
  A public contract notice or award joined by OCID still can't supply
  the missing invoice-recipient and receipt-to-output links.

## Reproduction and follow-through

Run `python3 studies/dfe-spot-check/verify.py`. This checks the pinned
original, all 13 headers, three populated rows including the zero/Nil
and blank cells, exact raw rates and displayed values, and byte equality
to the [frozen projection](../studies/dfe-spot-check/observed.json). The
existing Python archives CI lane calls this replay. A separate direct
XML transcription independently checked the counts and denominator.
No new theorem, simulation, effect estimate, or causal test is claimed.
Keep [CP141](progress-finance-observation.md) as the distinct synthetic
nonidentification result. Work's Colombian firm/document audit is a
different lane. See the [continuation](../prompts/post-dfe-spot-check.md).

[DfE publication]: https://www.gov.uk/government/publications/dfe-payment-spot-checks-in-public-sub-contracts-2026-to-2027
[July–September 2026 workbook]: https://assets.publishing.service.gov.uk/media/6ae8b9b8232b813648f3758a/DfE_Prompt_Payment_Spot_Checks_Outcome_Q3_2026_to_2027.ods
[PPN 021, paragraphs 12–19]: https://www.gov.uk/government/publications/ppn-021-payment-spot-checks-in-public-sub-contracts/ppn-021-guidance-on-how-to-conduct-a-payment-spot-check-under-a-public-sub-contract-html#conducting-a-payment-spot-check
