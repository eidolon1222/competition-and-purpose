# CP255: one bit recovers the first-payee gains, not the full report

## Exact comparison
Every new arm retains the same report, **exact aggregate paid amount**
and **number of actual positive payments**. Compare no added field,
exact largest payment (zero if empty), one bit saying whether any debit
reached a threshold, a count of debits at or above that threshold, and the
full sorted list of amounts with repeats. The thresholds are 2 through
10 inclusive, tested in both forms. Dates, choices, price menus and
actual payments are unchanged.

The exact maximum reproduces **every full-list compatible class** in the
54 registered scopes, including all 12 scopes where the list strictly
split classes. A single bit at threshold **8**, or a count at threshold
**2 or 8**, recovers every one of the full list's newly identified first
payees. It still leaves some compatible histories and menus unresolved.
The six first-payee-gaining scopes each recover the same six held
histories; they are not 36 independent histories.

| Added field, relative to total + count | Matches full first-payee gain on strict scopes (of 6) | Matches all full compatible classes on strict scopes (of 12) | Most extra uniquely inferred menus in any scope |
|---|---:|---:|---:|
| None | 0 | 0 | 0 |
| Largest debit | 6 | 12 | 60 |
| Bit ≥8, count ≥2, count ≥8 | 6 | 0 | 36 |
| Bit ≥9, count ≥4, count ≥9 | 0 | 6 | 24 |
| Every other tested bit/count | 0 | 0 | 0 |
| Full list | 6 | 12 | 60 |

The first-matching three threshold signals recover the same exact first
candidate sets in all 54 scopes and retain 36 of the full list's 60 new
menu singletons per first-gaining scope. The next three signals match
full classes in the six weak-ledger, exact-A scopes, but do not recover
the six first gains in weak-ledger/no-quote scopes. No **single** bit
or threshold count matches both effects across all scopes. Terminal and
rule candidate sets agree with the full list in every arm; even the
total+count baseline already has that parity. Both threshold-10 fields
are inert.

## Worked controls
On the same weak ledger and grant 15, after seeing first balances 13
and 9, four payments totaling 15, and close 0, the first payee could be
A or B. Two compatible lists are **[1,2,4,8]** (B first) and **[2,2,4,7]**
(A first). The one bit “any debit ≥8” excludes the second history. It
shrinks the class from 18 to six records, all first payee B, just like
the full list for this report.

That bit cannot distinguish **[1,2,4,8]** from **[1,2,3,9]** in the
split-only control: both meet ≥8, and the class stays 12 instead of the
list's six. The ≥9 bit or count ≥4 separates them but does not restore B
in the first control. In the equal-price example **[2,2]** under the
exact-D strong ledger, first A and B remain compatible in every arm.

## Reproduction and limits
The [registration](../configs/coarse-payment-signals.json) pins inputs.
Two independent physical/report implementations match **1,134**
partitions (196,152 classes summed across arms) from 1,296 rows, including
162 exact CP254 registration arms (54 each for no extra field,
mandatory total+count and full list). The first of those is only a parent
anchor, not an experimental arm. The [archive](../studies/archives/competition-purpose-cp255-coarse-payment-signals.zip)
includes exact class and membership receipts, all threshold ties and
nulls, controls, 16 focused Python tests and eight Lean 4.19.0 proofs.

The largest debit's equivalence is **conditional on the fixed support**:
the different positive lists [1,2,4,8] and [1,3,3,8] share sum 15, length
4 and maximum 8. Lean proves projection and elementary counterexample
facts, not the full finite repository replay, incentive effects, or
an empirical statement about privacy, real invoices or reporting costs.
