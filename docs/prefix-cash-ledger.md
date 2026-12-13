# CP229: two obligations cannot spend the same credit

[CP228](payment-clock-admission.md) prevents a public payment record or a
private notice from being treated as usable funds. But checking each bill
against the same admitted credit still ignores what an earlier bill spent.
CP229 adds a synthetic running ledger before any strategic use.

**Worked example.** Start with 40 units. An admitted 60-unit credit on day 1
makes 100 available; paying the first 60-unit obligation leaves 40. On day 2,
the naive check for the second 60-unit obligation still sees 100 because it
ignores the first debit. The running ledger has 40 and refuses the second
request. If a distinct 60-unit credit is actually admitted before the day-2
request, both obligations settle. The two paths even end with the same
balance of 40, so the closing balance alone would miss the difference. Their
stipulated public and notice signals match at day 2. Changing only the
notice date changes the observation but leaves the full cash trace intact.

## Exact synthetic result

The 96 preregistered cells vary the credit dates (including unknown), a
second credit's evidenced usable amount (30 or 60 against face 60), and both
request dates. The cost of each distinct request is fixed at 60 before any
signals. Credits enter before requests on the same day. Requests on the same
day follow supplied order, not an economically optimized priority.

| Settled | Cells |
| --- | ---: |
| Neither | 20 |
| First only | 24 |
| Second only | 32 |
| Both | 20 |

The isolated check overstates settlements by exactly one in 24 cells, all
first-only ledger cases, and agrees in the other 72. These are comparison
counts over a deliberately chosen grid, not estimated probabilities. The
independent oracle recomputes accrued credits minus past accepted debits and
matches all 328 recorded prefix events. The archive retains every failed,
second-only, and tied-day case. Event IDs prevent replaying a credit or an
already-paid obligation; a rejected request leaves no debit and can be
rechecked later. A face-only or not-yet-admitted credit is never spendable.

## Verification and limits

Fourteen Python tests include exact prefix conservation, same-day ordering,
same-amount distinct credits, conflicting duplicate IDs, insufficient
funds, and both outcomes of a retry. Ten audited Lean 4.19.0 declarations
check conservation for isolated credit/debit transitions, no debit without
sufficient modeled funds, failure, idempotency, and finite examples. Lean
does not establish equivalence to the Python implementation or certify
identity, cash source validity, or payment authorization. Conflicts are
rejected offline before the trusted synthetic fixture runs.

This is still a one-owner, bounded accounting experiment. An asserted
amount and admission date are inputs, not evidence that the cash really
settled or was unencumbered; real debits, credit holds and priorities may
change availability. No new empirical observations, loan or grant
mechanisms, or game changes. The five-entry public fixture is replayed
unchanged and still cannot identify privately spendable funds.

[Registration](../configs/prefix-cash-ledger.json) ·
[Offline source, Lean and exact report](../studies/archives/competition-purpose-cp229-prefix-cash-ledger.zip) ·
[Next study](../prompts/229-next-research-step.md)
