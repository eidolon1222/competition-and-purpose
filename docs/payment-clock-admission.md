# CP228: a posted record is not a notice or spendable cash

A model can read a register today and accidentally let yesterday's agents
use it. CP228 adds a bounded evidence-admission adapter before any strategic
analysis. It does not change the existing game, assume anyone received a
payment, or treat a positive public record as a source of funds.

## Observed source, stipulated replay

The exact [CP227 archive](../studies/archives/competition-purpose-cp227-public-payment-asof.zip)
is replayed offline. Its five official register records have net amounts
totaling £155,403.66 and a recorded posting date of 2 December 2026.
The observed source scope is the **public** register projection
for OCID `ocds-h6vhtk-055b82`, contract 1, buyer `PTYH-4442-XPRH` and
supplier company `12540124`; no private account was inspected. The
adapter preserves the filtered CP227 public payload including its existing
independently dated contract versions. Absence of payment rows does not
mean absence of public tender or award information.

To expose the error, stipulate a tiny decision rule: inspect terms if at
least one admitted public payment entry exists; otherwise wait for a public
record. At the 19 preregistered cutoffs, correct and retrospective rules
both wait on seven, both inspect on two, and differ on ten: the naive
payment-date rule inspects too soon in all ten. On 1 December, it admits
all five whereas the posting-date rule admits none; on 2 December both
admit five. Those counts are confined to these 19 cutoffs; this is neither
a frequency estimate nor evidence that a real firm took either action.
The retrospective comparison is not an input to either admissible policy.
Observed owner-specific notice and cash evidence are empty throughout:
cash is **unknown**, not established to be unavailable or zero.

## Synthetic controls, independent of the register

A separate 100-unit event has a reported day 1 and public posting day 3.
Dates for a notice and evidenced usable funds independently take day 2,
3, 4 or unknown. Every one of 16 arms is evaluated on five inclusive
cutoffs for public, owner and unrelated audiences. Stipulate a 100-unit
obligation: the owner is eligible for the `fund` branch only if admitted
cash covers it; without that evidence it may `prepare` when notified,
and otherwise waits. This is eligibility, not a transfer or expenditure.

At day 2, holding the report and cash date at days 1 and 4, respectively,
moving notice from day 4 to day 2 changes the owner branch from wait to
prepare. Holding that day-2 notice, moving the cash date from day 4 to
day 2 changes prepare to fund, with the public view still empty. If both
private dates are day 3, all three clocks pass on day 3. If both are unknown,
a day-5 public entry still creates neither private evidence nor usable funds.

The oracle's literal cutoff table matches all 240 registered audit rows.
Within this grid, the owner rows split into 31 wait, 13 prepare and 36 fund.
Each of the public and other audiences has 32 wait-for-public-record and 48
inspect-terms evaluations, and receives no owner's evidence. Counts are
not frequencies or weights. The public payload takes only public rows,
without placeholders for unseen rows; the uniform retrospective audit table
is not a public-facing data interface. Stable duplicate IDs collapse within
channel; equal amounts under distinct IDs remain distinct, and inconsistent
fixture rows are rejected rather than silently reconciled, including if the
same notice or cash ID is attributed to two principals.

## Verification and limits

Thirteen focused Python tests and ten audited Lean 4.19.0 declarations check
the clock boundaries, scope and distinct-cash witnesses. Lean establishes
facts about the finite predicates (including monotone admission of fixed
dates, no usable credit before the specified date and an unrelated principal's
exclusion); it does not prove equivalence to the Python implementation,
validate a credit product, or authenticate users. The sample owner channel
assumes a trusted caller with an already resolved identity. Conflict errors
are fixture validation failures, not audience data; the public path never
processes private rows.

The strongest limitation is that this only controls what a modeled observer
may use. It cannot say whether the supplier knew earlier, whether credits
settled, or whether the funds could actually be put to work. Real funds can
have restrictions, prior claims or reversals. The synthetic eligibility
examples assume fixed, nonrevoked positive contributions, no other debits,
and a stipulated face-to-usable conversion. Neither these examples nor the register
payee amounts are empirical estimates of liquid funds.

[Registration](../configs/payment-clock-admission.json) ·
[Offline source, Lean and exact report](../studies/archives/competition-purpose-cp228-payment-clock-admission.zip) ·
[Next study](../prompts/228-next-research-step.md)
