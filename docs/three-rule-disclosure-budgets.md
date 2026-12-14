# CP244: Near-complete rule reporting is not near-complete history reporting

Hold the same 1,296 CP238/239/243 payment traces (18 known
menu/funding strata, 72 candidates each), with both daily cutoffs
and opening conditions. No rerun changes payment, an attempt, or
an eligibility decision. Test all 128 subsets of B1–B3 padded
balances and F1–F4 attempt flags. B4 duplicates closing cash.
The visibility mask is known; withheld records are neither
zero nor false. Also retain the exact
[CP242 two-rule comparison](mixed-report-field-budgets.md)
when conditioning on the original rules.

## Match the same instances, not just the same count

| Complete-report target | Unique inclusion-minimal common subset for parity | Instances |
|---|---|---:|
| Unique execution rule | B1–B3, F2–F4 | 892 |
| First payee | B1–B3 | 1,112 |
| Terminal paid set | B1+B2 | 1,148 |
| All three jointly | B1–B3, F2–F4 | 764 |
| Exact set of still-possible rules | B1–B3, F2–F4 | 1,296 |
| Exact set of still-possible histories | B1–B3, F2–F4 | 1,296 |

The six-field mask drops only F1, which is always true here.
The four-field set that restored complete candidate classes with
two rules now restores only 796 of 1,296 on the three-rule
population. Full reporting distinguishes one rule in 892 cases:
272 skip, 348 first-stop and 272 second-stop. It leaves 152
ambiguities between skip and second-stop, and 252 compatible with
all three rules. No other rule subset survives in the full report.

| Optional fields | Best unique rule IDs | Best rule-set parity | Best exact history-set parity |
|---:|---:|---:|---:|
| 0 | 46 | 298 | 32 |
| 1 | 310 | 642 | 268 |
| 2 | 642 | 974 | 552 |
| 3 | 854 | 1,186 | 620 |
| 4 | 872 | 1,276 | 796 |
| 5 | 890 | 1,294 | 1,128 |
| 6 | 892 | 1,296 | 1,296 |

Each column is optimized separately. The five-field design
B1+B3+F2+F3+F4 preserves 1,294 rule sets, but preserves only
822 exact history sets. The best five-field design for histories
is different (B1+B2+B3+F2+F4, 1,128). Both misses of the first
design are skip DCAB/DCBA under the distinct-collision menu at
grant 3: hiding B2 merges them with possible second-stop paths.
Restoring B2 narrows their candidate rule set to skip. From the
daily-only report, 776 complete history sets need more than one
added field. From B1–B3+F4, every remaining gap is individually
repairable by one field, but no single fixed extra field repairs
all gaps. The archive retains all ties and exact per-instance
minimum field subsets. Field count is not a measured cost.

## Seeing the rule and seeing the payee are different

For the three-unit duplicate-price case, first-stop ABCD and
second-stop BACD share balances [1,1,1] and F4=false, but pay A
and B respectively. Revealing F3 splits the two rule classes.
It does **not** make either first payee identifiable: A and B
remain possible within each resulting class. In the dry case,
F2 separates the two threshold rules without changing the known
fact that no payee was paid. A failure at the final slot can make
the full attempt flags agree under different rules. Complete
reports still leave 12, 42 and 12 different-outcome pairs for
skip/first-stop, skip/second-stop and first-stop/second-stop.

## Verification and limits

Independent literal replay matches 2,304 pooled partitions,
all 90 held CP243 projections, all 2,304 conditional CP242
partitions, and 8,064 immediate one-field comparisons (4,512
strict partition refinements). Lean checks the always-present
first attempt, the minimum second attempt with two permits and
scoped dry, payee and final-failure examples. It does not derive
the finite counts. Those depend on the held menus, positive costs,
known opening, clock and stipulated rules. No empirical records,
observed privacy cost, procurement outcomes or motive claims.
[Archive](../studies/archives/competition-purpose-cp244-three-rule-disclosure-budgets.zip) ·
[Next step](../prompts/244-next-research-step.md).
