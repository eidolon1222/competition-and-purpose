# CP238: What a settlement-day balance reveals under scarce cash

**Exact finite model, not an empirical reconstruction.** [CP237](delayed-first-payment.md)
found that day-one observations could miss a first payment on day two.
Here we move the readings to the settlement day and test whether they
distinguish which claims were paid when funding is insufficient.

## Design

The [frozen registration](../configs/settlement-day-coverage.json)
uses three amount menus (2,2,4,7), (1,2,3,9), (1,2,4,8) and the same
24 priorities per known menu and funding path. Day one has no cash.
Day two has 0 or 15 as held controls, or 1, 2, 3 or 7 in the new paths.
Every unpaid claim is tried in priority order, without stopping after
a failed attempt. Each debit is full; cash scarcity can leave some
claims unsettled, but no debit is partial. There are 432 traces: 144
held and 288 new. The held physical traces are exact, and the original
day-one reports were checked on the original clock.

The baseline is both daily aggregate cutoff records. The four optional
observations are day-two balances after attempted ordinal 1, 2 and 3,
plus the amount of the first successful debit (null if none).
We tested all 16 combinations and kept daily named cutoffs separate.
An unsuccessful attempt still occupies a position. The last balance
is the existing day-two closing cash. The targets are first payee,
terminal paid set, both jointly, and separately the entire priority.

## What becomes identifiable?

| Report on 288 new traces | Classes | First payee or no debit | Terminal set | Both | Entire priority |
|---|---:|---:|---:|---:|---:|
| Daily totals | 16 | 126 | 204 | 126 | 0 |
| Plus balance after attempt 1 | 36 | 198 | 222 | 192 | 0 |
| Plus all three attempt balances | 106 | 228 | 228 | 222 | 52 |
| Plus first debit amount only | 24 | 228 | 228 | 222 | 0 |
| Plus all four observations | 106 | 228 | 228 | 222 | 52 |
| Daily named | 20 | 182 | 288 | 182 | 0 |

Identification counts are counts of the same trace/stratum instances,
not probabilities. The duplicate-amount menu with one unit of funding
has 24 traces with cash left and no debit. They are counted as known
no-debit results, not known named payees. All 288 new traces leave
something unpaid at the cutoff.

All three settlement-day balances plus known opening and closing cash
give the same partition as all four observations in every stratum:
the first positive balance drop is the first debit, or there is none.
Indeed, successive drops recover the ordered debit amounts, not their
labels. Here even the amount alone, beyond the aggregate baseline,
produces the same first-payee, terminal-set and joint candidate values
as the full record in each trace. But the richer report identifies
52 complete priorities where the amount alone identifies none. No
target needed a combination when every single observation failed to
identify that target on the same trace.

## Same spending, different recipients

There were four new strata with different terminal paid sets sharing
the same aggregate cutoffs. In the distinct (1,2,3,9) menu with cash
3, ABCD can pay A and B, while CABD pays C alone. The total is 3
either way. The first debit amount distinguishes the two sets on this
grid. A single first-attempt balance is weaker: DABC and DCAB both
skip D first and leave cash at 3. Whichever later payments occur is
still hidden at that ordinal. All three prefix readings, the first
amount, and the named comparator each resolve every distinct-set
collision in this stratum.

Equal costs present a different problem. In the duplicate menu with
cash 7, ACBD and BCAD each pay 6 and keep 1. One pays AC, the other
BC. They have the same aggregate records, all balance readings, and
first debit amount. The named report separates the recipients. Related
A/B collisions persist at cash 2 and 3. The full anonymous report
still leaves 60 of the new terminal sets, 60 first-payee targets, and
66 joint targets ambiguous. Daily names settle every terminal-set
question here, but they still need not reveal the first payee.

## Checks and boundaries

Independent enumeration matched 432 physical traces, 306 report
partitions, 576 one-atom refinements, minima, and full-mask witnesses.
Fifty-seven held original-clock projection comparisons matched
their archived controls. Sixteen focused Python tests and nine
Lean 4.19.0 declarations passed. Lean proves the balance-drop relation
for full positive debits and checks attainable cases of skipped
attempts, equal amounts, and positive cash with no debit. It does not
verify the complete Python census or establish any supplier's identity.
Extra postings, partial debits, unknown claims or missing attempts
would change what balance drops mean. No real-world data was added.

From the repo root, with the pinned compiler available:

```bash
ROOT="$PWD"
T="$(mktemp -d)"
unzip -q studies/archives/competition-purpose-cp238-settlement-day-coverage.zip -d "$T"
(cd "$T" && sha256sum -c SHA256SUMS && CP238_ROOT="$ROOT" python -m unittest -v)
(cd "$T" && python review238.py "$ROOT" > /tmp/cp238-replay.json)
cmp "$T/REPORT-238.json" /tmp/cp238-replay.json
python studies/verify.py manifest
python studies/verify.py python --archive-shard latest
python studies/verify.py lean
```

[Archive](../studies/archives/competition-purpose-cp238-settlement-day-coverage.zip) ·
[Next test: stop versus skip](../prompts/238-next-research-step.md)
