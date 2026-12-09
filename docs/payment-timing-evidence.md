# Payment timing in four reported UK government quarters

E01 asks whether faster receipt of an invoice payment enables a supplier to invest in and complete its next contract. The [prospective plan](payment-timing-plan.md) fixed the payer, fiscal year, thresholds, missingness rule and descriptive fallback [before extraction](https://github.com/eidolon1222/competition-and-purpose/commit/9adb1c6e43fa6c2c3d364328650db7db69d8f9ab). The selected dataset is the UK Department for Science, Innovation and Technology's public [prompt-payment series](https://www.data.gov.uk/dataset/e4fe7ab9-3ee2-429a-886e-19d2b714e412/dsit-prompt-payment-data), licensed under the [Open Government Licence v3.0](https://www.nationalarchives.gov.uk/doc/open-government-licence/version/3/). Contains public sector information licensed under that licence, © Crown copyright.

## What the public records measure

Each row reports one payer-quarter, with percentages of invoices paid within five and thirty days of receipt. The middle column subtracts the two published percentages. The over-thirty-day column is the complement of the reported within-thirty-day percentage on that quarter's published denominator. Numerical differences inherit the sources' rounding. There is no invoice-count denominator or vendor identifier in these four release tables.

| Quarter | Within 5 days | Days 6–30 | Over 30 days | Within 30 days | Publisher's release |
| --- | ---: | ---: | ---: | ---: | --- |
| Apr–Jun 2024 | 71.23% | 25.39% | 3.38% | 96.62% | [Q1](https://www.gov.uk/csv-preview/66d0607b7038067f2090d721/dsit-prompt-payment-data-apr-2024.csv) |
| Jul–Sep 2024 | 93.35% | 5.96% | 0.69% | 99.31% | [Q2 underlying CSV](https://assets.publishing.service.gov.uk/media/6728e6d9541e1dfbf71e8b26/dsit-prompt-payment-data-jul-sep-2024.csv) |
| Oct–Dec 2024 | 94.93% | 4.85% | 0.22% | 99.78% | [Q3](https://www.gov.uk/csv-preview/68495ab53a2aa5ba84d1dec0/dsit-prompt-payment-data-oct-dec-2024.csv) |
| Jan–Mar 2025 | 93.29% | 5.92% | 0.79% | 99.21% | [Q4](https://www.gov.uk/csv-preview/6849593538cd4b88e2c7da95/dsit-prompt-payment-data-jan-mar-2025.csv) |

For example, 96.62 minus 71.23 gives 25.39 percentage points of invoices between the two thresholds in Q1. All four requested quarters have both readings. The Q2 web preview displays only two columns. Its full CSV contains the thirty-day field and repeats the Q1 results. Future quarters left blank in that interim file are populated from their own later releases. The [source transcription](../studies/payment-timing.csv) lists every direct source. The [294-byte Q2 release](../studies/dsit-jul-sep-2024.csv) is included in its original encoding, SHA-256 `b96ed0f3a6acea56f2e8d5a3c9e96199ac0d966ea5f872c4ebe2187ad6aeb6ef`. No annual invoice-weighted rate can be calculated from these four percentages alone.

## What would identify the proposed mechanism

The reports lack invoice dates and values by supplier, contractual due dates, actual clearing dates, disputes, subsequent investment and delivery, unsuccessful bidders, and an identified policy change. Quarter-to-quarter movement could reflect workload, invoice mix, administrative processing or differences in which invoices enter the denominator. The figures establish variation in reported payer timing. They do not identify a supplier's liquidity, completion response, motive, or competitive persistence.

A future test needs stable supplier and order identifiers linking invoice receipt, approval, clearance and next-order delivery; at least one independently justified timing shock and a comparison group with similar demand; pre-treatment trends, handling of unpaid and disputed invoices, and evidence on supplier exit and spillovers. Barrot and Nanda's [US Quickpay natural experiment](https://doi.org/10.1111/jofi.12955) is relevant design precedent. Its employment outcome, setting and data access are different. No replication of that paper was attempted and no second dataset was selected.

Reproduce the table with `python studies/payment_timing.py`. Add `--refresh` to verify the four live CSVs, subject to publisher availability and revisions. The local calculation and source-row checks ran on 9 December 2026. This is a completed descriptive measurement and a negative feasibility finding for the causal question. See the [empirical continuation](../prompts/payment-linkage-next.md).
