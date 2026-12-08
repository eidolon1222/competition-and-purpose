# CP087 design: Can pilot cash fund capability before renewal?

**Status: prospective design, not an experiment.** Protocol identifier
`CP087-renewal-v1`. No game has been solved, no code or proof has been
executed for this design, and no effect is estimated. This narrows
[H1, H2 and H3](research-protocol.md#2-claim-ledger) to one finite
comparison following [CP086](../studies/README.md#cp086-gate-information).

[Land's *Against Orthogonality*, printed pp. 54–55][land], argues that
intelligence pursuing its own improvement will outcompete intelligence
pursuing other ends. This design interprets that as a question about
competition for a scarce renewal opportunity when present costs may
change future capability. Only the **pilot** payment can finance the
upgrade in this design: renewal payment is terminal and does not fund
a third period. It does not substitute a two-period supplier
game for a theory of intelligent agents or self-modification. The
[pinned synthesis][synthesis] is explicit that fixed-response copying,
successful verification, and favorable conditional payoffs do not
establish an advantage in competitive selection.

## One partner, two rival vendors, two production dates

There are two vendors, A and B, and one buyer. Both have the same
opening spendable cash `C0`, no debt, upgrade level 0, and a guaranteed
first pilot order. The buyer starts with 9 units of cash, enough to
cover two pilot payments of 2 and one renewal payment of at most 5.
The buyer cannot use money from vendors or change prices. Every
material and purpose vendor has the same feasible plans, prices,
signals, and access to investment. Only their objective differs.
Prices, deadlines, noise law, and the buyer's rule are public.
The buyer never sees a vendor's objective or true add-on directly,
apart from the information conveyed by the specified record.

| Stage | Cash and action | Information and constraint |
| --- | --- | --- |
| 0. Plans | Vendors simultaneously select their own finite plan. | Choices are sealed, not contracts or promises to the buyer. Within each modeled pairing, vendor payoff functions are common knowledge. |
| 1. Pilot production | Each spends 2 for base service. An optional binary public-benefit add-on costs `c1`; an optional verification check costs 1. Each completed pilot earns an invoice of 2, regardless of either optional action. | Costs are paid out of `C0` first. All allowed plans complete the pilot, with initial feasibility imposed identically on both types. |
| 2. Record and clearance | Draw a binary unaudited record, then replace it with true add-on status if the check was purchased. Each vendor's own report is available to its plan. Its invoice clears now in the early arm, or at stage 5 in the late arm. | Settlement switches only when the two pilot invoices become spendable. The underlying amount and guaranteed eventual payment are unchanged. |
| 3. Upgrade deadline | A vendor whose plan calls for it may pay 2 out of available cash, once, to set capability `k=1`. Otherwise `k=0`. | Both upgrades are evaluated before the buyer assigns renewal. At equality the investment is funded. The vendor does not know the rival's realized record or win status when the rule is applied. |
| 4. Renewal and production | Buyer offers its sole renewal slot to a positive-record vendor, preferring higher observed `k`. Equal ranks use a fair tie draw. If both records are negative, choose outside option. | Award incurs no immediate payment. The selected vendor may decline or deliver, but must fund base cost `2-k` and any enabled second add-on (cost 1) from existing cash; do not reoffer after refusal or inability. |
| 5. Final settlement | A vendor that completed renewal is paid `R`, independent of add-on. Both late pilot invoices, if any, clear now. | No further production, borrowing, salvage, deficit, or rolling debt. Keep pre-clearance cash separate from terminal cash. |

Buyer value is 3 per completed base, plus 2 per completed add-on,
including at the pilot. Its recorded net payoff subtracts only paid
prices. It follows the published renewal rule even if realized payoff
would have been larger under another allocation. This is a fixed-rule
vendor game, not a buyer equilibrium, endogenous pricing, or a claim
that private value equals social benefit.

### Record, feasible plans and cash

For vendor `i`, let `d1_i` be the delivered pilot add-on, 0 or 1.
Draw two independent noise flags, each 1 with probability 1/4,
and one independent fair tie ticket identifying A or B. At
`q=3/4`, invert `d1_i` for flag 1. At `q=1`, ignore the flag.
Use all eight tapes in both arms with the same weights. Paid
verification replaces the resulting unaudited bit with `d1_i`
**before** the vendor's upgrade rule is called. The buyer's
assignment function reads only the two resulting bits, verified
upgrade levels and tie ticket. It does not read audit purchases,
balances, sealed plans or objectives. Keep audit purchases and
the latent unaudited draw in the reproducibility ledger. At `q=1`, the paid
check remains feasible for the same price and produces no distinct
information. Do not remove it or rebate it in that control.

A pure plan is `(d1, verify, upgrade[0], upgrade[1], renewalMode)`,
where the first four fields are bits and the last is `decline`,
`base`, or `prefer-add-on`. There are at most 48 plans per vendor.
Include a plan only when `2 + c1*d1 + verify <= C0`. This is a common
feasible set; label all excluded opening plans explicitly. Apply
`upgrade[report]` at stage 3 only if investments are enabled and at
least 2 can be spent. Record separately disabled, not requested,
requested but unaffordable, and made. A requested but unfunded action
does not borrow, default, or signal an unwillingness to invest.
No richer state-contingent or mixed plan is represented by that
enumeration. In particular, vendors cannot change an upgrade plan
after learning a rival's result.

At renewal, a `decline` plan declines regardless of cash. For `base`
or `prefer-add-on`, inability to fund the base leaves the slot unused.
At equality, payment of the base cost is allowed. Under
`prefer-add-on`, deliver base and add-on if both are funded, and
deliver base alone otherwise. Distinguish elected base, unable to
fund base, unable to fund add-on, voluntary refusal, actual base
delivery and actual add-on. Do not count the same contract twice.
A vendor not offered a renewal is neither refused nor insolvent
on that account.

Track one invoice ID per earned payment, with due amount and one
clearance event. Each stage's simultaneous clearances are an atomic
batch: both early pilot invoices at stage 2, or both late pilot
invoices and any earned renewal at stage 5. A focal-only diagnostic
can split the pilot clearances across the two batches. Serialize
time, invoice kind (pilot before renewal), then vendor label for
audit, with no economic action between batch entries. For a role
swap, compare ledgers after relabeling and canonical re-sorting
within the batch. Unsettled invoices, unassigned opportunities and
buyer funds never appear in vendor spendable cash. Upgrades and
production are irreversible. Enumerate each chance tape, even when
its flags do not affect a report. Use the same ordered pair of
flags and tie ticket for all matched controls and forced copy replay.
Swapping vendor positions swaps their flags and inverts the
ticket. Identical realized behavior has identical invoices,
decisions and capabilities regardless of motive.

Each vendor optimizes expected terminal spendable cash `C5`.
For a purpose vendor, its action criterion is instead
`E[C5 + lambda*(d1+d2)]`, where `d2` is the actual second add-on;
`lambda` is a private utility weight, not a payment, transferable
benefit, or welfare measure. Report the two components separately.
Vendors do not get utility for booked, observed or promised add-ons.
This defines a finite pure-plan normal form, not a perfect Bayesian
or unrestricted dynamic game. A pure Nash comparison refers only
to those precommitted vendor plans under the buyer rule.

## Exact support and comparisons to register

Use the full Cartesian grid, with no pruning based on expected
performance. For the M/M profile, deduplicate identical `lambda`
slices but retain their mapping to the paired comparisons.

| Factor | Values |
| --- | --- |
| Opening cash `C0` for each vendor | 4, 5 |
| Pilot add-on cost `c1` | 1, 2 |
| Pilot invoice timing | Early (stage 2), late (stage 5) |
| Unaudited accuracy `q` | 3/4, 1 |
| Capability investment | On, off |
| Renewal price `R` | 3, 5 |
| Purpose weight `lambda` | 1, 3 |

This is 128 matched parameter cells before vendor profiles.
Use M/M and M/P and confirm the mirrored P/M exactly; M denotes
material, P denotes purpose. All pure ties are retained. For each
fixed rival plan, certify the maximum material payoff and replay
every relevant P best response as an M copy. The same behavior
under the same rival, public buyer rule and exact draws must give
the same outcomes in both runs. Separately enumerate mutually
optimal pure plans in each profile. Do not select among ties.
Retain empty pure supports with their reason and report scope;
do not infer lack of mixed equilibrium or treat an empty support
as zero outcomes. In comparisons across paired profiles, use a
common independently labeled role; for non-singletons report
ranges and whether they overlap, not arbitrary chosen equilibria.
Retain coupled recurrence/cash pairs instead of combining endpoints
across distinct policies. If identical trajectories are compressed,
preserve their exact mapping to the complete plan menu.
Observed rankings likewise do not identify the vendors' objectives.

**Predeclared comparisons and falsifiers:**

1. **Null: no material edge from purpose under a fixed rival.**
   The exact copy has the same material outcome and belongs to the
   material menu. A positive same-rival gap over the material
   optimum flags implementation error, an omitted plan or unequal
   opportunities, not a discovery. In the no-investment control
   both capability paths must remain flat, even if cash timing
   still changes delivery. Record separately outcomes on frozen
   plans and the support of newly optimized plans after a treatment
   shift. This is distinct from equality of
   different equilibrium profiles or a claim about preference
   learning.
2. **Candidate disadvantage:** A useful pilot add-on can lower
   liquid cash at the upgrade deadline and thereby reduce paid
   renewal service or terminal material payoff. For a mechanism
   diagnostic, find a matched noise/tie history where a higher
   add-on cost or late clearance removes an otherwise available
   upgrade and changes paid production; distinguish changes through
   the record, ordinal ranking, and operating cash. If no such
   history exists in the declared grid, report that. Also replay the
   fixed focal plan, fixed rival plan and exact same draws with
   only the focal pilot clearance changed, holding the
   rival's realized report, cash timing and capability fixed at the
   late baseline. This is a path diagnostic within the shared buyer
   rule, not a separately optimized or symmetric treatment cell.
   Contrast that path with the same focal timing switch under
   disabled upgrades for **both** vendors, and keep the case-level
   rank and operating-cash channels separate. If the
   matched control produces the same shift without an upgrade,
   do not attribute the entire shift to capability. Terms chosen
   after outcomes require a new protocol.
3. **Candidate persistence:** At least one mutually optimal M/P
   pure-plan pair lets P deliver both add-ons and complete renewal
   with positive probability on the **same realized path**, and
   has expected terminal cash at least the rival's in that same
   policy pair. Also report whether P has a positive minimum
   probability of that joint outcome across all supported pure
   pairs, and, for each frozen feasible M plan, its maximum
   probability across P's pure best responses to that M plan. If
   there is no witness and the pure support is nonempty, retire
   this finite pure-plan possibility claim. Do not generalize
   that finding to unrestricted strategies.
   A favorable witness may be a tie or depend on the buyer's rule.
   It would not defeat the fixed-rival copying bound or establish
   long-term survival. An empty pure support is indeterminate for
   this criterion and must be reported separately.

### Endpoints and a hand-check of the clock

Report award, funded/failed action, actual paid renewal, stage-3
cash, stage-4 cash, stage-5 cash, capability, paid renewal as
a short-horizon viability endpoint, joint repeated add-on and
paid renewal, true delivered service, buyer cash/value, and
costs borne by each vendor and the buyer. Also report supplier
net cash separately from intrinsic utility. A pilot completion
with no renewal is not indefinite survival. Terminal cash need
not rank suppliers as their upgrade capability or service does.

Example input only, not a solved game: start with cash 4 and choose
base and the cost-1 pilot add-on, without paid verification. Cash
after production is 1. A cleared pilot invoice adds 2 before the
upgrade deadline. The planned upgrade can then use 2, leaving
1 for base renewal at capability 1, **if** renewal is offered.
With late clearance cash at the upgrade deadline is still 1,
so the same planned upgrade is unavailable. Nothing in that
calculation says which plan is optimal or whether this buyer
makes an offer. In particular record positivity and rival rank
are separate conditions, as is settlement for a delivered renewal.

## Verification and evidence boundaries

An implementation should retain exact outcomes on every chance
state, event IDs, paid-cost ownership and decision reasons.
An independent reviewer must derive a literal event ledger before
relying on a solver, replay equivalence and swap tests, and audit
the game matrix, ties and counterexamples. Proposed Lean statements,
not proofs yet: no-spend-before-clearance; invoice ID collects at
most once; upgrade cannot be bought with an award; a funded copy's
material ledger is unchanged by relabeling; at most one renewal
award and one paid renewal; same-response payoff dominance in an
explicit supplied policy set. Do not call algebra alone a proof
that the solver or regime behaves correctly.

For empirical follow-up, require linked contracts, service and
add-on delivery, chosen evidence and verification, bid or award
date, invoice date, clearance date, cash/credit limits at the
deadline, investment, next opportunity and whether lack of service
was a refusal or a constraint. Separate cleared-cash shocks from
the award process and evidence quality; record buyer outside
options and rejected renewals. Keep the buyer rule as a sensitivity
today. The [Spanish arrears study][arrears] and [highway bidding
study][payment] motivate separating liquidity timing from nominal
revenue. Neither study identifies this model's prices, purpose
weights, verification error, renewal rule, or a causal selection
effect. There is no calibration or empirical observation added here.

[land]: https://endchan.org/.media/a65c7f6237d1b69dd98a0ec66e0179e5-applicationpdf.pdf#page=55
[synthesis]: https://github.com/eidolon1222/competition-and-purpose/blob/cdb880b1e2f4d18f061e9727c7d0dcd0578a3ac1/docs/research-synthesis.md
[arrears]: https://www.fmg.ac.uk/fre/publications/discussion-papers/government-arrears-and-corporate-policies-lessons-natural-experiment
[payment]: https://www.nber.org/papers/w33606
