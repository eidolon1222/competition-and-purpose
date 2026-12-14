# CP262: two simultaneous price-family losses expose an irreducible limit

## Finding

In the weak, known-grant, exact-width case with the full unnamed
payment list and no posted quote, **137** of 276 affected held
histories survived both family tests when applied separately. Only
**24** survive every simultaneous A-and-B pair. For the other **113**
formerly robust histories, at least one pair eliminates every
conflicting witness even when all 24 outsider menus are available.

Yet the **14-menu common minimum and all eight tied common optima
are unchanged** from the separate tests. All 36 local optima and
their exact ties are unchanged too. The fixed CP261 portfolios
achieve every attainable row-event on this complete paired roster:
no portfolio-induced loss was found. These facts are compatible
because an impossible row-event is excluded from conditional
portfolio obligations, not treated as either protected or robust.

## Design

[Registration](../configs/paired-menu-omissions.json) and the
[standalone archive](../studies/archives/competition-purpose-cp262-paired-menu-omissions.zip)
pin CP261, both partitions and exact first masks. CP262 keeps the same
24 outsider menus, 36 arms, 1,296 held and 11,664 expanded histories.
The 40 labeled events are sham, nine single A, three single B, and
the 27 A×B pairs. Each pair removes the union. There are 25 different
unions; 14 labeled pairs overlap and 13 are disjoint. Paired events
remove 4 to 16 of the 24 menus. Labels remain separate even if their
excluded menus coincide. They are not equiprobable or equal-size shocks.

For a positive rival mask, a portfolio must contain at least one
witness outside the removed union whenever the full mask has any.
A full-mask exhaust is an inherent restoration of first-payee
attribution. A portfolio exhaust while a full-menu witness still
exists is avoidable under the finite universe. Ordinary coverage
is required by the sham; already ineligible and already protected
histories stay out of these categories. A universal pair survivor
must survive all 27 labeled pairs. The exact report records inherent,
portfolio-induced, total-restored and surviving bitset digests for
each arm and event under each of four fixed or optimized portfolios.
A row appearing under more than one labeled event is not counted as
a distinct history for a second time.

Known exact-width cases:

| Scope and field | Separately robust | Universally pair-robust | Paired minimum |
| --- | ---: | ---: | ---: |
| Weak/no quote, base | 143 | 24 | 14 |
| Weak/no quote, largest payment | 137 | 24 | 14 |
| Weak/no quote, full payment list | 137 | 24 | 12 |
| Weak/exact-D quote, every field | 0 | 0 | 4 |
| Strong/no quote, every field | 109 | 24 | 12 |

The same 24 held histories survive every pair in all 24 no-quote
arms, with the same digest, not just the same count. Exact-D has
none. The 24 are per-arm matching history IDs, not a population
estimate. Every lex local and common CP261 portfolio has zero
avoidable restorations in the 36×27 arm-event grid. As a secondary,
post-registration diagnostic, the sorted inclusion-minimal hitting
clauses coincide for the separate and simultaneous formulations in
all 36 arms, so the complete feasible sets coincide for these
inputs, not just the optima. That does not say the per-row
conditional obligations coincide before aggregation and reduction,
or that the equivalence holds for new masks or price families.

## Literal example

Under a one-unit grant, held ABCD pays A first, reports one anonymous
debit of 1, and has six full-universe counterexamples paying B first.
The A family with minimum 1 occurring twice removes five of those
price menus; the remaining one is [1,1,1,12]. The B band with
maximum 10–12 removes that menu and two others; lower-maximum twins
remain. Together the families remove all six rival menus, making A
identifiable again. The event removes seven of 24 menus overall,
not nine, because two are in both groups. The literal class agrees
at the old and new local portfolios and the full universe under
sham, A alone, B alone, and their union. In this full-list arm this
event restores attribution in 227 of 276 affected histories, leaving
49 ambiguous for that event; only the 24 survive every event.
The preregistered avoidable worked-example search returned no case.

## Verification and limits

Two exact solvers agree over 37 cases (five distinct raw mask
instances). The primary branch search uses nonempty complements
and inclusion-minimal clauses. An independent raw event enumeration
forces sole survivors and checks all cardinality layers through
every optimum. At most 26 primary nodes and 576 independent subsets
were examined per instance. The 72 CP261 lex separate portfolio
anchors match exact membership; 312 distinct retained-set/arm
combinations replay the physical classes. Sixteen focused Python
tests and eight Lean 4.19.0 declarations check exact bytes and
narrow logic: union complement, full-support dominance, two kinds
of failure, subset clause implication, and a converse failure.
Lean does not certify the numeric search or data generation.

Strongest limitation: which masks are exhausted and which clauses
are redundant depends on these 24 modeled outsider menus and the
stipulated two partitions. This is not a forecast of correlated
price changes, a guarantee on actual disclosures, evidence about
strategy, or calibration using observed markets. No new empirical
observations or causal inference are supplied.
