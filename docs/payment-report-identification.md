# CP234: Which payments can a cutoff report identify?

**Exact finite model, not an empirical reconstruction.** [CP233](arrears-order-identification.md)
showed how exchanging two equal-cost claims could change who was paid first
without changing aggregate balances. CP234 asks what happens with four known
obligations, including distinct amounts. It does not interpret actual
government priority or modify the competitive game.

## Design

Four named claims A, B, C and D remain eligible on both days until paid.
Each priority tries every unpaid claim in the same fixed order on both
days, skipping an unaffordable claim without blocking later ones. Cash
posts before attempts. Payments are indivisible and there's no other
ledger activity. The three amount menus are (2,2,4,7), (1,2,3,9), and
(1,2,4,8). Each totals 15. The four funding paths are (3,12), (7,8),
(15,0), and dry (0,0). All 24 priorities face identical opportunities within
a menu and funding path. The [frozen registration](../configs/payment-report-identification.json)
preceded evaluation and binds the prior report.

For each of 288 traces (2,294 prefix events), the report groups the orders
within their known menu and funding path by:
1. Terminal cumulative paid and closing unpaid stock.
2. Both days' end-of-day cumulative paid, unpaid stock and remaining cash.
3. Those same daily totals with cumulative paid amounts named by claimant.

Each class retains its priorities, possible first payees, possible day-one
paid sets, and actual successful sequences on both days. A separate flag
for each day says whether two sequences in the class pay the same set in
different orders. The empty set and null first payee are explicit, not
missing records. Class counts need not move monotonically when classes
split; candidate sets for an individual trace can only narrow.

## Results

| Cutoff report | Classes | Day-one set ambiguous | First payee ambiguous | Unique named first | No payment | Same-set order gap, day 1 / day 2 |
|---|---:|---:|---:|---:|---:|---:|
| Terminal totals | 12 | 3 | 9 | 0 | 3 | 8 / 4 |
| Daily totals | 14 | 3 | 10 | 1 | 3 | 9 / 6 |
| Daily named | 17 | 0 | 10 | 4 | 3 | 10 / 9 |

The table counts classes, not probabilities. Comparing the same underlying
priority/stratum instances instead, the ambiguous first-payee classes
contain 216, 210, and 178 instances respectively; all three treatments
explicitly recognize the same 72 dry instances. Some distinct priorities
produce the same successful sequences. None of the four binary-menu
funding strata splits under any treatment. This is a result for the frozen
cash paths, not a proof that daily aggregate information is always
redundant for binary amounts.

**Distinct amounts can still collide.** With A=1, B=2, C=3, D=9 and day-one
cash 3, priority ABCD pays A and B, while CABD pays C. Both snapshots report
3 paid, 12 outstanding and zero cash that day; day two pays everything
with the same extra 12 available. The named report separates the two sets.
The C-only class identifies C as first (8 priorities), whereas the AB
class still allows either A or B first (16 priorities). Across the other
menus, the duplicate menu with 3 pays A or B indistinguishably, and with
7 the sets AC and BC both pay 6 and leave 1. The distinct-collision menu's
7-cash day does not realize a collision: all three small claims fit.

**Unique amounts are not unique timing.** Amounts 1, 2, 4 and 8 have 16
different subset sums. With first-day cash 7, ABCD and CBAD both pay A,
B and C with the exact same named daily report, and both pay D on day two.
One pays A first and the other C first. A daily row fixes the people
paid, not their order of payment. In the full-first control, all 24
successful sequences produce the same daily named report. In the dry
control, there is no first successful payee, even though all four
unaffordable claims are tried twice.

## Evidence boundary and reproduction

Lean 4.19.0 checks the exact 16 binary subset sums, a distinct-amount
collision, and two pairs of concrete two-day payment witnesses. These 11
declarations do not prove the Python enumeration or any empirical claim.
The separate prefix scanner and pairwise grouping oracle matched all
events, cutoffs and classes; 17 focused Python tests checked the design
and accounting. The prior CP233 archive and report remain byte pinned.
No new empirical data was collected or refreshed. In actual records,
eligibility, amount completeness, timing, partial payments and cash posts
may all be unknown. A named daily report alone does not establish an
attempt, motive, priority rule, or behavioral response.

From the repository root, with the pinned Lean available:

```bash
ROOT="$PWD"
T="$(mktemp -d)"
unzip -q studies/archives/competition-purpose-cp234-payment-report-identification.zip -d "$T"
(cd "$T" && sha256sum -c SHA256SUMS && python -m unittest -v)
(cd "$T" && python review234.py "$ROOT" > /tmp/cp234-replay.json)
cmp "$T/REPORT-234.json" /tmp/cp234-replay.json
python studies/verify.py manifest
python studies/verify.py python --archive-shard latest
python studies/verify.py lean
```

[Archive](../studies/archives/competition-purpose-cp234-payment-report-identification.zip) ·
[Next test: minimal extra timing information](../prompts/234-next-research-step.md)
