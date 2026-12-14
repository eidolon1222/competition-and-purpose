# CP256: the largest payment stops being sufficient when price support expands

CP255 found that reporting the largest payment, in addition to exact
total and count, identified the same compatible histories as the full
unnamed list. That equivalence holds for the **three original menus**.
It does not survive opening the candidate set to **all 27 sorted
four-claim positive-integer menus totaling 15**.

## Exact results

All six grants, three rules, 24 orders, posting clock and report semantics
are unchanged. There are 1,296 held histories and 11,664 expanded
histories. Every new menu has the same opportunities; these are possible
histories, not frequencies. Every experimental arm keeps exact paid total
and count. In the eight weak-ledger scopes, including those with exact D,
the full list adds 53 compatible classes relative to the maximum
partition, shrinks compatibility for 816 records, and newly identifies
**212 first payees and 816 quoted menus per scope**. It does not newly
identify terminal paid sets, rule, joint outcome or a unique full history.
The eight scopes overlap; do not add their history counts. In the four
strong-ledger scopes the maximum still matches the full-list partition
exactly.

| Ledger/report, expanded sample, exact buckets + known grant | First unique, total/count only | + bit ≥8 or count ≥8 | + count ≥2 | + maximum | + full list |
|---|---:|---:|---:|---:|---:|
| Weak 3, no quote | 5,076 | 5,256 | 5,534 | 5,616 | 5,828 |

At total payment at most 15, two payments of at least eight cannot both
occur, so the bit and count at eight agree as partitions. The other
registered counts, exact membership hashes and every scope are in the
[archive](../studies/archives/competition-purpose-cp256-expanded-menu-payment-support.zip).

## Literal counterexample

Grant 7; both histories report first two balances **4, 4**, pay
**7 across three payments**, close with **0**, and share largest payment
**3** and scheduled D quote **8**. Under menu **[2,2,3,8]** and skip
order CDAB, C is first; under **[1,3,3,8]** and BDAC, B is first. Both
end with ABC paid. The full actual payment list **[2,2,3]** shrinks the
first history's compatible class from **12 to four**, all first payee C.
The other list **[1,3,3]** instead shrinks its class from 12 to eight
without resolving B versus C. Thus partition refinement need not identify
a payee. Exact D is the scheduled quote, not the actual payment; it cannot
distinguish the two menus. The held same-menu order ambiguity with
**[2,2]** also remains.

A separate comparison keeps the focal rows fixed to the original 1,296.
For the weak no-quote known-grant arm at exact buckets, expanding the
possible menus removes 300 previously unique first-payee identifications
under the maximum; it removes 276 under the full list. Restricting
each expanded class back to original histories recovers the exact held
partition in all 72 checks. The lost identifications come from larger
candidate support, not from changing the held payments.

## Reproduction and limits

The [registration](../configs/expanded-menu-payment-support.json)
pins 27 menus, two tested support sets, 12 reporting scopes and six
disclosure arms. Two literal settlement and report implementations
match all 144 partitions (48,714 classes summed across arms) and the
full physical report coordinates. All 72 held CP255 anchors match
exact partition digests and membership bits. Sixteen focused Python
tests and eight Lean 4.19.0 declarations; Lean verifies restriction,
weakening and small arithmetic counterexamples, not the enumeration.

The expanded support is still restricted to sorted price assignments,
four claims, total quoted cost 15, and noiseless reports. It does not
show that the list is necessary on every admissible report, or establish
real invoice behavior, privacy risk, reporting cost or strategy.
