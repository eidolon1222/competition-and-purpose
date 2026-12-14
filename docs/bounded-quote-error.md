# CP248: Does attribution survive a one-unit quote error?

[Registration](../configs/bounded-quote-error.json) ·
[Prior comparison](cross-field-disclosure.md) ·
[Reproducible archive](../studies/archives/competition-purpose-cp248-bounded-quote-error.zip) ·
[Continuation](../prompts/248-next-research-step.md)

## Result

At all three ledger masks, allowing a one-unit error in either A's
or D's recorded scheduled quote leaves **exactly the same guaranteed
identities as seeing no quote**. Some values still help. With mask
119, each noisy quote can recover as many as 76 additional known
first payees and 77 additional terminal paid sets in the following
sense: for each of those records, at least one of its permitted
values recovers the target. No extra record achieves that recovery
for every permitted value. This does not select one common
recorded value or assume how often a value occurs.

There is a simple structural reason. Among the three schedules,
A costs 1, 1 or 2 (all allow recorded 1 or 2); D costs 8, 9 or 7
(all allow recorded 8). At a value allowed by every schedule, the
quote removes no candidate. Every physical row can produce such
an uninformative report, while other values can exclude schedules.

## Bounded comparison

Hold all 1,296 CP238/239/243 payment histories, the six known grants,
three schedules, three rules, 24 priority orders and the same
two day-end summaries. Compare ledger masks 3 (first two slot
balances), 7 (first three slot balances), and 119 (first three
slot balances and attempt flags 2–4). Arms: no quote; A or D
recorded at radius zero or one. A true scheduled price p can be
recorded as any nonnegative integer z within the radius of p.
A candidate is an unchanged physical row agreeing with the
ledger and whose quote could have produced z. The observer knows
the selected field and bound. No price paid, payment rule,
ledger field, true quote or priority order changes.

A target is **guaranteed** on a row if it is identified at every
allowed recorded value for that row; it is **possible** if
identified at any of them. The identified value, when it exists,
is the true one because the focal row is never excluded.
Rule-set and compatible-class parity instead compare entire
sets to three references: fixed full ledger/known menu,
same ledger/known menu, and the same ledger/quote without
error. The last reference varies with the chosen quote and
should not be compared between quote arms as a fixed benchmark.
Menu identity is tracked separately. The complete result stores
scope-level guaranteed and possible row membership and exact
candidate-profile digests. Counts below are records, not signal
events, probabilities or frequencies.

| Ledger mask | No quote: first / terminal | Either exact quote: first / terminal | Either noisy quote: guaranteed first / terminal | Either noisy quote: possible first / terminal |
| --- | ---: | ---: | ---: | ---: |
| 3 | 1,022 / 1,067 | 1,108 / 1,148 | 1,022 / 1,067 | 1,108 / 1,148 |
| 7 | 1,036 / 1,071 | 1,112 / 1,148 | 1,036 / 1,071 | 1,112 / 1,148 |
| 119 | 1,036 / 1,071 | 1,112 / 1,148 | 1,036 / 1,071 | 1,112 / 1,148 |

At mask 119 the full-report rule singleton count stays 892 and
candidate rule-set parity stays 1,296 even without quotes.
Joint identity (rule, first and terminal) is guaranteed for 687
and possible for 764 under each noisy quote. A and D differ for
compatible classes: exact A reaches 726 and exact D reaches
1,296 fixed-full class matches. Under error they guarantee only
464 each. A still makes 726 possible, while D makes 1,128 possible,
losing 168 even on the existential comparison. Thus D can still
be useful at some values without guaranteeing menu recovery,
and “possible attribution” is weaker than “possible full class”.

## Worked controls

**Two-unit grant, binary schedule, skip BACD.** First payee B
actually receives both units. With ledger 119, if A's true
quote of 1 is recorded as 0, the candidate set has 12 rows, all
with first B. If it is recorded as 1 or 2, the 24 compatible rows
include a duplicate schedule where A gets both units. The noisy
field did not change who actually received the money.

The same B-first row's true D quote is 8. Recorded 7 admits
18 rows across binary and duplicate menus (A or B first);
recorded 9 admits 12 rows across binary and distinct-collision
menus (B first). Both sets contain the focal row and neither
contains the other. Recorded 8 admits all 24 as without a quote.
This is an overlapping family of candidate sets over physical
rows, not a disjoint partition.

**Dry and same-menu controls.** In the dry grant, neither an
ambiguous quote nor hiding the menu creates a payment: first
payee remains none and terminal set remains empty. In duplicate
grant-seven skip ABCD versus BACD, both claims A and B cost
2 and the same final set AB is paid. The first-payee ambiguity
was already present under exact quotes and survives all allowed
signals. In fact no noisy quote changes which rows from the
focal row's own menu are compatible; any expansion from the
exact-quote set is cross-menu.

## Verification and limits

Independent literal replay matched all **1,296 physical rows**
and **34,992 physical-row/mask/arm/signal cases** in 90 scopes.
All 54 no-quote or radius-zero exact membership endpoints match
the pinned CP247 oracle and public-stage count vectors. Sixteen
focused Python tests and eight Lean 4.19 checks passed.
Lean proves elementary interval rules, containment of exact
compatibility, no improvement in worst-case singleton identity
when all candidates can emit a common signal, and finite quote
overlap examples. It does not prove the computed grid counts.

The strongest objection is that the observer is granted a closed
catalog and a one-unit bound, but there is no evidence about
actual quote errors or which possible signal will occur. Neither
the error bound nor the extreme-value cases should be read as
calibrated. No probability, empirical inference, intentional
distortion, new interpretation of Land or strategic effect is
claimed.
