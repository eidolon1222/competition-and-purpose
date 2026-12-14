# CP249: Two price quotes under a shared error budget

[Registration](../configs/paired-quote-error.json) ·
[Prior comparison](bounded-quote-error.md) ·
[Reproducible archive](../studies/archives/competition-purpose-cp249-paired-quote-error.zip) ·
[Continuation](../prompts/249-next-research-step.md)

## Result

Two quotes can guarantee more payment attribution than neither,
but **how the error bound applies matters**. With the strongest
ledger, A and D recover **37 more first payees, 37 more final paid
sets, and 37 more joint identities** when the *sum* of their
absolute errors is at most one. Giving each quote its own allowance
of one gives **no** additional guarantee. A and C give no extra
guarantee under either bound. With the shared budget, A and D
guarantee attribution on some rows without identifying the menu.

## What changes and what stays fixed

The 1,296 CP238/239/243 payment histories, menus, rules, six
known grants, priority orders and two required day-end summaries
are unchanged. Compare masks 3 (first two slot balances), 7
(first three slot balances), and 119 (first three slot balances and
attempt flags 2–4); keep CP248's no-quote and single-price arms.
The true named scheduled quote vectors are AC = (1,4), (1,3),
(2,4) and AD = (1,8), (1,9), (2,7) in binary, distinct-collision,
duplicate order. Neither a reported value nor its bound changes
a price paid. Evaluate all nonnegative integer records in each
arm. “Per quote” means each coordinate may differ by at most one
(both may err simultaneously); it is not probabilistic independence.
“Shared” means the sum of absolute coordinate errors is at most
one, so at most one coordinate can be one unit off.

Guarantee means the target is recovered at **every** permitted
signal for that physical row; possible means at **some** signal.
Candidate membership includes every held row that could have
produced both the ledger and the observed ordered price pair.
The report compares singleton rule, first payee, terminal paid
set and joint identities, plus candidate rule-set and full-class
parity and menu identity. Parity kept against fixed full and
same-ledger known-menu references; the separate same-quote exact
reference depends on the selected quote, and is not a common
target for comparing two different quote selections. Noisy
compatibility sets can overlap. No count is a real-world
frequency or a disjoint partition of physical rows.

| Ledger mask | No quote: guaranteed first / terminal / joint | AD shared: guaranteed first / terminal / joint | AD exact: first / terminal / joint |
| --- | ---: | ---: | ---: |
| 3 | 1,022 / 1,067 / 63 | 1,063 / 1,108 / 68 | 1,108 / 1,148 / 82 |
| 7 | 1,036 / 1,071 / 81 | 1,073 / 1,108 / 86 | 1,112 / 1,148 / 100 |
| 119 | 1,036 / 1,071 / 687 | 1,073 / 1,108 / 724 | 1,112 / 1,148 / 764 |

AD per-quote and AC shared or per-quote match the no-quote
guarantees by exact record membership on common targets.
Under the shared AD bound, fixed-full class gains are 4, 0,
and 0 at masks 3, 7 and 119, respectively; menu gains are
8, 0, and 0. No extra menu or full-class identification is
guaranteed at mask 119, even though first and terminal targets
improve there. Both noisy pair designs match their exact-pair
*possible* memberships in all scopes, meaning some value pair
works for each row, not that any one value pair works universally.
Their weaker guarantees are not concealed by these equal possible
counts. Relative to noisy D alone, both noisy pairs restore the
168 lost possible menu and full-class matches at mask 119.

## What the overlap explains

| Pair | Bound | Signals common to all three menus | Pairwise overlap counts: binary–distinct / binary–duplicate / distinct–duplicate |
| --- | --- | --- | ---: |
| AC | Per quote | (1,3), (1,4), (2,3), (2,4) | 6 / 6 / 4 |
| AC | Shared | (1,4) | 2 / 2 / 2 |
| AD | Per quote | (1,8), (2,8) | 6 / 4 / 2 |
| AD | Shared | None | 2 / 2 / 0 |

A signal consistent with all menus gives the no-quote candidate
set. AD shared removes that worst case but not every pairwise
overlap. The outer vectors (1,9) and (2,7) are three units apart
in total coordinate difference; two unit error budgets cannot
cover that full distance. Binary at (1,8) can still overlap each
outer vector, explaining why no universal signal does not imply
complete separation or guaranteed attribution.

**Worked local gain (mask 119).** With grant 7, the distinct
schedule and first-stop order BDAC pay B only. The ledger admits
eight histories without quotes, with A or B first. All five
allowed AD shared signals identify first B; two signals still
leave binary and distinct menus possible. At reported (1,8),
the duplicate true vector (2,7) needs two total units of error:
the shared bound excludes it, the per-quote bound admits it and
first payee becomes A or B again.

**Remaining ambiguity.** Binary skip BACD with grant 2 can
emit (1,7) under the shared bound, which admits a duplicate
A-first history. Under the dry grant, even when only two menus
fit an observation, first payee remains none and terminal set
empty. Duplicate grant-seven skip ABCD and BACD have the same
true quotes and terminal set AB, so first payee remains
ambiguous even in exact and shared-bound reports.

## Verification and limits

Independent literal replay matched all 1,296 physical ledgers and
**151,632 reporting cases across 198 scopes**. All 90 CP248
controls match profile digests, membership bitsets, and
per-signal counts. Sixteen focused Python tests and eight Lean
4.19 checks passed. Lean proves shared compatibility implies
per-coordinate compatibility, overlap and separation facts for
the three scheduled menus, and the corresponding class nesting,
not the grid counts.

The strongest objection is that the shared error guarantee is
given to the observer, not estimated or enforced in a real
recording system. The contrast is evidence about assumptions in
this finite synthetic model, not measurement accuracy, real
costs, causal intent or organizations. No empirical source,
strategic mechanism, or new interpretation of Land is added.
