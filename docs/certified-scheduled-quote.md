# CP250: Certifying one scheduled quote

[Registration](../configs/certified-scheduled-quote.json) ·
[Prior comparison](paired-quote-error.md) ·
[Reproducible archive](../studies/archives/competition-purpose-cp250-certified-scheduled-quote.zip) ·
[Continuation](../prompts/250-next-research-step.md)

## Result

**The guaranteed attribution came entirely from the certified
quote.** For every registered ledger and certificate, adding
one or two noisy quotes never guaranteed anything beyond the
same exact quote alone. The extra readings can still help:
on ledger 119, with A certified, they make a full compatible-class
match possible for all 1,296 rows, though it is guaranteed for
only 726.

Which price is certified matters. At ledger 119, certifying A
rather than C guarantees 39 more first-payee, 40 more terminal-set
and 40 more joint identities. C guarantees more menu and full-class
matches (866 versus 726), but neither guarantee set contains the
other: 262 records are A-only, 402 C-only and 464 shared. Exact D
guarantees the same compatible set as knowing the menu, because
the three scheduled D prices differ. That is not unique
payment history or a complete ledger.

## Setup and controls

Hold all 1,296 CP238/239/243 payment histories, the six known grants,
three price menus, three payment rules, 24 priority orders and two
required day-end reports. Test ledger masks 3 (first two slot
balances), 7 (first three slot balances), 119 (first three slot
balances and attempt flags 2–4). Reports name scheduled quote
pairs AC, AD or triple ACD. The choices of field and certification
are fixed before seeing the row and known to the observer.
A certified recorded value must equal the scheduled price; each
other recorded coordinate can be off by at most one independently
in the constraint sense, not a probabilistic claim. Quotes
do not say which claim was paid or at which point.

Compare rule, first payee, terminal paid set and joint singleton,
menu singleton, and rule-set or compatible-class parity. The
fixed-full and same-ledger known-menu references are distinct.
For instance, on ledger 3 certified D guarantees same-ledger
class parity for all 1,296 rows, but fixed-full class parity for
only 94 because ledger fields are missing. Same-ledger,
all-reported-quotes-exact parity is a third reference that changes
with the selected fields; the archive does not use it to claim
cross-field dominance.

| Fields at ledger 119 | Guarantee: first / terminal / joint | Guaranteed fixed-full class | Possible fixed-full class |
| --- | ---: | ---: | ---: |
| No quote, or ACD all noisy | 1,036 / 1,071 / 687 | 464 | 464 / 1,296 respectively |
| ACD with A exact | 1,112 / 1,148 / 764 | 726 | 1,296 |
| ACD with C exact | 1,073 / 1,108 / 724 | 866 | 1,296 |
| ACD with D exact, or all ACD exact | 1,112 / 1,148 / 764 | 1,296 | 1,296 |

Guaranteed means true for **every** admissible recorded vector
on that same physical row; possible means true for **at least
one**. The first and fourth rows each group arms only insofar
as specified in the table: no quote has no possible full-class
gain and ACD all noisy can have one. On ledger 119 the previously
studied *shared* AD budget guarantees 1,073 first payees and
1,108 terminal sets, while exact A with one-unit D error
guarantees 1,112 and 1,148 respectively. These are models with
different guarantees, not two estimates of an actual process.

## Why extra noisy quotes cannot improve the guarantee

Once a coordinate is certified, the observer restricts the
catalog to menus with that price. In each such group, all menus
can emit a common recorded tail for the remaining noisy quotes.
At that vector the compatible set is exactly the one obtained
from the certified quote alone. Other vectors can only refine
that set. The result is exact membership, not merely equal totals,
for comparable targets in all 126 single-certificate scope arms.

**Two-unit grant, binary skip BACD.** With no quote, the fuller
ledger leaves A or B first. Certifying A's price of 1 excludes
duplicate (A costs 2), so B is identified. If C and D are also
reported as (4,8), both binary and distinct-collision menus
remain possible. If D is reported as 7 with C still 4, only
binary fits while the first payee stays B. The noisy fields can
make the class exact on favorable reports, not guarantee it.

**Dry and equal-price controls.** Dry first payee remains none
and the terminal set remains empty. Duplicate grant-seven skip
ABCD and BACD agree on the menu, all quotes and terminal set AB
but disagree about the first recipient. Even certifying D cannot
resolve this ambiguity. At the strongest ledger the exact
benchmark still leaves 404 rule, 184 first, 148 terminal and
532 joint identities unresolved.

## Verification and limits

Independent literal replay matched all 1,296 fixed physical rows
and **416,016 reporting cases across 378 scopes**. All 198 CP249
profiles match exact membership and signal digests/counts, and
90 CP248 signal-profile controls match transitively. Sixteen
focused Python tests and eight Lean 4.19 checks passed. Lean
proves certificate refinement, the common-tail invariance for
singleton identity, the injective-certificate case and three
finite common-price facts. Exact recovery counts are from the
independently replayed finite grid, not Lean.

The strongest objection is that the observer is given exact
certification and a small price catalog with overlapping error
intervals. Other menus, correlated errors, adaptive verification,
or a fallible certificate can invalidate the common-tail
condition. No evidence is introduced about any of these in
practice, their costs, real recording accuracy or business
behavior. No new interpretation of Land or purpose is inferred.
