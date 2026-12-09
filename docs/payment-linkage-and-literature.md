# Payment linkage and the scope of the joint-outcome benchmark

## Can an earlier payment fund a supplier's next delivery?

**Feasibility decision, 9 December 2026.** The UK now publishes some contract-level payments with supplier identifiers. The US Quickpay study supplies a policy comparison and investigates employment. Neither inspected source establishes the full sequence from a spendable receipt through investment to subsequent accepted delivery. E01 remains a completed description of four DSIT payer-quarters, April 2024 to March 2025. The quarterly percentages have no published invoice-count denominators, so even their invoice-weighted annual average is unidentified. [E01 report and source files][e01]

| Candidate | Linkage and access | Which comparisons can it support? |
| --- | --- | --- |
| UK Payments Transparency Register | A public entry gives the supplier, contract, payment date and amount. The specification includes supplier, procurement and contract IDs. Some IDs can be unavailable when an earlier contract notice is absent. The reporting obligation generally covers individual payments above £30,000 including VAT on in-scope contracts whose procurement commenced on or after 1 April 2026. Published amounts exclude VAT. [Register][register] · [Cabinet Office guidance, §§9–10, 15–24, 29–36][fields] | The two displayed dates measure payment by the authority and upload to the register. Subtracting them gives a publication lag. Computing settlement delay requires invoice receipt or due date. One payment may cover multiple invoices. Small, unpaid and exempt items fall outside the mandatory payment records. The fields provide neither supplier investment nor independent acceptance of a later delivery. The mandatory cohort begins after E01's observation year. |
| US federal Quickpay, Barrot and Nanda | The authors use public federal contract records to identify exposure to the 2011 acceleration. Their study documentation describes receipts from one Defense payment system in 2010 Q3–2014 Q3, linked by contract ID, and establishment employment linked through a Dun & Bradstreet identifier. The source payment microdata were proprietary and the NETS establishment panel fee-based. Public Census workforce measures aggregate to county and sector. The journal lists a replication package (DOI 10.37214/jofdata.1). The ZIP download did not complete in this review, so access to individual files in the release is unverified. [Study, data section][bn-data] · [Journal supplement][bn-archive] | Exposure to eligible contracts before the reform lets the authors compare changes with less-exposed firms, including firms whose contracts already qualified for accelerated payment. They report employment gains at treated firms and evidence of labor-market spillovers. The receipt sample is limited to one payment system, employment is an establishment outcome, and county employment has no supplier-order key. The documented analysis does not measure capital expenditure followed by accepted work on the next contract. [Published study][bn] |

A payment register can change its apparent coverage even when total spending is identical. Consider two £20,000 invoices on the same qualifying contract. Two separate £20,000 payments each fall below the reporting threshold. A single £40,000 payment that settles both falls above it. Counts of published payments therefore cannot serve as counts of eligible invoices. This example follows from the reporting rule. [Cabinet Office guidance, §§21–24][fields]

**What would make a causal test feasible?** Define eligibility before settlement and retain every eligible invoice and every subsequent tender opportunity, including disputed/unpaid invoices, unsuccessful bids and supplier exits. Link dated receipt, approval, due date and clearance to supplier and order IDs, investment or input purchase, and a buyer's dated acceptance of subsequent work. An independently documented shift in settlement timing across otherwise comparable contracts could support a predeclared comparison. Check treatment differences in pre-reform trends and demand, spillovers to competing suppliers, and coverage of firms with no later award. Stop if the clearance clock, eligibility denominator, subsequent work or credible timing contrast cannot be recovered. The present review did not estimate a new effect or assign supplier motives.

## What is the mathematical contribution?

Three primary studies locate the registered calculation in the literature.

| Prior result | Relevance to this benchmark |
| --- | --- |
| Aumann (1974) studied how correlated randomization expands attainable equilibrium payoffs. [Original paper][aumann] | Here each seller's private filing coin is independent conditional on the public cue. Any unconditional dependence must come from the specified cue and its fixed probabilities. Combining two equilibria by introducing another shared lottery changes that experiment. |
| Gilboa and Zemel (1989), §1.2, posed the existence of one equilibrium delivering stated expected payoff thresholds to all players. [Original paper][gz] | Joint qualification has a similar quantifier. This ledger asks about two different observables, a seller's relative spendable cash and an actual paid-service event. A separate favorable policy for each observable does not supply a joint witness. |
| Avis, Rosenberg, Savani and von Stengel (2010) enumerate two-player Nash equilibria using faces of best-response polyhedra. [Original paper][avis] | Exact enumeration has established precedents. The study's specific contribution is to reconstruct payments, retain coherent cue policies and classify joint qualifications across credit windows in a frozen finite procurement model. The interpretation relies on the registered tie rule and information structure. |

[e01]: https://github.com/eidolon1222/competition-and-purpose/blob/1656cd5e5ca4e8928d666a66a34264080d489e43/docs/payment-timing-evidence.md
[register]: https://payments-transparency-register.supplier-information.find-tender.service.gov.uk/
[fields]: https://www.gov.uk/government/publications/procurement-act-2023-guidance-documents-manage-phase/guidance-contract-payment-information-html
[bn-data]: https://www.hbs.edu/ris/download.aspx?name=17-004.pdf
[bn-archive]: https://afajof.org/supplements/
[bn]: https://doi.org/10.1111/jofi.12955
[aumann]: https://www.ma.huji.ac.il/raumann/pdf/31.pdf
[gz]: https://www.tau.ac.il/~igilboa/pdf/Gilboa_Zemel_Nash_Complexity.pdf
[avis]: https://doi.org/10.1007/s00199-009-0449-x
