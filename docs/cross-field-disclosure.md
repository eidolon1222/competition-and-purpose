# CP247: Can prices replace ledger observations?

[Registration](../configs/cross-field-disclosure.json) ·
[Prior comparison](partial-price-disclosure.md) ·
[Reproducible archive](../studies/archives/competition-purpose-cp247-cross-field-disclosure.zip) ·
[Continuation](../prompts/247-next-research-step.md)

## Result

A named quote can recover the same missing attribution as a new
ledger field **on some individual records**, even if the quote
does not identify the menu. But **no single added quote and single
added ledger field are interchangeable for any of the six targets
across the whole held population** under the matched test. The
positive local cases and population-level null are separate findings.

For first payee, reaching all 1,112 identities available on the
full report requires at least the first **three** slot balances
and **one** quote. For the final set paid, first **two** balances
and **one** quote recover all 1,148 attainable identities. In each
case that quote can be A or D. A can suffice even without knowing
the menu. To match the entire compatible class for every row, use
the six least redundant ledger fields and the menu-identifying
quote D, or disclose A+C with those same six ledger fields.

## Design and benchmarks

All 1,296 CP238/239/243 physical ledgers are held fixed, with all
24 priority orders, three payment rules, three schedules and six
known grants, within their grant strata. Mandatory observations
are CP246's two day-end balances and totals. Known fixed masks
select any of seven ledger fields (the first three slot closing
balances B1–B3 and all four attempt flags F1–F4), and any subset
of four named *scheduled* prices A–D. Scheduled B is a constant
price, not a balance. The fourth slot closing balance is held
redundant with the day-end close and remains outside the grid.
Missing fields are unknown. No payment, timing, funding,
selection or quote menu is changed.

The fixed benchmark knows all quotes and all registered ledger
fields. A rule, first payee or paid set is identified only when
the candidate set gives one answer; joint requires all three.
Rule-set parity and class parity instead ask whether the full
candidate rule set or full compatible row set matches the
benchmark, even when it still has multiple members. The solver
also compares each partial menu to the exact known-menu report
at the *same* ledger mask. For example, with no ledger or quote
fields beyond the required day-end report, 1,209 rows match the
same-ledger candidate rule set but only 286 match the fixed full
benchmark's candidate rule set. These are distinct comparators.

## All inclusion-minimal common masks

| Target | Full-report attained records | Ledger fields in each minimal plan | Alternative quote sets | Non-dominated ledger/quote counts |
| --- | ---: | --- | --- | --- |
| Rule identity | 892 | B1–B3, F2–F4 | None | (6, 0) |
| First payee | 1,112 | B1–B3 | A or D | (3, 1) |
| Terminal paid set | 1,148 | B1–B2 | A or D | (2, 1) |
| Joint identity | 764 | B1–B3, F2–F4 | A or D | (6, 1) |
| Candidate rule set | 1,296 | B1–B3, F2–F4 | None | (6, 0) |
| Compatible record class | 1,296 | B1–B3, F2–F4 | A+C or D | (6, 1) |

“Minimal” means no proper subset preserves exact membership for
that target. A+C is inclusion-minimal for class parity but is
dominated by D in selected field counts; these counts do not
measure cost. F1 is always present in the held physical paths,
so its inclusion cannot refine a class. A remains sufficient
for the four attainable singleton targets together with ledger
119, but only 726 of 1,296 known-menu record classes match there.

## Substitution test and concrete examples

From the same base report, compare adding exactly one omitted
ledger field versus one omitted quote, holding everything else
fixed. Both additions must reach the benchmark for the target,
while the base did not. The population test requires **one**
such matched pair that works for every record; the row test
counts focal records where both routes work. The archive retains
cash and flag splits, exact masks and candidate-class witnesses.
The local counts below restrict to adding A or C when the quoted
price fields are still not globally injective on the three menus.

| Target | Cash / partial quote | Attempt flag / partial quote |
| --- | ---: | ---: |
| Rule identity | 960 | 4,384 |
| First payee | 7,872 | 384 |
| Terminal paid set | 24,384 | 1,152 |
| Joint identity | 384 | 3,072 |
| Candidate rule set | 4,288 | 4,384 |
| Record class | 1,664 | 0 |

Counts are base-mask × field-pair × focal-record occurrences;
repeated participation of the same physical record is allowed.
No share, representative rate, or new settlement is implied.
Both additions improve each counted row relative to the base,
so a redundant extra field alone cannot generate a match.

**A local success:** With a seven-unit grant, the distinct-collision
schedule and skip order BACD pay B, A, C in order, total 6, closing
cash 1. First-slot closing cash 5 alone leaves 31 compatible
histories with first payee A or B. Adding second-slot close 4
leaves five histories and identifies B. Publishing A's quote of 1
*instead* leaves 15 histories, also all with first payee B, while
two menus remain compatible. The full report leaves three
histories. Same payee does not mean same compatible history.

**Population failure:** With B1+B2 and prices hidden, 1,067 final
paid sets are identifiable. Adding A's quote reaches the 1,148
benchmark; adding B3 instead reaches only 1,071. No further
matched one-field pair reaches the fixed benchmark on both sides
for all records for any target. The test does not rule out
larger, adaptive or differently specified substitutions.

**Same-menu floor:** In duplicate-menu grant 7, skip ABCD and
BACD still share all report fields and all prices, pay the same
two claims, and disagree about first payee. Even at full report,
404 rule, 184 first, 148 terminal and 532 joint identities
remain unresolved here.

## Verification and limitations

Independent literal replay reconstructs all 1,296 physical ledgers
and independently meets pairwise field-compatibility relations to
check all **12,288** exact report partitions. It agrees on the six
global minimum-mask/field-pair frontiers and substitution counts.
Exact membership checks cover 2,304 CP244 known-menu partitions
and 192 CP246 masked-quote partitions. The primary tests cover
11,264 combined one-field refinement edges. Sixteen focused
Python and eight Lean 4.19 checks passed. Lean proves abstract
report refinement, invariance under constant fields, and a
counterexample to inferring population coverage from local
overlap. It does not prove the computed grid counts.

The strongest objection is that the observer has a closed roster
of three exactly quoted menus, known grants and a fixed ledger
clock, not an observed disclosure process. Quotes could be stale,
rounded, or costly; switching or obtaining fields could be
strategic. These are exact finite-model comparisons only. No
external evidence, Land interpretation, purpose motive,
equilibrium selection, or operational implication is inferred.
