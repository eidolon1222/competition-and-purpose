# CP242: Identify the rule with two fields, recover the whole report with four

[CP241](missing-balance-fields.md) removed one balance at a time.
CP242 holds the same 864 physical records, 18 known menu/funding
strata and two daily cutoffs. It tests all 128 subsets of three
post-position balances (B1–B3) and four attempt flags (F1–F4).
B4 is already shown as daily closing cash. Mask scope is known;
a hidden field isn't zero or false. No physical trace changed.

## Exact recovery, not just matching totals

| What must match the complete report? | Unique inclusion-minimal common set | Instances matching the target |
|---|---|---:|
| Rule | B3, F4 | 696 |
| First payee | B1, B2, B3 | 744 |
| Terminal paid set | B1, B2 | 768 |
| Rule, first and terminal jointly | B1, B2, B3, F4 | 590 |
| Full compatibility class | B1, B2, B3, F4 | 864 |

For a target, recovery means the *same identified instances* as
under the full report. For a class, it means the same remaining
candidate histories for that instance, even if they are ambiguous.
B3 and F4 already recover all 696 rule identities the full report
can reveal, but restore the exact compatibility class for only
420 instances (85 classes, versus 224 for the complete report).
The two fields help different traces: the rule-identification
sets from B3 alone and F4 alone have union equal to their joint
set. Of the 696 recovered, 158 need no optional field, 36 need
B3 when restricted to that pair, 472 need F4, and 30 can use either.
This breakdown is about the common two-field design, not all
alternative per-trace minima in the grid.

| Field budget (exactly) | Rule | First | Terminal | Joint | Full class |
|---:|---:|---:|---:|---:|---:|
| 0 | 158 | 476 | 718 | 140 | 144 |
| 1 | 660 | 714 | 762 | 486 | 418 |
| 2 | 696 | 740 | 768 | 536 | 516 |
| 3 | 696 | 744 | 768 | 574 | 612 |
| 4 | 696 | 744 | 768 | 590 | 864 |

Each cell is optimized separately. The one-field choices for rule,
first/terminal and joint are F4, B1 and F3 respectively. With three
fields B1+B2+F4 is uniquely best for joint (574), but only the
four-field set above attains the full 590. Of the 720 instances
where the daily report does not restore the full class, no single
additional field suffices for 400. The archive retains all ties,
per-instance minima, remaining one-field gaps, and all budgets
through seven. These are counts of fields, not time or money.

## Why the two kinds of fields aren't interchangeable

In the binary seven-unit grant, compare skip ABDC with stop ABCD.
Both pay A, B and C, end at zero, and record all four attempts.
After two slots both have 4 left. The skip rule fails at D in
slot 3 and pays C in slot 4; the stop rule pays C in slot 3 and
fails at D in slot 4. B3 is 4 versus 0, while F4 agrees. On a
dry day both rules have zero balances everywhere, but skip attempts
the fourth slot and stop does not. F4 separates that pair.

Even full reports leave the original 12 different-outcome
cross-rule aliases and 96 same-outcome aliases. In the fully
funded duplicate-price example, first payee A or B can remain
unidentified even when all observed fields agree. An unchanged
attempt log does not restore identity or give a reason for a
decision.

## Verification and limits

Independent literal replay matched 2,304 pooled partitions,
all 1,440 held CP241 projection/arm combinations including the
redundant-fourth controls, and 8,064 immediate one-field comparisons.
Of the latter, 3,264 strictly refine partition membership (not
necessarily a target). There are 36 distinct grid partitions
when comparing the complete roster of 18 strata jointly.
Lean checks numeric non-substitution examples, the always-attempted
first slot and keeping a duplicated daily cutoff; it does not
prove the reported finite optimum for real societies.

Fixed known cash, a daily clock, positive costs and two stipulated
execution rules make this a conditional model result. No new
empirical evidence, price of reporting, intent, or misconduct claim.
[Archive](../studies/archives/competition-purpose-cp242-mixed-report-field-budgets.zip) ·
[Next step](../prompts/242-next-research-step.md).
