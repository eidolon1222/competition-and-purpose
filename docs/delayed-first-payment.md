# CP237: What changes when the first payment is delayed?

**Exact finite model, not an empirical reconstruction.** [CP236](payment-observation-lattice.md)
found that three day-one balance readings plus the known closing balance
made the first debit amount redundant on its grid. Each funded trace
made a payment on day one. CP237 tests precisely that time boundary.

## Design

The [frozen registration](../configs/delayed-first-payment.json) kept the
same three four-claim menus, both cutoffs, and all 24 fixed priorities
per menu and funding path. We reproduced the 288 held traces and their
CP236 partition keys, minima and witnesses. We added cash paths (0,15),
(1,14), (2,13) and (4,11), for 288 new traces. Each new path supplies
15 units overall. Changing when cash posts does not change eligibility
or priority. Each unpaid claim is tried in order, even after a failure.
Debit size equals the full amount owed. No partial payments, strategic
adaptation, or external data were used.

We compared all 16 subsets of the same four anonymous observations and
the separately named daily comparator, within the known menu/funding
stratum. We ask whether adding the first debit amount to all three day-one
attempt balances splits a report class, and whether that split identifies
the first payee, the day-one paid set, both, or the exact priority.
The first debit day is checked against the ledger, not revealed as an
extra field. All 768 one-atom refinements across held and new strata
were checked, with exact witnesses for the timing comparison and
remaining full-mask ambiguities.

## When the amount adds information

| Report on the 288 new traces | Classes | First payee identified | Day-one set identified | Both identified | Entire priority identified |
|---|---:|---:|---:|---:|---:|
| Daily totals | 16 | 104 | 240 | 104 | 0 |
| Plus all three day-one balances | 62 | 152 | 264 | 152 | 12 |
| Plus first debit amount only | 30 | 224 | 264 | 224 | 0 |
| Plus all four observations | 72 | 224 | 264 | 224 | 12 |
| Daily named | 18 | 136 | 288 | 136 | 0 |

Counts of identified targets are counts of the same simulated
priority/stratum instances, not probabilities. The first debit arrived
on day one in 192 new traces and on day two in 96. Exactly four of the
twelve new strata split when the amount is added to the three balances:

| Known menu and funding path | Classes before → after | First-payee resolutions gained |
|---|---:|---:|
| Binary (1,2,4,8), (0,15) | 1 → 4 | 24 |
| Distinct (1,2,3,9), (0,15) | 1 → 4 | 24 |
| Duplicate (2,2,4,7), (0,15) | 1 → 3 | 12 |
| Duplicate (2,2,4,7), (1,14) | 1 → 3 | 12 |

These 72 resolutions also identify both targets, because all 96 late-first
traces already show an empty day-one set. That is not evidence that no
one was ever paid: all the obligations in these new paths were paid
by the second cutoff. No additional day-one sets or full priorities
were identified by adding the amount to the three balances. No new
trace required a combination when every single observation failed to
identify that same target. In the other eight new strata, the first
payment was on day one, and the balances and closing cash already
revealed the first drop.

**Worked example.** With no day-one cash and face values 1, 2, 4 and 8,
ABCD and BACD both show three zero balances and 15 unpaid at the first
cutoff. Add 15 before day two and everything is paid by the second
cutoff. The first successful debit is 1 under ABCD and 2 under BACD.
The first debit amount separates the two; the day-one balances and the
named cutoff reports do not. In the duplicate menu, swapping the
two 2-unit labels preserves even the first debit amount. After all
four observations, 64 new instances still leave the first payee
ambiguous, and 24 leave the day-one set ambiguous. The latter are in
the duplicate (2,13) arm: either equal-cost claim could take the day-one
payment. The two forms of ambiguity overlap in that arm.

## Checks and boundaries

The pinned CP234 cash logic and CP236 projection logic reproduced the
held results exactly at the trace and class level. A separately
implemented prefix scan matched every physical event, observation
class, minimum and witness across 576 traces. Seventeen focused
Python and nine Lean 4.19.0 declarations passed. Lean proves the
positive-debit rule within a day and checks the concrete late-first
pair; it does not prove the entire finite enumeration. Claim amounts,
eligibility and the reporting clock are known here. Real invoices,
partial settlements, posting lags and incomplete claim lists may
break these assumptions. Nothing here identifies an actual supplier,
audits a historical settlement or changes the competition model.

From the repo root, with the pinned compiler available:

```bash
ROOT="$PWD"
T="$(mktemp -d)"
unzip -q studies/archives/competition-purpose-cp237-delayed-first-payment.zip -d "$T"
(cd "$T" && sha256sum -c SHA256SUMS && CP237_ROOT="$ROOT" python -m unittest -v)
(cd "$T" && python review237.py "$ROOT" > /tmp/cp237-replay.json)
cmp "$T/REPORT-237.json" /tmp/cp237-replay.json
python studies/verify.py manifest
python studies/verify.py python --archive-shard latest
python studies/verify.py lean
```

[Archive](../studies/archives/competition-purpose-cp237-delayed-first-payment.zip) ·
[Next test: readings on the settlement day](../prompts/237-next-research-step.md)
