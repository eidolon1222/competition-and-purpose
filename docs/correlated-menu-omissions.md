# CP261: dropping a price family can erase several apparently distinct rivals

## Main result

The exact common portfolio needs **12 menus** for one whole
minimum-price/multiplicity family deletion, **13** for one whole
maximum-price-band deletion, or **14** to meet both tests separately.
These constrained minima have 18, eight and eight tied portfolios.
A 14-menu common portfolio does not preserve every previously robust
row: many first-payee ambiguities cannot survive the correlated
deletions even if all 24 outsider menus are available.

For weak disclosure, exact widths, known grant and no posted quote,
**222** held rows under the full unnamed payment list can tolerate
any one individual-menu removal. Only **176** can tolerate every
A-family loss, **182** every B-band loss and **137** both separate
tests. The 39 A-only and 45 B-only rows show neither robust population
contains the other. The 137 are not claimed to survive one deletion
from each partition simultaneously.

## Design and finite outcomes

[Preregistration](../configs/correlated-menu-omissions.json) and
[archive](../studies/archives/competition-purpose-cp261-correlated-menu-omissions.zip)
pin CP260 and prior masks. Keep the 1,296 held histories and 11,664
expanded histories, 24 outsider menus and 36 prior scope/field cases
fixed. A partitions by minimum price and its multiplicity: the nine
group sizes in label order are 8, 5, 1, 4, 2, 1, 1, 1, 1. B partitions
by maximum-price bands [4,6], [7,9], [10,12], of sizes 11, 9 and 4.
One whole group is the unit of removal, not a standardized number
of menus or a statistical exposure. The two partitions are distinct
classifications of the same schedules, not independent random shocks.

A positive row retains its ambiguity only if at least one selected
rival is not deleted. If its full rival mask occupies at least two
groups, require two groups in that scheme. Otherwise retain one
group and report that row as capacity-limited. Protected and already
ineligible held histories are unchanged. The joint portfolio must
satisfy each scheme's feasible demand on every row; it does not claim
to retain the same witness under all possible removals.

Known exact-width cases:

| Scope and field | Minimum menus A / B / joint | Robust held rows A / B / joint |
| --- | --- | --- |
| Weak/no quote, base | 12 / 12 / 14 | 194 / 200 / 143 |
| Weak/no quote, largest payment | 12 / 12 / 14 | 176 / 182 / 137 |
| Weak/no quote, full payment list | 10 / 9 / 12 | 176 / 182 / 137 |
| Weak/exact-D quote, every field | 4 / 4 / 4 | 0 / 0 / 0 |
| Strong/no quote, every field | 10 / 10 / 12 | 141 / 150 / 109 |
| Joint optimum across all scopes and fields | 12 / 13 / 14 | No pooled row count |

In the exact known weak/no-quote arm, largest payment and full list
produce the same survivor memberships, confirmed by hashes, despite
the different portfolio sizes. In the full-list lex joint local
portfolio, deleting A=(1,2) restores first-payee attribution on 80
rows by deleting three selected menus. Deleting the B high band
[10,12] restores attribution on 71 rows by deleting four selected
menus. For B's own lex local portfolio the same high band removes
only two selected menus but restores the same 71 rows, as confirmed
by the restoration digest. This is not a ranking of comparably
sized or comparably likely shocks.

## Literal example

Under a one-unit grant, held BCAD pays A first, reports one anonymous
debit of 1, and matches three selected outsiders paying B first,
with schedules [1,1,2,11], [1,1,3,10] and [1,1,4,9]. Each has minimum
price 1 exactly twice. Removing A=(1,2) drops all three and makes A
identifiable again. These rivals span two B bands, so this row
survives B's separate group-removal test. Another one-unit history,
ABCD, also pays A first and has one anonymous debit of 1, with
different visible cash. Its four selected rivals include
[1,1,1,12], with three copies of 1, alongside the three schedules
with two copies. Every single A-family deletion leaves its
attribution ambiguous. Both claims are rebuilt from filtered
physical report classes at the same local joint portfolio.

## Verification and limits

The primary search compiles outside-group demands to ordinary
hitting obligations. The independent enumeration starts with raw
groups and scans full cardinality layers after forcing unavoidable
menus. They agree on all minima and ties over **111** cases (15 raw
instances), using at most 36 primary nodes and 988 independent
subsets per instance. The 36 individual-menu anchor hashes match
CP260; nine known exact-width cases reproduce **197** unique literal
restrictions, each counted once per arm and retained set.
Sixteen focused Python tests and eight Lean 4.19.0 declarations
check the report and formal rules. Lean proves survival is
equivalent to witnesses in two distinct groups under one scheme,
and separation does not imply simultaneous survival. It does not
verify the Python search, the numeric optima, or ledger realism.

The group definitions are transparent but stipulated, the choices
come from one fixed menu universe, and loss of attribution is not
evidence of investment behavior, strategic equilibria, privacy,
market failure frequency, or Land's interpretation. Unequal shocks
and endogenous market responses remain open. No new empirical
observations or causal calibration are supplied.
