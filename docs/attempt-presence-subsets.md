# CP240: The fourth attempt flag is enough, if the balances stay visible

This is a fixed-ledger reporting experiment on the
[CP239 stop/skip comparison](stop-or-skip.md), not a new payment policy.
Hold all 864 traces fixed: 24 priority orders per rule in each of 18
known menu/funding strata. Compare the same 48 candidate instances
within each stratum, with no weighting and no advance knowledge of
the true rule or priority. Keep the two daily cutoffs and all four
padded day-two balances. Disclose each of the 16 subsets of the four
attempt-presence flags. A withheld position is unknown, not false.

## Exact finite results

| Highest flag shown | Classes | Rule | First payee | Terminal set | All three | Cross-rule aliases with different outcomes |
|---|---:|---:|---:|---:|---:|---:|
| None or first | 203 | 320 | 744 | 768 | 286 | 180 |
| Second | 207 | 512 | 744 | 768 | 478 | 180 |
| Third | 217 | 656 | 744 | 768 | 574 | 36 |
| Fourth | 224 | 696 | 744 | 768 | 590 | 12 |

These are identified trace counts, not probabilities. Equal partitions
were checked by full membership, not just class counts. Among the 16
masks, the fourth flag alone is the **unique inclusion-minimal subset**
that reproduces the complete partition across all strata. For the
rule and joint targets it is also the only uniformly minimal mask
that preserves exactly the instances identified under all flags.
First payee and terminal set already attain their complete-flag
identified sets without any flags. No mask identifies every trace
for any target across the grid. Within arms, absolute identification
is possible in 13 (rule), 14 (first payee), 15 (terminal set), and
10 (joint) of 18 strata. The archive gives each arm and trace.

Of the 864 instances, 320 identify the rule with no flags, 192 have
any one of positions 2–4 as a minimal option, 144 need position 3 or
4, 40 need position 4, and 168 cannot identify the rule at all.
For the joint target the corresponding numbers are 286, 192, 96,
16 and 274. The first and terminal targets are either determined by
the balances alone or unresolved even with all flags.

Deleting only position 4 from a full report collapses seven classes,
loses rule identification on 40 instances and joint identification
on 16. Deleting any one of the first three from the full report
loses none. If only one flag can be shown, the extremes are 320–696
rule and 286–590 joint identifications; first and terminal stay 744
and 768. With two flags the rule range is 512–696 and joint 478–590;
with three, 656–696 and 574–590. All exact attaining masks and the
576 one-flag erasures are retained.

## Worked case and counterexamples

Dry binary stratum: both rules keep balances at zero. Skip attempts
all four claims; stop attempts one and then leaves three positions
unattempted. The first flag agrees; any later flag resolves the rule.
This produces no evidence about which policy a real administrator used.

At grant seven with amounts 1, 2, 4 and 8 in that order, both rules
pay A, B and C and attempt (but fail) D. A fourth true flag is not
evidence of skip. In the fully funded duplicate-price stratum, skip
ABCD and stop BACD both start with 15 and report [13, 11, 7, 0],
all flags true, and all four paid. The first payee differs (A vs B).
The twelve different-outcome full-report aliases are all in that
stratum. There are also 96 same-outcome cross-rule aliases, including
84 matched-priority aliases. Outcome equality compares total paid,
closing cash, terminal names and first payee, not the attempt events.

## What was proved and what was not

Lean checks a numeric stop ledger: attempts form a leading run; skip
marks every slot as attempted. With positive costs, under stop the
number attempted is the number of strict balance drops before the
first flat slot, counting that flat slot itself if it exists. That
is why, given the opening cash and every post-position balance, the
last flag can finish the job of reproducing the presence pattern:
a false last flag implies stop under these two rules; a true one
makes the whole vector true under either rule. These are formal model
statements, not inferences about real-world administration.
The population counts, all mask/target equivalences, and witnesses
are exact finite Python results independently rechecked from the
held event ledgers, not population-level Lean proofs.

The strongest limitation is structural: clock, positive payments,
complete cash observations and the two lawful attempt patterns are
given. If zero-priced payments are allowed, two stop orders with
the same menu and padded balances can have different attempt
prefixes and the same false fourth flag (Lean provides a checked
example). Missing balance observations or a different allowed policy
may also break the equivalence; this experiment does not test them.
No new empirical evidence, misconduct inference, or institution-level
claim about observed practice. See the [archive](../studies/archives/competition-purpose-cp240-attempt-presence-subsets.zip)
and [next research step](../prompts/240-next-research-step.md).
