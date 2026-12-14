# CP260: how much outsider-menu omission can first-payee ambiguity withstand?

## Finding

For zero through three omissions, the smallest **common** portfolio
needs **11, 14, 16, 18** of the 24 outsider menus, respectively. It
preserves the maximum feasible tolerance on each affected row under
each of the 36 report scope/field cases. The tied exact optima number
18, 9, 1, and 1. This is a joint optimum, not the union of per-field
choices. Four outsider menus cover all first-payee losses in the
exact-D quote scope, but **not a single one** of those affected rows
can tolerate even one omission: each depends on exactly one outsider.

The outcome here is failure to identify the *first payee* from the
available report classes. More supported ambiguity is not necessarily
better market performance or better disclosure.

## Fixed histories and exact calculation

[Registration](../configs/menu-omission-capacity.json) and the
[standalone reproduction archive](../studies/archives/competition-purpose-cp260-menu-omission-capacity.zip)
pin CP259's archive, exact report and loader; these pin CP258/CP257
masks and CP256 physical and exact partition receipts. The three
quoting scopes, exact/width-four bins, known/hidden grant and three
fields reuse the same 1,296 held and 11,664 expanded histories.

An already ambiguous held class is ineligible; a unique held class
with no conflicting outsider is protected. A positive mask contains
the distinct outsider menus that can supply a conflicting first payee.
For tolerance target k, select at least min(k+1, mask size) of them.
That is an attainable target even for one-menu masks. It does **not**
make a one-menu mask robust to any positive number of omissions.
A row is k-robust only with at least k+1 selected rivals, not merely
because its capped obligation is fulfilled.

Known grant, exact widths:

| Scope and field | Minimum menus (k=0,1,2,3) | Robust rows (k=0,1,2,3) |
| --- | --- | --- |
| Weak/no quote, base | 10, 14, 16, 18 | 410, 258, 204, 190 |
| Weak/no quote, largest payment | 10, 14, 16, 18 | 300, 222, 186, 184 |
| Weak/no quote, full unnamed payment list | 7, 11, 14, 17 | 276, 222, 186, 184 |
| Weak/exact-D quote, base / largest / list | 4 each at every k | 284 / 252 / 228 at k=0, then 0 |
| Strong/no quote, any field | 8, 11, 14, 17 | 237, 183, 154, 152 |

For the weak no-quote largest-payment and full-list outcomes, the
positive-k counts in this table are not just equal: at each of k=1,2,3
the held-row membership digests match. The full list has fewer
singleton rival masks and needs fewer selected menus, even though its
robust survivors in this scope are the same. Hidden grant with
width-four bins adds four robust rows in these weak no-quote fields at
each k, without changing their minima. These are finite statements
about the released scope/field definitions.

The largest restoration in the weak exact-width known/no-quote full
list is 0, 35, 70, 87 rows for deletion budgets 0–3 from its respective
local lex-first selections. Those are maxima across single deletion
*sets*, not counts of all capacity-limited rows, not deletion
probabilities, and not a comparison of alternative tied minima.
For k=3 the same exact-D full list restores at most 193 of its 228
ambiguous rows in one deletion of up to three of its four menus.

## Two literal controls

* Grant 1, held ABCD, first A, debit [1]. Five of six conflicting
  outsider menus are selected at k=3. Four visible report twins are
  BACD with schedules [1,1,2,11], [1,1,3,10], [1,1,4,9], [1,1,5,8];
  every one pays B first with the same anonymous debit and visible cash.
  All 15 subsets deleting at most three of these four leave the literal
  report ambiguous. By witness count the row survives any three
  deletions from the selected portfolio.
* Grant 7, held ABDC, first A, debits [1,2]. There is only one matching
  outsider with a different first payee, BCDA at [1,1,2,11]. Its deletion
  restores unique attribution A. No larger selection from this fixed
  universe can substitute an absent second rival.

## Reproduction and limits

The primary search removes a constraint only when a subset requires at
least as many hits. Admissible disjoint residual demand bounds and
all mandatory residual combinations preserve exact ties. An independent
enumeration first forces any entire mask where demand equals support,
then scans every cardinality up to and including the optimum. Both agree
over 148 cases, 17 distinct raw constraint sets, inspecting at most
35 primary nodes and at most 3,214 independent subsets per instance.
The 72 CP258/259 local anchors and one CP259 common anchor preserve exact
tie membership as well as size and reference hashes. On nine
known/exact scope-field cases the 486 unique literal restrictions
compare actual filtered physical fibers, not just optimized masks.
A literal comparison counts once per distinct retained set and arm.
No optimizer cap bound here; the 16 tests include seeded exhaustive
brute force, cap-failure controls and pinned exact report bytes.

Lean 4.19.0 proves the arbitrary-k counting statement on the list of
selected conflicting witness menus: surviving every deletion filter
of at most k hits is equivalent to having more than k hits. The menu
interpretation lists every distinct menu once. The additional results
prove saturation, an upper support bound and safe demand dominance.
This does not certify the Python code, the numeric optima, the ledger
generator or an institutional causal claim.

Strongest limitation: outsider omissions are unconstrained and
unweighted, menus come from the same fixed modeled universe, and
conditional ambiguity is not strategic selection, fault probability,
privacy, empirical invoice behavior or evidence for a claim by Land.
Correlated omissions of menus sharing a market constraint may behave
differently. No new external observations or calibration are supplied.
