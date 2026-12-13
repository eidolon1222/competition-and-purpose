# CP241: The first missing balance makes the third flag useful

The same 864 physical payment traces from [CP240](attempt-presence-subsets.md)
are observed within the same 18 known menu/funding strata. Keep both
daily cutoffs and compare five visibility patterns for the four padded
day-two balances: all four, or omit exactly one. Cross each with all
16 presence-flag masks. Positions are indexed and the visibility mask
is known. An omitted balance is not zero; an omitted presence flag
is not evidence that no attempt occurred. No payments, attempt
events, orders, cash levels or eligibility changed.

## Exact finite results

| Balance omitted | Classes with all flags | Rule | First payee | Terminal set | All three | Cross-rule aliases with different outcomes |
|---|---:|---:|---:|---:|---:|---:|
| None | 224 | 696 | 744 | 768 | 590 | 12 |
| First | 141 | 696 | 544 | 756 | 542 | 112 |
| Second | 151 | 696 | 724 | 764 | 570 | 24 |
| Third | 160 | 684 | 740 | 768 | 574 | 24 |
| Fourth | 224 | 696 | 744 | 768 | 590 | 12 |

These are exact counts of partitions, instances identified, and pairs
of different physical outcomes, not population frequencies. All
288 complete-balance partitions and their target memberships match
CP240 controls. The 1,440 partitions were independently rederived
from the held ledgers. Every omission and presence erasure was
checked by exact membership rather than just counting classes.

Only omitting balance 1 breaks the result that flag 4 alone
reproduces the same cash mask's all-flag partition. Adding flag 3
splits three classes (all stop-only) and identifies 10 additional
first payees, 20 additional terminal sets and 10 additional joint
targets. It adds no rule identities and removes no cross-rule
aliases. The unique inclusion-minimal flag mask for this partition
is positions 3 and 4. When judging targets individually, position 4
is enough for rule, position 3 for first payee and joint, and both
are needed for terminal set on this grid. With balance 2 or 3
withheld, flag 4 still matches the same-mask report with every flag;
it does not rebuild the complete-cash partition. Position 4 cash
can always be left out here because the daily record already gives
the same closing balance.

## What breaks and what does not

Consider a late grant of 3 and claim prices A=1, B=2, C=3, D=9.
Stop in order ABCD pays A and B, attempts C and fails, and leaves
D unattempted. Its balances are [2, 0, 0, 0] and flags [1, 1, 1, 0].
Stop in order CABD pays C, attempts A and fails, and has balances
[0, 0, 0, 0] and flags [1, 1, 0, 0]. Same daily cash and totals,
same remaining balances when the first is withheld, same fourth
flag. Flag 3 separates them. Their first payees and terminal sets
differ although the stop rule is already identified.

Restoring the same-cash partition does not restore all the
information lost with the first balance. Across the grid, even all
flags leave 200 fewer first-payee identifications than the held
complete report, and 100 additional cross-rule pairs with different
outcomes. For example, the binary seven-unit grant with skip ABCD
and stop BACD gives first payee A or B and identical remaining
balances [4, 0, 0]. Both attempt all four slots; only the first
balance distinguishes their first payees in these reports. The
original dry controls, fourth-attempt failure, and fully funded
duplicate-price aliases all remain.

## Formal scope and limitations

Lean checks that omitting a duplicated daily closing balance cannot
change equality of observations. It also checks a narrower
positive-cost stop lemma: if the fourth slot was not attempted,
the known opening, first balance and closing balance recover the
number attempted. No first debit means one attempt; a first debit
that already reaches closing means two; otherwise there were three.
This explains the asymmetry in the fixed rules, not the numerical
frequency of missing or late records. Lean checks the numeric
worked alias, not the reported population counts; those are exact
finite Python results.

The comparison assumes fixed scope, complete daily totals, positive
costs, an unchanged cash clock, and exactly two execution rules.
Another pattern of missing cash, another lawful rule or a different
payment convention may change what is identified. No empirical
refresh, claim about real logs, intent or misconduct.
[Archive](../studies/archives/competition-purpose-cp241-missing-balance-fields.zip) ·
[Next step](../prompts/241-next-research-step.md).
