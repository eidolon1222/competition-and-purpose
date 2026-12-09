# CP114 preregistration: tell sellers about the advance before they file, or after the award?

**Design only.** This test holds the actual credit terms, award rule,
and work opportunity fixed. It changes what applicants know before
they pay to enter the renewal round. It does not estimate a causal
effect, solve the new game, or supply a new Lean theorem.

## Why separate disclosure from credit itself?

[CP113](optional-delivery-advance-support.md) let both vendors seal a
credit refusal in advance. Even though some refusal plans had better
private cash outcomes, none restored both repeat paid delivery and
cash parity at a positive fee. That fixed entry pool could not tell
us what happens when knowing about the advance changes who files.

Brune, Giné and Karlan's [Colombian experiment, §§2.4–2.5](https://www.nber.org/system/files/working_papers/w30634/w30634.pdf#page=8)
varied the initial marketing and separately switched some approved
standard-loan applicants to flexible terms at disbursement. Their
repayment deferral is not this delivery advance. Early and late
borrower pools can differ; a comparison conditioned on borrowers is
not itself a randomized timing effect. The reference motivates the
two stages, not the simulated rates or uptake. [QuickPay](https://doi.org/10.1111/jofi.12955)
studies accelerated approved payment, another distinct mechanism.

## Locked game and information

**One renewal application, not firm formation.** Both vendors have
already completed the pilot add-on, and share the same recorded pilot
outcome and eligibility. Treat that pilot as sunk; no decisions,
profit or new reports for the pilot are inferred. One buyer escrows
face 4 for one renewal. Both vendors start with `k` delivery cash and a
separate endowment of 3 for filing. The endowment is not spendable for
work or borrowable. It is still part of terminal cash. Filing costs
`e` irreversibly from it before the award; an unawarded entrant does
not get a refund. Abstention is always possible.

1. Before filing, draw common facility availability `z` with public
   prior `q = Pr(z=1)` and an independent fair A/B priority ticket.
   Hold the same weighted tapes in all arms. The buyer's fixed
   award rule uses only the entrant set and priority ticket. It
   cannot see or use credit status or purpose type. A sole applicant
   wins regardless of the ticket; if both file, the ticket chooses.
   The award is terminal: no reaward, extra order or change in face.
2. **No credit:** both know the facility is unavailable; do not reveal
   the unused latent `z`. **Early:** both learn `z` before simultaneous
   filing. **Late:** neither learns `z` before filing, but both know
   `q`. Only the winner then learns whether credit is available, before
   committing to work; credit terms and their possible availability
   are known in both timing arms before filing. No one sees the
   priority ticket when filing. When `q=0` or `1`, knowledge of
   availability is already the same; late is not literal unawareness.
3. At work the common options are decline, base, and add-on. Base
   costs 2; add-on costs 3. Either completed order pays the same
   face 4, once. Decline pays zero with no work cost and releases
   escrow. No lower-quality work is reassigned. The sole lender can
   fund *only* the winner's strictly positive delivery cash shortfall
   up to 1, only with `z=1`. Accepting the advance repays that
   principal plus fee `f` from the matched invoice before the seller
   receives the rest. No borrowing if self-funded, no fee if undrawn,
   no financing entry, borrower default, price choice or change in
   settlement time. The modeled guard is `face ≥ principal + f`;
   the full obligation is assumed collectible following delivery.
4. Goals differ only in additive weight `w` on a completed renewal
   add-on. Net own score is terminal cash plus `w × add-on`.
   Every seller can choose the same actions. If cash is used with
   no facility draw, terminal delivery cash is `k + 4 − cost`;
   if borrowing, it is `k + 4 − cost − f`. Add the remaining
   filing reserve (3 less any paid filing fee) for cash comparisons.
   Losing or abstaining leaves delivery cash unchanged.

## Finite scope for later execution

Use two cash levels `k ∈ {2,3}`, three priors `q ∈ {0,1/2,1}`,
three fees `f ∈ {0,1/2,1}`, four entry fees `e ∈ {1/2,3/2,9/4,3}`,
and five ordered roles `(0,0),(1,0),(3,0),(0,1),(0,3)`: **360
matched settings**, each with all three arms. Use exact rational
arithmetic and lexicographic setting order in the lock. The tape
is `(z,ticket)`, two possible states times two priority tickets.
Omit zero-weight tapes from optimization, but retain their labels
as inactive for controls. Nothing here assumes noisy scoring,
new pilot choices, spending out of the filing budget, or asymmetric
access. Those would be separate extensions.

Later, use backward evaluation of every available work action, then
enumerate all pure entry pairs. Early plans map the observed state
to a filing decision. Late and no-credit plans must each use a single
filing decision. Retain all weak best replies and all locally optimal
work actions. A work policy can depend on the winner identity and
own availability only. It cannot depend on the unused priority
ticket or on whether the other vendor filed; maintain coherent
actions on indistinguishable histories. Keep both supported and
empty cells. Do not select among equilibria from a difference in
support. Compare state-conditional supports as well as unconditional
weighted results; no mixed-equilibrium inference.

**Held control:** fix the entrant set and award ticket. Early and
late must have the same award and the same subsequent work menu,
payoffs, and local optimal action sets for the same `z`. An early
versus late paired result can therefore come only from entry or a
different admissible tie choice, not a change in financing terms.
Report support images and all ties; do not label a selection
difference as an effect. Across freely chosen entrant sets, classify
same award, different award, and no award separately; losing filing
costs remain in the denominator of all original vendors.

A purpose qualifier requires positive weighted paid recurrence and
weak expected terminal cash parity with the rival on the **same**
supported filing pair and coherent continuation. Also report cash
parity and recurrence separately in each financed/unfinanced
state so averages cannot masquerade as parity in the recurring
histories. M/M has no designated qualifier. No choice or work output
here is claimed as a new solved matrix.

## Hand controls to challenge the design

At `k=2, f=1/2`, base raises cash by 2. A funded add-on raises cash
by `1/2` and gives one new add-on. A weight-3 seller's funded score
gain from work is therefore `7/2` versus 2 for base; a weight-0
seller prefers base in both states.

- **Rational filing versus refusal to file:** at `q=1/2, e=9/4`, the
  weight-0 rival never files. The weight-3 vendor files early only
  in `z=1`, but files late because the average standalone score gain
  `11/4` exceeds `9/4`. Late filing can pay for admission to a
  case where the realized gain is only 2. At `z=1`, hold the same
  entrant and award: both timing arms perform the identical add-on.
  The funded winner's terminal cash is `13/4` versus 5 for
  abstention, so delivery is not cash parity in this witness.
- **Opposite participation contrast:** raise only `e` to 3. A weight-3
  seller files early when available (`7/2 > 3`) but does not file
  late from the known prior (`11/4 < 3`). Thus early information
  can increase or decrease participation relative to the prior,
  even without changing the later contract.
- **Losing costs and displacement:** at `e=1/2`, both vendors
  strictly prefer to file even when the other files, but exactly
  one loses and pays the fee regardless. With both held to file
  on a B-priority ticket, B takes the order; with only A filing on
  that same ticket, A takes it. Track this as a held change in
  the pool, not an asserted unique equilibrium displacement.
- **Boundary and negative controls:** `k=3` means no draws despite
  the signal; `q=0,1` makes early and late information equivalent.
  At `k=2,f=0,w=1,z=1`, base and funded add-on tie in own score,
  with different cash and recurrence. Retain both, not the one
  favorable to purpose. At `f=1/2,w=1`, receiving financing
  eligibility does not alone imply an add-on.

## Evidence and gate

Interpret the strongest result as a conditional, finite comparison.
Pilot quality is fixed, enforceability assumed, lenders do not
strategically price, and whole-firm survival is absent. This is not
a test of actual credit demand or proof for or against Land.
When implemented, Lean can check local cash conservation, strict
filing thresholds or information-invariance under fixed award and
state. It is not a proof of the Python solver or outside applicability.

Freeze this prose and its machine lock before enumerating other
cases. Independent replay must check the same design, record all
ties and losing costs, and retain negative results. Use no more
than four workers, at most 1.6 MB uncompressed in a new archive and
810 seconds per full cold gate. Stop on mismatched prior artifacts,
shadowed inputs, information leaks, omitted ties or baseline failures.
