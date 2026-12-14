# CP245: Hide the claim-price menu, keep the same payment reports

Hold the same 1,296 ledgers from [CP244](three-rule-disclosure-budgets.md).
When the menu is known, compare within each of 18 menu/grant strata
of 72 candidates. When it is hidden, compare all three price menus
within each of six known grants, 216 candidates per pool. Claims
A–D keep the same modeled labels across menus. The price schedule
is what changes across candidate histories. No grant, trace,
priority, attempted action or payment is changed by hiding the menu.

Every report retains two daily cutoffs. Total paid plus unpaid
equals 15 in all three menus, so that total does not select a
menu. A known grant is not pooled with another grant. Compare
exact groups after hiding the menu; conditioning back on each
menu restores all 108 registered CP244 partitions and identified
sets.

## What becomes ambiguous when the menu is hidden?

| Optional report fields | Rule IDs lost | First payee IDs lost | Terminal IDs lost | Joint IDs lost | Candidate rule sets unchanged |
|---|---:|---:|---:|---:|---:|
| None | 12 | 95 | 253 | 12 | 1,209 |
| B1–B3 | 11 | 76 | 77 | 19 | 1,213 |
| B1–B3+F4 | 6 | 76 | 77 | 47 | 1,290 |
| B1+B3+F2–F4 | 0 | 88 | 91 | 77 | 1,284 |
| B1–B3+F2–F4 | 0 | 76 | 77 | 77 | 1,296 |
| B1–B3 and all flags | 0 | 76 | 77 | 77 | 1,296 |

The unit is the same modeled trace before and after the menu is
withheld. Counts lost exclude instances already ambiguous within a
known menu. At the complete report those already ambiguous counts
are 404 rule, 184 first payee, 148 terminal and 532 joint. After
pooling, 892 still identify a unique rule; 1,036 identify the first
payee; 1,071 identify the terminal set; 687 identify all three.
All 1,296 exact candidate rule sets survive even though only 464
instances identify a menu and have the same complete compatibility
class. The full partition goes from 262 classes with menus known
to 190 with menus hidden. The six-field and seven-field results
agree exactly because F1 is always true.

## Worked case and held ambiguities

With a grant of 2, binary skip BACD pays B at price 2, while
duplicate-price skip ABCD pays A at price 2. Both spend 2,
show zero at each observed balance, and mark all four attempts
present. Even after pooling menus the visible report uniquely
identifies skip, but either payee remains possible. At grant 7,
binary first-stop BCDA pays B and C, while duplicate-price
first-stop ACBD pays A and C; both spend 6 and close with 1,
have balances [5,1,1], and flags [1,1,1,0]. Thus even the
terminal paid set can differ with the same rule and report.

At full disclosure 384 different-outcome **cross-menu** pairs
belong to the same execution rule; none cross execution rules.
Forty cross-menu pairs do cross rules but agree in physical
outcome. The 66 different-outcome cross-rule pairs **within** a
menu remain. An outcome is total paid, closing cash, terminal
names and first payee, not the attempt history. For the dry
grant, a complete report still identifies each rule and the
empty paid set, but never the actual menu. These are counts of
unordered compatible pairs and instances, not probabilities.

## Formal scope and verification

Lean checks that the fixed-opening settle grammar conserves paid
plus remaining cash, that these three menus each total 15, and
that known-menu equality amounts to matching both menu and visible
record. It checks the numeric mixed-menu witnesses, not the
population-level preservation of complete rule sets. Independent
literal Python replay matches 36 pooled reports and their exact
conditional controls. Nothing here establishes a rule-inference
guarantee under arbitrary price schedules, an empirical reporting
cost, a procurement welfare improvement or anyone’s intent.
[Archive](../studies/archives/competition-purpose-cp245-hidden-price-menu.zip) ·
[Next step](../prompts/245-next-research-step.md).
