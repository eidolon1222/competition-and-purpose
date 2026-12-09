# CP109: the delivery fee follows the borrower

[CP108](priced-delivery-advance-protocol.md) froze a charge on actual
draws. This step checks the ledger and records who drew. It does **not**
solve the priced game. Same opening cash, buyer budget, plans, records,
work rules and payment timing as CP107. The lender pays for already
authorized work only. When the same earned invoice clears, the buyer
pays exactly its face. The lender gets its principal and fee; the worker
gets the remainder. No fee on undrawn invoices, no fee on other vendors,
and no extra resource expense from transferring the fee.

## A worked case

In the accurate-record case, hold plans A26/B0 and the rising buyer
rule fixed. A uses one unit of credit to pay for renewal work. B does
not borrow. At zero fee, both end with four. At a fee of one-half,
A ends with 3.5 and B still has 4. The buyer's five-unit first invoice
still debits five: the lender receives 1.5 (principal plus fee), and
A receives 3.5 at clearance. A's pilot and renewal add-ons still occur.
The fee changes that pair's cash comparison, not its held service.

If both borrow, both can instead pay the fee without breaking parity.
In the accurate A26/B26 falling case, terminal cash on average is
3.5 minus the fee for each; the second buyer slot nets +1. In the
A29/B29 rising case both borrow for paid **base-only** work, not an
add-on, and the second buyer slot nets −1. Other controls include
role reversal, unawarded and withheld work, no advance, undrawn fee,
and an isolated exactly exhausted face. A short face blocks the draw
before work; a short, wrong or duplicate charge cannot partially clear
a batch. The isolated small faces are not options in the game.

## Evidence and limits

- **Exact model:** 20,736 shared phase-0–3 paths, 165,888 unchanged
  fee-free physical projections (including all 1,792 CP106 probe
  controls), and exact reproduction of the published CP107 basis. The
  recipient addition is 20,736 records × 4 bytes, A1/B1/A2/B2 in CP107
  row order, numerator over 32. It preserves all slot totals, role
  swaps and zero-cap zeros. Across produced named paths, actual fees
  reconcile to the borrower identified by independent replay, not an assumed
  even split. The oracle checks 2,688 named and 1,536 extra
  nonprobe priced paths and compares weighted cash intercepts and
  recipient exposures in 528 rule/recipe/fee groups. The latter
  nonprobes do not trigger another production replay.
- **Lean:** 16 audited statements cover the arithmetic split, undrawn
  face, collateral, abstract funding and atomic-batch gates, and affine
  cash identities in the specified model. They do not prove Python
  refinement, real-world enforcement or equilibrium.
- **Interpretation:** fixed-path cash parity can fail at any positive
  price for a one-sided borrower and survive for two equal exposures.
  Neither statement says which plans are best replies at a fee, or
  what happens to competitive survival. Automatic least-cost borrowing,
  identical credit terms, and perfect settlement are assumptions, not
  evidence of voluntary take-up or collectibility.
- **Empirical boundary:** [QuickPay](https://doi.org/10.1111/jofi.12955)
  studies earlier government payment and employment, not this fee or a
  buyer's renewal choice. [Klapper](https://doi.org/10.1016/j.jbankfin.2006.05.001)
  studies receivables factoring; neither source calibrates this
  one-unit delivery-only loan. No claim of novelty from the fee split.

## Reproduction

`python studies/verify.py python` and `python studies/verify.py lean`
validate the registered CP109 archive with the pinned upstream archives.
For CP109 alone, extract its ZIP to a fresh directory, then run
`python hydrate109.py /path/to/this/checkout`, `python -m unittest -v`,
`python replay109.py` and `python oracle109.py` there; compare stdout to
`REPLAY.json` and `INDEPENDENT.json`. Do not replace hydrated predecessor
files with local lookalikes. Use [Prompt 109](../prompts/109-next-research-step.md)
for the separate priced-support step.
