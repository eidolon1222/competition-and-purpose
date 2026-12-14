# CP264: One price-band edge separates the two portfolio problems

**Question.** [CP263](menu-clause-certificates.md) found that paired
and separate omissions implied the same menu portfolio demands at
the original band boundaries, even though several paired clauses
relied on other report masks. Does that equality survive changing
where a whole price-family omission draws its boundary?

**Design.** Keep all 24 outsider menus, 36 arms and their 1,296 held
reports, the common union of positive rival masks, and every A family
fixed. Change only the two inclusive upper cuts for B, whose categories
are based on each menu's maximum price. Within each cut compare the
same underlying shield of outsider menus and the same scope of each
sham, A, B and paired event. Require the portfolio to hit each
nonempty surviving rival set. An empty set under the full universe is
inherent restoration, not a portfolio violation. Do not drop or
resample a report when its shock outcome changes.

## Exact results

| B upper cuts | Band sizes | Local arms with strictly more paired constraints | Common separate minimum / ties | Common paired minimum / ties |
| --- | --- | ---: | ---: | ---: |
| 6, 9 (baseline) | 11 / 9 / 4 | 0 | 14 / 8 | 14 / 8 |
| 5, 9 | 5 / 15 / 4 | **24** | **14 / 6** | **15 / 6** |
| 7, 9 | 15 / 5 / 4 | 0 | 13 / 12 | 13 / 12 |
| 6, 8 | 11 / 7 / 6 | 0 | 14 / 8 | 14 / 8 |
| 6, 10 | 11 / 11 / 2 | 0 | 14 / 8 | 14 / 8 |

At (5,9), the menus with maximum 6 move together:
six labels now belong to the midpoint band. Paired strictly refines
separate in each of the 24 no-quote arms and the common case. Weak
no-quote base/max minima become 14→15; weak full list and all strong
no-quote fields become 12→13 (separate→paired under the same cut).
All 12 exact-D arms continue to select a unique four-menu portfolio.
No reverse implication fails. At (6,8), the weak-list and strong
no-quote local minimum increases from 12 to 13 under *both* policies,
while the common minimum stays 14. Equality within a cut is not
invariance between cuts.

The first unsupported clause at (5,9) arises at event 23: remove
A's minimum-2 singleton-multiplicity group and B's 6–9 band. In
rival mask 7,212,544 the only surviving menu is **[3,3,4,5]**.
The other 23 menus jointly satisfy every common separate clause but
fail this paired clause. In this case the cost changes too: every
one of the six common 14-menu separate optima becomes a distinct
15-menu paired optimum by adding [3,3,4,5]. The strict feasible-set
result and the optimum comparison are separate checks.

## Same portfolios, different report survival

A second analysis holds fixed either all 24 menus or the original
CP262 lex-first common 14-menu portfolio. The latter is not
reoptimized under the changed cuts. In the weak, exact-width,
no-quote full-list arm, the full universe has 24 reports robust to
all paired events at both (6,9) and (5,9), with identical membership.
On the unchanged 14-menu portfolio those 24 go to zero at (5,9):
a loss attributable to portfolio selection in this synthetic model.
Across its separate events, the fixed portfolio gains four formerly
nonrobust reports and loses 25 others (137→116), while the full
universe gains four and loses none. At (7,9) the full universe itself
loses all 24 paired-robust reports, so even an optimum that satisfies
every *avoidable* demand cannot restore that membership. These
counts concern positive first-payee ambiguity exposed to labeled
events, not counts of real market participants.

## Verification and limits

Both implementations agreed on 25 cut-by-mask-family cases and 50
exact solves including all ties. At most 40 branch-search nodes and
1,941 independently enumerated subsets were used in any solve.
The original CP263 certificates and CP261/CP262 optima replay
exactly. All per-event positive-row restoration and avoidance
memberships are retained by receipt. The 486 distinct literal
replays refiltered the outsider menu catalog in the three fixed
exact-width arms, under both preregistered portfolios. Sixteen
focused Python tests and eight Lean 4.19.0 declarations pass.
Lean establishes local support stability and single-point
loss/gain conditions, not the Python optima or the empirical
legitimacy of any band.

The strongest objection: four neighboring cuts probe this fixed
catalog and one grouping A, not arbitrary classification or market
conditions. A cardinality is not money, welfare, observed fragility,
or evidence for or against Land's historical claim.

Reproduce from the repository root with Python 3.11+ and Lean 4.19:

```sh
python3 studies/verify.py manifest
python3 studies/verify.py python --archive-shard latest
python3 studies/verify.py lean
```

[Config and source pins](../configs/price-band-edge-sensitivity.json) ·
[Reproducible archive](../studies/archives/competition-purpose-cp264-price-band-edge-sensitivity.zip) ·
[Next study](../prompts/264-next-research-step.md)
