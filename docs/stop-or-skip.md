# CP239: Can a payment report distinguish stopping from skipping?

**Exact finite model, not an empirical reconstruction.** [CP238](settlement-day-coverage.md)
kept trying lower-priority claims after an unaffordable attempt.
Here the same priority order and cash face a second rule: stop
at the first unaffordable attempt. This isolates what changes in the
payments and what can be learned from the report.

## Matched ledger comparison

The [frozen registration](../configs/stop-or-skip.json) pins three
known amount menus, six settlement-day cash levels, and all 24 fixed
priorities per menu and grant. Day one remains dry, and eligibility,
cash, costs and full-debit accounting are held fixed. The same 432
skip traces replay exactly. Another 432 stop traces have the first
failure recorded as attempted and any subsequent positions as not
attempted. A quote in an unattempted position is not a debit.

Skip pays strictly more in 160 of the 432 matched cases and pays
the same in 272. Its largest extra debit total is 7 in this grid.
The stop debit list is always an initial segment of the skip debit
list under the matched order and cash. In 114 cases stop makes no
payment where skip pays at least one claim.

**Worked example.** With 1 unit available and B (cost 2) ranked ahead
of A (cost 1), both rules try B and fail. Stop leaves the unit in
cash and never attempts A. Skip tries A and pays it. A zero-debit
report from stop does not establish that no claim was affordable.
In the dry controls both rules pay nothing, despite different
attempt logs. In the fully funded controls the rules both try and
pay every claim.

## What the report can tell us

Pool both rules only within a known amount menu and grant, with the
priority treated as unknown. Compare daily aggregate cutoffs;
the same cutoffs with named amounts; aggregate plus four
position-indexed settlement-day balances; and aggregate plus
those balances with four attempt-presence bits. Padded balances
repeat closing cash after stopping, with no position omitted from
the key. The fourth balance is already in the daily cutoff, but
the fourth presence bit contains a different fact.

| Report | Classes across 18 strata | Rule identified | First payee or no debit | Terminal set | All three |
|---|---:|---:|---:|---:|---:|
| Daily totals | 48 | 158 | 476 | 718 | 140 |
| Daily named | 55 | 160 | 570 | 864 | 148 |
| Padded balances | 203 | 320 | 744 | 768 | 286 |
| Balances with presence | 224 | 696 | 744 | 768 | 590 |

Identification counts concern the same 864 rule/priority/stratum
instances, not probabilities. Presence raises rule identification
from 320 to 696, but it does not identify any additional first payee
or terminal set in this grid. Padded balances alone leave the
rules indistinguishable in 272 matched-priority cases; presence
reduces that count to 84. Stopping at the fourth failure can have
four present attempts, just like skipping. Four present bits are
not proof of the skip rule.

| Equal-report cross-rule pairs | Same outcome | Different outcome |
|---|---:|---:|
| Daily totals | 3,896 | 2,080 |
| Daily named | 3,896 | 1,604 |
| Padded balances | 2,872 | 180 |
| Balances with presence | 96 | 12 |

These are cross-rule pairs within known menu and grant, potentially
with different priorities, not unique cases or rates. “Outcome”
here means the paid total, closing cash, terminal paid set and first
payee; it excludes attempt logs. The 12 still-different pairs under
presence occur in the duplicate-amount, fully funded stratum:
interchanging the two equal-cost claimants can change the first
payee with no change in presence, balances, or the terminal set.

## Checks and boundaries

Independent enumeration matched all 864 traces, all 72 projections,
and every report class. The archived skip logs are exactly the
prior CP238 traces; the new archive carries the stop logs, all
matched outcomes and report classes. Fifteen focused Python tests
and eight Lean 4.19.0 declarations passed. Lean proves the payment
prefix relation under the stated rules and checks concrete null,
dry, terminal-failure and full-funding witnesses. It does not
prove the census or generalize beyond the registered priorities to changing
eligibility, multiple cash posts within a day, or incomplete logs.
There are other execution rules outside this comparison. An observed
missing attempt under these assumptions does not establish motive,
compliance, or a historical institution's procedure.

From the repo root, with the pinned compiler available:

```bash
ROOT="$PWD"
T="$(mktemp -d)"
unzip -q studies/archives/competition-purpose-cp239-stop-or-skip.zip -d "$T"
(cd "$T" && sha256sum -c SHA256SUMS && CP239_ROOT="$ROOT" python -m unittest -v)
(cd "$T" && python review239.py "$ROOT" > /tmp/cp239-replay.json)
cmp "$T/REPORT-239.json" /tmp/cp239-replay.json
python studies/verify.py manifest
python studies/verify.py python --archive-shard latest
python studies/verify.py lean
```

[Archive](../studies/archives/competition-purpose-cp239-stop-or-skip.zip) ·
[Next test: missing presence entries](../prompts/239-next-research-step.md)
