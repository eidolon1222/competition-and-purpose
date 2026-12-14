# CP258: the smallest set of outsider menus that reproduces every first-payee loss

For each report format, CP257 recorded which outside menus make an
originally unique first payee ambiguous. CP258 asks how many menus,
admitted together, can reproduce **every** first-payee loss that occurs
when all 24 outsider menus are admitted. It counts only losses among
the same 1,296 held histories. Originally ambiguous records and
records unaffected by all outsiders are not obligations.

## Exact minima

The columns use the same exact total and count, with the indicated
additional report. With the weaker ledger and no quotes, the full
list reduces the smallest portfolio from **10 to 7 menus** relative
to reporting the maximum. All 18 minimum-cardinality portfolios are
retained for each of those two arms.

| Reporting scope | Total + count only | + Maximum | + Full payment list | Optimal portfolios (respectively) |
|---|---:|---:|---:|---|
| Weak 3, no quote | 10 | 10 | 7 | 18 / 18 / 18 |
| Weak 3, exact D | 4 | 4 | 4 | 1 / 1 / 1 |
| Strong 119, no quote | 8 | 8 | 8 | 18 / 18 / 18 |

These minima and ties hold across both paired bucket widths and grant
visibility conditions in each listed arm, even when the number of
affected records differs. For example, weak ledger/no quote with
known grant and exact buckets loses 410 / 300 / 276 first payees
under full expansion. With hidden grant and width four, it loses
414 / 304 / 280 instead. The portfolio size is not the loss count,
a robustness score, or a probability.

After removing duplicate obligations and any obligation containing
a smaller one, the 36 arms reduce to four distinct instances.
Each instance's smallest distinct constraints are mutually disjoint.
One menu must be chosen from each. In the 10-menu instance, seven
menus are forced and the remaining groups have 2, 3 and 3 choices.
For the 7-menu instance four menus are forced, with the same three
choice groups. The exact-D case consists of four forced menus.
This gives a direct lower bound and explains the tie count of 18,
independently of the search algorithm.

## Worked case
With the weak ledger, full list and no scheduled quote, consider grant
7. Binary-menu order **ABDC** pays A first; order **BCDA** under
**[1,1,2,11]** pays B first. Both show balances **6, 4**, pay
**[1,2]** totaling 3 across two claims, and close with 4. No other
outsider challenges that held first payee under this report. Remove
[1,1,2,11] from a minimum portfolio and A becomes unique again for
that held report. The archive retains one literal necessity witness
for every menu in every lexical minimum, alongside all tied sets.

## Reproduction and limits
The [registration](../configs/minimum-outsider-portfolios.json)
pins parent menus, mask and report receipts. Thirty-six parent
held-loss membership digests and both physical populations match.
Each lexical optimum is checked directly by restricting actual
compatible-history classes; removing each chosen menu is checked
on its witness. Branch search and independent cardinality enumeration
agree for every instance; the latter examined 3,346 candidates in
total across the four instances after forced obligations. Sixteen
focused Python tests and eight Lean 4.19.0 declarations accompany the
[archive](../studies/archives/competition-purpose-cp258-minimum-outsider-portfolios.zip).

Lean confirms narrow facts about hitting, subsumption, disjoint
obligations and private witnesses. The numerical minima and tie
catalogs are exact verified model results from the fixed menu support,
not Lean proofs of the enumeration, empirical privacy findings or
evidence of strategic behavior.
