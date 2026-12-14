# CP254: unnamed amounts disclose some first payments

## Question and exact result

CP253 appended a payment count. CP254 holds its settlement process
fixed and compares an **unordered list of individual amounts actually
paid**, preserving repeats, to **exact aggregate payment plus count**.
No new name, order, unpaid quote, or timestamp is disclosed.

Across 1,296 held histories and 54 reporting scopes, the list strictly
refined compatibility in 12 scopes. In all six ledger-3/no-quote scopes
it identified six additional first payees per scope: **1,026 → 1,032**.
The same records can occur under multiple scopes; these are not 36
independent histories. No grant, rule, terminal paid-name set, joint
outcome, or complete history became uniquely identifiable. No rule
or terminal candidate set changed, even where individual compatible
histories were removed.

| Held ledger and quote | Scopes affected (of 6) | Additional first / menu singletons per affected scope | Histories with a smaller compatible class per affected scope |
|---|---:|---:|---:|
| 3, no quote | 6 | 6 / 60 | 60 |
| 3, exact A | 6 | 0 / 24 | 24 |
| 3, exact D | 0 | 0 / 0 | 0 |
| 7 or 119, any quote | 0 of 36 scopes combined | 0 / 0 | 0 |

Each ledger/quote arm has three paired widths and two grant visibility
conditions. Appending count or exact total to the list leaves all
memberships exactly unchanged. Holding menu fixed does the same for
the comparison of list against total plus count: enumerating subsets
of each registered menu separately shows that its (sum, count) uniquely
determines the amount composition, though not the paid names or order.
In these menus D identifies the menu. This negative control is not a
general identity claim about other price schedules.

## Worked comparison and limit

Grant 15, ledger 3, no quote, exact buckets: the binary-menu history
starting **B, C, A, D** and duplicate-menu history starting **A, C, B, D**
both first show cash **13, 9**, pay four claims totaling 15, and close
with 0. They are compatible with the same exact-total-plus-count
report. Their sorted actual payments differ: **[1, 2, 4, 8]** versus
**[2, 2, 4, 7]**. Revealing the first list shrinks the class from
18 to six and narrows the possible first payees from A or B to B;
the terminal set was already ABCD. For the stipulated grant 7 and
duplicate menu, the orders ABCD and BACD both show **[2, 2]** under the
strong ledger and exact D, so the possible first payees remain A/B.
A separate worked split at grant 15 shrinks 12 histories to six without
changing the first or terminal candidates.

Composition's gains are not the gains from adding exact aggregate
payment to just a count. At ledger 119, exact D and hidden grant in
4/4 buckets, revealing exact aggregate payment in addition to count
raises first/terminal singleton coverage **986/1,022 → 1,112/1,148**;
composition adds nothing. Exact payment does not automatically reveal
closing cash under a hidden grant: in that example 24 records remain
ambiguous on exact closing cash. At ledger 119, known grant, no quote
and 2/2 buckets, exact total plus count and the list both have 190
classes, 1,036 unique first payees and 1,071 unique terminal sets.

## Reproduction and limits

Keep all six grants, three price menus and three rules, and the same
positive paid-event and day-clock semantics. Retain both existing
buckets even when an extra field makes a coordinate redundant. The
[registration](../configs/unnamed-payment-composition.json) pins inputs.
Primary trace refinement and independently implemented literal
settlement/bitset intersections match every compatibility class across
324 partitions (55,157 classes summed across arms). All 108 held CP253
none/count profiles match exact digests and complete membership bits.
Sixteen focused Python tests and eight Lean 4.19.0 declarations.
The [archive](../studies/archives/competition-purpose-cp254-unnamed-payment-composition.zip)
includes reproducible sources, full report, formal audit and exact
worked witnesses.

Lean proves standalone permutation, arithmetic, redundancy and
counterexample facts, not correctness or generality of the enumeration.
The main limitation is the stipulated support: only three fixed menus,
six grants and four claims, with noiseless reports and known candidate
histories. A different menu or incomplete/noisy records can invalidate
both the positive pattern and the finite nulls. This adds no evidence
on real invoices, privacy risk, reporting cost, strategic behavior, or
Land's text.
