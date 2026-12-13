# CP236: The smallest useful combination of payment observations

**Exact finite model, not an empirical reconstruction.** [CP235](single-payment-observation.md)
compared four anonymous additions one at a time. This study asks which
combinations improve identification and which ambiguities remain even
with every observation. It does not change any payment or priority.

## Design

The [registration](../configs/payment-observation-lattice.json) pins
CP234's 288 traces and CP235's reports. Keep both daily aggregate
snapshots, then compare all 16 subsets of four optional observations:
day-one cash immediately after attempts 1, 2 and 3, and amount of the
first successful debit across both days (explicitly none on dry traces).
Failed attempts count. The named daily report is separate, not a fifth
atom. Compare priorities only within their known claim menu and funding
path. A report identifies the first payee, day-one paid set, or both
when that target agrees over every matching priority. Identifying the
entire priority requires only one priority in the class.

The archive preserves all partitions, inclusion-minimal observation
sets for every trace and both targets, sets that work uniformly over
a stratum or the whole grid, and the lexically first unresolved
order pair under all four observations in each applicable stratum.

## A sharper negative result

| Report | Classes across 12 strata | First payee identified | Day-one set identified | Both identified | Entire priority identified |
|---|---:|---:|---:|---:|---:|
| Daily totals | 14 | 78 | 228 | 78 | 0 |
| Plus first debit amount only | 30 | 240 | 252 | 234 | 0 |
| Plus all three attempt balances | 145 | 240 | 252 | 234 | 100 |
| Plus all four observations | 145 | 240 | 252 | 234 | 100 |
| Daily named | 17 | 110 | 288 | 110 | 0 |

Counts of identified targets are counts of the same 288 trace/stratum
instances, not probabilities. They include the 72 dry instances, for
which “no payee” and the empty day-one set are identifiable and the
priority is not. All four observations still leave 48 first payees,
36 day-one sets, and 54 joint targets ambiguous. No combination
identifies any of the three targets uniformly across all 12 strata.

The **first debit amount alone** leaves exactly the same candidate values,
including candidate joint values, as all four observations for each
trace. Combining reports can identify more about the underlying order
without narrowing either studied target. All three balances alone give
the same partition as all four in every stratum. On this grid every
funded trace pays on day one. The opening balance, three readings,
and the existing end-day balance therefore expose the first drop.
The dry traces have no drop and no debit. This equivalence need not
survive when the first payment is on day two.

## Local minima are not a uniform audit plan

No first-payee, day-one, or joint target ever *requires* two observations
for an individual trace when all four observations are available to
choose from: every resolvable instance has a zero- or one-atom answer.
This does not make all other inclusion-minimal sets singletons.
For binary claims (1,2,4,8) and day-one cash 3, **either** the first
amount **or** all three prefix balances suffices for first-payee
identification uniformly over the 24 priorities. No one or two of the
prefix balances do so uniformly. In the distinct-collision menu
(1,2,3,9) with cash 3, either the first two balances or the first
amount works uniformly for both targets. A set discovered separately
for each realized trace is not a measurement chosen beforehand.

**Worked limit.** Let A and B cost 2, C cost 4, and D cost 7. Start the
day with 7. ACBD pays A then C, and BCAD pays B then C. Both show attempt
balances 5, 1, 1, first debit 2, and the same two daily aggregate
snapshots. The reports hide both the first payee and the day-one set.
Named reports distinguish AC from BC. There is also residual ambiguity
after naming the set if the order of its members is unreported.
Equal costs here create a specific symmetry, not a general guarantee
that unnamed real payments are private.

## Checks and boundaries

Independent enumeration matched all 192 anonymous mask/stratum
projections and 12 named comparators, 384 one-atom refinements, exact
empty/singleton/named CP235 controls, all minima, and the full-mask
counterexamples. Seventeen focused Python cases and nine Lean 4.19.0
declarations passed. Lean proves that equal ordered costs give equal
balance paths in the declared positive, indivisible debit process and
that the first drop equals the first actual debit amount within a
day. It also checks the two-day duplicate-cost witness. It does not
prove the Python census or apply to unknown cash postings, partially
settled obligations, or incomplete records. No new empirical material
was used and no inference about actual suppliers is made.

From the repo root, with the pinned compiler available:

```bash
ROOT="$PWD"
T="$(mktemp -d)"
unzip -q studies/archives/competition-purpose-cp236-payment-observation-lattice.zip -d "$T"
(cd "$T" && sha256sum -c SHA256SUMS && CP236_ROOT="$ROOT" python -m unittest -v)
(cd "$T" && python review236.py "$ROOT" > /tmp/cp236-replay.json)
cmp "$T/REPORT-236.json" /tmp/cp236-replay.json
python studies/verify.py manifest
python studies/verify.py python --archive-shard latest
python studies/verify.py lean
```

[Archive](../studies/archives/competition-purpose-cp236-payment-observation-lattice.zip) ·
[Next test: delayed first settlements](../prompts/236-next-research-step.md)
