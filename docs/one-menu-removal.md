# CP259: which first-payee ambiguities survive one menu removal?

An originally unique held first payee becomes ambiguous if any
compatible outsider history has a different first payee. If exactly
one outside menu can supply that rival, the ambiguity is inherently
fragile: even admitting all 24 outsider menus cannot make it survive
removing that menu. Where two or more menus can supply rivals, a
portfolio preserves the ambiguity under any one removal by including
two distinct such menus. We require both at once: one hit for each
fragile row and two hits wherever feasible.

## Exact results

All arms retain exact aggregate payment and count. The table shows
minimum menus and **robust / fragile held records**, at exact buckets
and known grant. Ties are all retained. The minima and tie counts are
the same at both bucket widths and both grant visibility conditions,
but the numbers of affected records can differ.

| Report scope | Total + count only | + Maximum | + Full payment list | Number of optimal sets |
|---|---:|---:|---:|---|
| Weak 3, no quote | 14 (258 / 152) | 14 (222 / 78) | 11 (222 / 54) | 9 each |
| Weak 3, exact D | 4 (0 / 284) | 4 (0 / 252) | 4 (0 / 228) | 1 each |
| Strong 119, no quote | 11 (183 / 54) | 11 (183 / 54) | 11 (183 / 54) | 9 each |

One jointly optimized **14-menu portfolio** meets all 36 blocks'
requirements; nine distinct portfolios tie. This is not a union of
independently selected lexical minima. At weak no-quote known/exact,
the maximum and the full list have the same 222 robust rows by count,
which is not by itself a claim of membership equality. Both lose at
most 35 ambiguities on any one deletion of their chosen lexical set;
the full list has 24 fewer fragile rows overall. In the exact-D arms,
every loss depends on a single outsider menu. Matching the scheduled
D quote does not make the four-menu portfolios robust to loss of a
member. Known/exact values are examples, not rates.

## Worked case
With the weak ledger, exact buckets, known grant and full list, the
held binary-menu history ABCD at grant 1 identifies A as first. Both
[1,1,2,11] and [1,1,3,10] admit a B-first rival, showing zero for both
visible cash balances and the same single payment of 1. Removing either
of those menus still leaves the other compatible rival. In contrast,
the grant-7 ABDC held history with payments [1,2] and balances 6,4 has
only [1,1,2,11] as a violating menu. Removing it restores A as the unique
first payee.

## Reproduction and limits
The [registration](../configs/one-menu-removal.json) pins CP258's
single-hit minima and CP257/256 exact first-payee loss memberships.
There are five distinct local or common demand instances; branch
search and exhaustive independent cardinality enumeration agree on
every minimum and tie. For each of 36 arms, the local and the
common lexical portfolios were checked on actual restricted report
classes at zero removals and on removal of every chosen menu
(912 literal checks). The [archive](../studies/archives/competition-purpose-cp259-one-menu-removal.zip)
retains exact deletion membership hashes, demand and tie catalogs,
16 Python tests and eight Lean 4.19.0 declarations.

Lean verifies the two-hit equivalence and demand-aware dominance.
These minima and robustness counts are exact model results conditional
on fixed support and the chosen omission criterion. They are not
estimates of real invoice behavior, policy efficacy or privacy.
