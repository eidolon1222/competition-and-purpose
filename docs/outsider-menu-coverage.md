# CP257: which added price menus break held attribution?

An attribution that was unique when only three menus were possible
can fail as soon as one more menu is admitted. For every originally
unique held record, we identify **exactly which of the 24 outside menus**
allow a compatible record with a different target. A menu that has no
such record does not invalidate the singleton. An originally ambiguous
record is ineligible, not a protected zero. Full history identity
includes menu, grant, rule and order, not order alone.

## Exact menu and pair coverage

All arms retain exact aggregate paid and count. The table shows first
payees that cease to be uniquely identifiable among the same held
records, at ledger 3, exact amount buckets and known grant. A best
pair counts the union of affected records, not the sum of its two
counts. Results are not invoice frequencies.

| Quote | Added disclosure | Held first singletons | Largest single-menu loss | Largest pair loss | Loss with all 24 |
|---|---|---:|---:|---:|---:|
| None | None | 1,026 | 246 | 285 | 410 |
| None | Maximum | 1,032 | 222 | 248 | 300 |
| None | Full list | 1,032 | 222 | 248 | 276 |
| Exact D | None | 1,108 | 92 | 183 | 284 |
| Exact D | Maximum | 1,108 | 84 | 167 | 252 |
| Exact D | Full list | 1,108 | 78 | 155 | 228 |

Without a quote, **[1,1,2,11]** alone accounts for 222 of the 300
maximum-based losses and 222 of the 276 full-list losses. Four pairs
tie at 248 for both fields; all include that menu, paired with one of
[2,3,3,7], [2,3,4,6], [2,3,5,5], [3,4,4,4]. No pair accounts for every
first-payee loss in these arms. With exact D, [1,1,2,11] causes no first
losses: the most disruptive single becomes [1,1,5,8], and the top pair
adds [1,1,4,9]. These maxima refer to listed scopes and are not estimates
under a distribution of menus.

For the strongest tested ledger, all three arms have the same exact
loss masks, with 237 first losses but no rule losses. At ledger 3,
exact buckets and no quote, all three fields lose the same 271 terminal,
27 rule, 47 joint, and six full-history singletons under full expansion,
even though their first and menu counts differ. The exact-D arms in
the table lose 228 terminal, 11 rule, 46 joint and two full-history
singletons in all three fields. The archive preserves all zero masks
and complete per-menu, pair and all-support outputs.

## Worked case
With no quote, grant 15, observed cash 14 then 6, four payments
totaling 15, and max 8, the original menu [1,2,4,8] with order ADBC
initially identifies A as first. Admitting the single menu [1,1,5,8]
allows order BDAC with B first and the same report. It is the only
outsider threatening this held row under the maximum. Publishing the
full list rejects [1,1,5,8], leaving six compatible records, all first
payee A; the max class had 24. Both histories pay ABCD. Separately, a
grant-7 example loses its unique complete-history ID when an outsider
with the same order **ACDB**, rule, paid recipients and actual debits
becomes compatible. A complete-history ID is not a recipient.

## Reproduction and limits
The [registration](../configs/outsider-menu-coverage.json) pins CP256.
Independent literal loss columns and direct class restrictions match
the mask algorithm on zero, all 24 singles, all 276 pairs and full
expansion across 36 blocks (10,872 combinations). The 36 full-support
loss vectors match CP256's exact row-level digests. The
[archive](../studies/archives/competition-purpose-cp257-outsider-menu-coverage.zip)
contains all compressed mask vectors, per-subset counts and exact witnesses.
Sixteen focused Python tests and eight Lean 4.19.0 declarations accompany
the result. Lean proves the union and monotonicity statements for a
held singleton, not the enumeration or monotonicity of the difference
between disclosure fields.

The largest effects are conditional on how the finite candidate menu
universe was constructed. No menu distribution, strategic behavior,
privacy risk or real invoices were estimated.
