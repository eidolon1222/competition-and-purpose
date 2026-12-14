# CP246: How much scheduled price disclosure restores attribution?

[Registration](../configs/partial-price-disclosure.json) ·
[Prior comparison](hidden-price-menu.md) ·
[Reproducible archive](../studies/archives/competition-purpose-cp246-partial-price-disclosure.zip) ·
[Continuation](../prompts/246-next-research-step.md)

## Result

Publishing **A's scheduled quote alone** restores every first-payee
and terminal-set singleton lost to hiding the menu at both registered
ledger masks: **76 first-payee and 77 terminal-set identities**, of
which **75 and 75** respectively are restored without identifying the
menu. With the fuller ledger (127), A alone also restores all 77 lost
joint identities. With the smaller ledger (71), A restores 41 of 47
lost joint identities; C, individually, restores the other six as
well as some A restores. **No individual target singleton
requires A and C together**, although the smaller ledger needs
both for a *single common disclosure* to recover all joint identities
if D is unavailable.

Identifying the whole menu here is stronger than restoring those
singleton targets. A+C recovers the same compatibility classes as all
prices, and strictly more than either A or C for 172 ledgers at mask
71 and 168 at mask 127. D alone is another exact solution, because its
three prices are distinct. B is constant and does not change any class.

## Held experiment

CP238/239/243's exact 1,296 records, from all 24 priority orders in
three quote menus and three rules under six known grants, are reused
without resettling any claim. CP245's mandatory end-of-day amounts
are always known. Ledger 71 adds the first three day-two slot closing
balances and the fourth attempt flag; ledger 127 adds those same
balances and all four attempt flags. Within each grant and ledger
mask, the analyst knows which non-adaptive disclosure set is in use;
all 16 subsets of named scheduled quotes are compared. A quote is
the price of the named claim whether or not attempted or paid. The
three menus are binary (1,2,4,8), distinct collision (1,2,3,9), and
duplicate (2,2,4,7). All share total 15. A splits duplicate from the
other two; C splits distinct collision from the other two. One
claim's quote matching a paid amount is not proof it was paid.

A *singleton identity* is shared by every still-compatible record;
joint means that rule, first payee and terminal set are all shared.
*Rule-set parity* means the candidate rule set is exactly as it was
with the menu known; *class parity* means the entire compatible
record class matches. Class parity here is equivalent to menu
identification, not a unique priority order or physical history.
A record can match the known-menu target while the target remains
ambiguous. Dry first payee means none, not missing.

| Ledger mask | Quotes | Rule | First | Terminal | Joint | Rule-set parity | Class parity |
| --- | --- | ---: | ---: | ---: | ---: | ---: | ---: |
| 71 | None or B | 386 | 1,036 | 1,071 | 265 | 1,290 | 464 |
| 71 | A | 386 | 1,112 | 1,148 | 306 | 1,290 | 722 |
| 71 | C | 392 | 1,073 | 1,108 | 290 | 1,296 | 866 |
| 71 | D or A+C or all | 392 | 1,112 | 1,148 | 312 | 1,296 | 1,296 |
| 127 | None or B | 892 | 1,036 | 1,071 | 687 | 1,296 | 464 |
| 127 | A | 892 | 1,112 | 1,148 | 764 | 1,296 | 726 |
| 127 | C | 892 | 1,073 | 1,108 | 724 | 1,296 | 866 |
| 127 | D or A+C or all | 892 | 1,112 | 1,148 | 764 | 1,296 | 1,296 |

The table counts records, not classes, independent events or predicted
frequencies. At full ledger with prices hidden, 190 grant-conditioned
classes become 212 with A, 240 with C and 262 with full scope.
At smaller ledger the corresponding counts are 179, 195, 221 and
237. Publishing A also narrows 36 joint candidate sets at mask 71
without identifying them. B's redundancy is exact even when combined
with other prices. The archive retains all per-budget ties; each
budget is at most that many quote fields.

| Ledger mask | Minimal common sets for rule | First and terminal | Joint | Rule-set parity | Class parity |
| --- | --- | --- | --- | --- | --- |
| 71 | C or D | A or D | A+C or D | C or D | A+C or D |
| 127 | None | A or D | A or D | None | A+C or D |

These are all inclusion-minimal common sets that recover the
attainable full-quote result at that same ledger mask. Even with
all quotes, full ledger leaves 404 rule, 184 first, 148 terminal and
532 joint records without a singleton; at mask 71 the corresponding
counts are 904, 184, 148 and 984. These residuals are conditional
on this observational family, not intrinsic unknowability.

## Worked controls

- With grant 2, binary skip BACD pays B two units, and duplicate
  skip ABCD pays A two units. Both close at zero, have zero cash
  after each of the first three slots and all attempt flags true.
  C costs 4 in both so does not split them. A is 1 versus 2:
  binary excludes duplicate while distinct collision BACD remains
  feasible and agrees B was first. This is payee recovery without
  menu recovery.
- With grant 7, binary first-stop BCDA and duplicate first-stop
  ACBD both pay 6, close with 1, show first-three cash (5,1,1)
  and flags (true,true,true,false), but pay BC versus AC.
  Again A distinguishes the pair, C does not.
- In the dry grant, binary skip ABCD still shares its report with a
  distinct-collision row after A, and with a duplicate row after C.
  A+C separates all menus, but no first-payee or terminal identity
  was gained: none was paid. This isolates class complementarity.
- In the duplicate menu with grant 7, even disclosing all quotes
  does not distinguish skip ABCD from skip BACD. The first
  two named claims both cost 2, so each spends 4 total and pays
  the same terminal set AB, but the first payee can be A or B.
  No named receipt or claim-specific timestamp is in the report.

## Verification and limits

A literal independent replay reconstructs all physical paths from the
pinned controls, including never-attempted positions. Exact zero
and full endpoints and all **192 partitions** agree. The report
stores each scope's labels, group catalog, masks, target membership
bitsets (LSB = local row 0), rule-set codes in skip/stop/stop2 bit
order, budgets, and witnesses. Sixteen focused Python tests cover
structure, key counts, and exclusions. Eight Lean 4.19 checks prove
elementary finite-menu statements: B is constant, D and (A,C) are
injective, A and C each have a collision, and corresponding
observation-pair equalities. Lean does not prove the recovery counts.

This is exact finite-model identification, not an equilibrium
result, empirical benchmark or evidence that purpose caused a
payment. The strongest objection is that the observer is granted
a closed candidate menu family, known funding, scope, and clock.
Under other menus, D or A+C need not identify the menu; A's
sufficiency is contingent on the held menus and observational
design. No data or source refresh and no extrapolation to costs,
actual observers, strategic behavior, or unobserved payment streams.
No new interpretation of Land is inferred.
