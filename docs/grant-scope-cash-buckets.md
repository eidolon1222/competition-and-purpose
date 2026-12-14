# CP251: When does withholding the grant hide anything?

[Registration](../configs/grant-scope-cash-buckets.json) ·
[Prior comparison](certified-scheduled-quote.md) ·
[Reproducible archive](../studies/archives/competition-purpose-cp251-grant-scope-cash-buckets.zip) ·
[Continuation](../prompts/251-next-research-step.md)

## Result

**Hiding the grant does nothing if both paid total and closing
cash are exact.** In this model, all cash comes from the posted
grant, so adding those two reported amounts recovers it. If
the grant is known instead, subtracting paid total gives exact
closing cash even when the close is bucketed. Only the combination
of hidden grant and bucketed closing cash created new ambiguity.

With a four-unit closing-cash bucket, the least detailed ledger
lost 76 grant identities and 28 payment-rule identities. The
most detailed ledger lost 24 grant identities and no rule
identities. **Neither first-payee nor terminal paid-set candidate
sets changed on any of the 1,296 rows in any arm.** Rule knowledge
and funding knowledge can fail even when payment attribution
does not. This is an exact result for the registered catalog,
not a general guarantee of safe redaction.

## Comparison

Hold the 1,296 CP238/239/243 payment histories fixed: six actual
posted grant amounts, three schedules and rules, all 24 priority
orders, and the same two day-end cuts. The first day stays dry.
Day-two paid and unpaid balances remain exact. The only modified
numeric field is the day-two closing cash, replaced by a known
half-open interval of width 1, 2 or 4, aligned at zero. Width 1
is exact for integer cash. Grant visibility, exact scheduled
quote disclosure (none, A, D) and masks 3 (first two slot closes),
7 (first three slot closes) and 119 (first three slot closes and
attempt flags 2–4) are crossed with those widths. Earlier slot
balances are not bucketed. The grant label, when shown, tells the
actual received amount in the fixture, not a promise or approval.

A singleton is a target that every compatible row agrees on.
Joint is rule + first payee + terminal paid set, as before.
Joint including grant additionally requires a singleton grant.
Rule-set and compatible-class parity match the same-field,
known-grant report and the exact-close known-grant report at
that ledger/quote arm (equal here); the archive separately
retains a fixed fullest-ledger and known-menu reference.
No-quote and exact A/D endpoint groups and target memberships
reproduce CP250 before changing disclosure.

| Ledger mask | Cash bucket width | Grant identities lost | Rule identities lost | Joint identities lost | First/terminal identities lost |
| --- | ---: | ---: | ---: | ---: | ---: |
| 3 | 2 | 60 | 24 | 24 | 0 / 0 |
| 3 | 4 | 76 | 28 | 28 | 0 / 0 |
| 7 | 2 or 4 | 48 | 12 | 12 | 0 / 0 |
| 119 | 2 or 4 | 24 | 0 | 0 | 0 / 0 |

All rows of the table use hidden grant, and all three quote
choices give those same losses. The archive checks exact
membership. Even exact D, which identifies the menu, does not
restore the hidden grant. Its fewer cross-menu aliases do not
remove the same-menu alternatives. At mask 119, the 24 rows
that lose grant identity keep their earlier joint identities,
but lose joint identity *including grant*. At mask 3, width 4,
40 rows expand the set of possible rules while just 28 lose a
singleton rule. Rule-set enlargement is not the same metric as
a lost rule identity.

## Worked discrimination

With known grant 1, binary skip BCAD opens day two with 1,
eventually pays A one unit and closes with zero. With grant 2,
binary first-stop ABCD also pays A one unit and closes with 1.
Both report one paid, 14 unpaid, first two slot closes (1,1),
and closing bucket [0,2). At mask 3 with hidden grant, a report
can match both; the full class has 60 possible rows and all three
rules, but the first and only payee is A. Exact close or explicit
grant separates the two grant histories. The example changes
the inference, not the payments in either history.

At mask 119 a width-2 report can still confuse grants 1 and 2:
binary skip BCDA with grant 1 and skip ABCD with grant 2
report the same first three balances (1,1,1), four attempt flags,
one unit paid and closing bucket [0,2). The rule is skip and A
is the only payee throughout the compatible class. Conversely,
the duplicate-menu grant-7 ABCD/BACD equal-price first-payee
ambiguity already existed with exact close and exact D;
bucketing did not create it. The dry control still pays nobody.

## Verification and limits

Independent literal replay matched all 1,296 histories and
54 exact partitions over those same rows; 54 CP250 scope
controls match exact endpoint memberships and projected
identity bitsets. All 27 known-grant partitions match their
width-1 counterparts, and every width-1 hidden report has the
same class as its known-grant counterpart. Sixteen focused
Python and eight Lean 4.19 checks passed. Lean proves the
conditional paid-plus-cash identity's information consequences,
bucket bounds and a concrete collision under width 2. It does
not prove the recovery counts.

The strongest objection is that the ledger has no other money
source, no unmodeled withdrawals, no carryover from day one,
and exact recorded paid totals. A grant commitment or a bank
receipt with an outside flow need not obey the same recovery
identity. No empirical claim, privacy guarantee, or new
interpretation of Land follows from these finite comparisons.
