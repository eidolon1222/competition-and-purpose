# CP112: refusing credit can keep the cash and lose the add-on

**Held paths only.** [CP111](optional-delivery-advance-protocol.md) froze
one ex ante allow/refuse flag per vendor. This ledger changes only the
vendor's finance for its own authorized paid work. It does not choose
either flag in response to information, let one vendor take the other's
loan, change the funded offers, or choose new policies for either seller.
No new best replies or equilibrium outcomes were solved.

## A worked case at the common half-unit fee

Hold accurate reports, cap one, the rising second-offer rule and recipes
A26/B0. A has two units for an assigned job. The base work costs two;
the base plus add-on costs three. B has no paid work.

| Same first invoice | A allows credit | A refuses credit |
| --- | ---: | ---: |
| Cash paid by first buyer | 5 | 5 |
| Paid work | Base and add-on | Base only |
| Lender's receipt on the invoice | 1.5 | 0 |
| A's terminal cash | 3.5 | 5 |
| B's terminal cash | 4 | 4 |
| A's pilot-plus-paid-renewal add-on recurrence | 1 | 0 |

When A borrows, the buyer's five-unit debit is split between A and A's
lender. Refusal saves the fee and the cost of the add-on. Cash parity in
this held pair improves, but that is not preservation of purpose delivery.
In a different held case, A29/B29 with the rising rule, both can finance
base-only work under allow. With both refusing, neither can afford even
base despite having the same two offers; there are no paid invoices. In
A26/B26 with the falling rule the paid second slot's buyer net goes from
+1 with both allowing to −1 with both refusing. Do not equate vendor cash,
number of paid jobs or buyer surplus.

## Replay and evidence limits

- One unchanged 20,736-key pre-work prefix, 82,944 rule/tape menus and
  101,376 distinct local slot/facility quotes. The local quotes combine
  into 414,720 canonical physical projections, with 207,360 literal
  paired role/tape checks and exact cap-zero flag lifts. The richer
  automatic CP107 basis and CP109 borrower basis are reconstructed
  byte-for-byte, as is the CP109 positive-fee named control receipt.
- 51,840 weighted coordinates in the 622,080-byte `BASIS.bin` use the
  registered `<2H8B` record. The two cash, two own add-on, two joint
  recurrence, and four role-and-slot draw numerators share denominator
  32. Cap zero uses the 36 base recipes with four deterministic flag
  lifts; cap one has all 72 options in base/flag order for each role.
- Of 248,832 matched tape/rule/flag comparisons to allow/allow with cap
  one, 37,872 changed the work/credit quote. 12,016 lost an add-on and
  26,176 lost paid base work; these subsets overlap. These are counts
  of finite matched comparisons, not observations, causal estimates
  for firms or frequencies under an equilibrium. Orders and faces stay
  fixed, but a buyer does not pay an unearned invoice.
- An independent literal implementation agrees on the 10,752 priced
  named paths and independently checks 12,288 additional frozen paths,
  2,880 weighted price groups and all packed row invariants. Seven
  Python tests include malformed batch non-posting, short-face quotes,
  unchanged rival funding, false positives and withheld awards. Ten
  Lean statements check the conditional gating and cash arithmetic; not
  whole-program refinement or empirically valid rules.

**Strongest objection.** Holding the orders fixed gets a clean physical
comparison, but misses any change in entry, bidding, repayment or choice
after the order. The real-world evidence is not a calibration:
[QuickPay](https://doi.org/10.1111/jofi.12955) studies earlier approved
public payments, and [Klapper](https://doi.org/10.1016/j.jbankfin.2006.05.001)
describes sale of receivables. Neither is the delivery advance here.
Certain repayment and an ex ante flag remain assumptions. No comparison
of selection, real price or survival has been made.

Reproduce with `python studies/verify.py python` and
`python studies/verify.py lean`. To replay this archive alone, extract it
to a clean directory, run `python hydrate112.py /path/to/checkout`,
`python -m unittest -v`, `python replay112.py` and `python oracle112.py`.
Compare the last two outputs to `REPLAY.json` and `INDEPENDENT.json`.
[Next](../prompts/112-next-research-step.md): solve the expanded choice
set, with the original allow-only game as an exact comparator.
