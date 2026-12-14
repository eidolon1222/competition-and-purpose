# CP252: When both paid total and closing cash are bucketed

[Registration](../configs/joint-settlement-buckets.json) ·
[Prior comparison](grant-scope-cash-buckets.md) ·
[Reproducible archive](../studies/archives/competition-purpose-cp252-joint-settlement-buckets.zip) ·
[Continuation](../prompts/252-next-research-step.md)

## Result

**Coarsening both amounts can obscure whether anyone was paid,
even when the grant is known.** With the strongest ledger, a known
grant, and prices hidden, two-unit buckets for both amounts lost
49 first-payee singleton identities and 53 terminal paid-set
singleton identities, without losing a singleton payment rule.
Terminal candidate sets widened for 101 records, including rows
that were already ambiguous. This differs from CP251, which
kept the paid total exact and found no changes to either set.

Exact scheduled A or D prevented those recipient-set losses
with a known grant and the strongest ledger, even at four-unit
buckets. Exact A still allowed 24 records to lose exact paid and
closing amounts, and exact D kept the full classes in that
setting. With grants hidden, even exact D did not protect
attribution: under paired width four the strongest ledger went
from 1,112 to 630 first-payee singletons and from 1,148 to 666
terminal-set singletons. Identifying a price menu is distinct
from knowing whether a claim was paid.

## Design

Hold exactly the same 1,296 histories, six posted grants,
three price menus and rules, all 24 priority orders, fixed
day-one cut, and day-two slot reports. Cross paid and close
bucket widths 1, 2 and 4, known/hidden actual grant, masks 3
(first two slot closes), 7 (first three slot closes), 119
(first three slot closes plus attempt flags 2–4), and none/
exact A/exact D scheduled price. Quote observations do not
substitute for named proof of payment.

A paid interval is aligned at zero. With common obligations
15, unpaid is shown only as the induced complementary integer
interval: paid [0,2) implies unpaid [14,16). No second
independent rounding to create accidental precision. Control
arms instead preserve exact unpaid, making paid exact too
because paid plus unpaid is 15. End-of-day bucketed cash differs
from the exact earlier slot closing balances. Grant amounts
are actual postings in the model, not promised funding.

With known grant, exactly observing either paid or cash
identifies the other by subtraction because no other money
flows exist here. All 45 registered known-grant settings with
at least one exact amount match their both-exact partitions.
All 108 exact-unpaid leakage controls reproduce exact-paid
classes at the same other settings. If both amounts are
bucketed, a known sum can still admit more than one pair.

## Selected strongest-ledger contrasts

| Grant visible? | Exact named quote | Paid/close widths | First payee identified | Terminal paid set identified | Paid and cash pair identified |
| --- | --- | --- | ---: | ---: | ---: |
| Yes | None | 1 / 1 | 1,036 | 1,071 | 1,296 |
| Yes | None | 2 / 2 | 987 | 1,018 | 1,171 |
| Yes | A | 4 / 4 | 1,112 | 1,148 | 1,272 |
| Yes | D | 4 / 4 | 1,112 | 1,148 | 1,296 |
| No | None | 4 / 4 | 609 | 640 | 645 |
| No | D | 4 / 4 | 630 | 666 | 766 |

These count physical rows at which a singleton can be inferred,
not unique histories, production frequencies or confidence
scores. Candidate-set equality is checked separately. For
example, at known-grant 2/2 without quotes, all 892 rule
singletons survive, but the joint rule/first/terminal count
falls from 687 to 642. Among the new same-grant alias pairs
with different actual paid totals, 340 change both first and
terminal recipients; 76 change terminal only. An alias pair is
not an event or an independent observation. Full-class and
rule-set parity are tracked against same-field known grant,
same-ledger exact and fixed-full references; scope changes are
not conflated with candidate identity.

## Worked discrimination

With known grant one and the binary schedule, skip BCDA pays
one unit to A and closes at zero. With that same grant and the
duplicate schedule, skip ABCD pays nobody and closes at one.
Each shows the same first three slot balances (1,1,1) and the
same visible attempt flags. Both paid and close fall in [0,2);
both unpaid values fall in [14,16). The strong ledger without a
quote therefore permits either A or no payee. Exact unpaid
separates the pair, as does exact A or D in the registered
catalog. It is an information loss, not a change to the
money either trace actually pays.

The existing duplicate-menu grant-seven ABCD/BACD alias
still reverses first A/B with the same terminal set AB even
under exact quotes. The dry physical row still pays nobody,
but with hidden grant and both buckets of width four its
report can also fit a positive-payment row. Separating the dry
truth from the reporter's uncertainty matters.

## Verification and limits

Independent literal replay matched all 1,296 unchanged histories
and all **270** partitions (162 main plus 108 leakage controls).
All 54 CP251 paid-width-one anchors match exact digests and
target/parity membership. Sixteen focused Python tests and
eight standalone Lean 4.19 checks passed. Lean proves
conditional accounting, induced complementary intervals, and
the existence of the two-unit ambiguity and its exact-unpaid
separation. It does not prove the enumerated counts.

The strongest objection is that the cash equation assumes an
exact posted grant, no initial cash or other flows, and known
total obligations. The price catalog and report timings are
also fixed. These properties need not hold for receipts or
cash reports in real organizations. The comparison supplies no
empirical rates, privacy guarantee, causality, or new
interpretation of Land.
