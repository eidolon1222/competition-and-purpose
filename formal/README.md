# Formal proofs

**Status: compiled and axiom-audited with Lean 4.19.0 on 6 December 2026.**

This directory contains 90 theorem declarations: 16 for the initial
baseline, seven conditional investment-accounting results, eight for
the optional storage upgrade, five for proportional goal spending, seven
for the escrow commitment project, seven for observable partner renewal,
eight for noisy renewal, seven for mixed renewal, nine for objective
identification, six for costly verification choice, and ten for identification
with an unknown stable cost. All thirteen source modules compiled
successfully. The recorded
evidence is in [`verification/report.json`](verification/report.json),
[`verification/build.txt`](verification/build.txt), and
[`verification/axioms.txt`](verification/axioms.txt).

The verified statements concern arithmetic and behavior inside explicit models.
They do **not** prove or refute Land's philosophy, establish realistic parameter
values, or show that meaningful alternative purposes survive unrestricted
competition.

## Reproduce the verification

Install Lean using the [official instructions](https://lean-lang.org/install/).
The `lean-toolchain` file pins the required release. There are no Mathlib or other
external Lean package dependencies.

From the repository root:

```bash
python formal/verify.py
```

Alternatively, run the underlying commands from this directory:

```bash
lake build --wfail
lake env lean ProofAudit.lean
```

`verify.py` checks that every theorem declared in the project's source modules
appears in the compiled audit and that its axiom dependencies are restricted to
`propext`, `Classical.choice`, and `Quot.sound`. These are standard Lean logical
axioms. There are no project-specific axioms, unfinished proof placeholders, or
native-computation proof shortcuts in the verified declarations.

The script is tailored to this small package's declaration conventions. It is
not a general Lean parser or an independent implementation of Lean's kernel.
The source hashes in the record identify the exact files checked locally.

To refresh the local evidence after a deliberate source change:

```bash
python formal/verify.py --record
```

## What is formalized?

| Module | Results | Limits |
|---|---|---|
| `Selection.lean` | Closed-form population weights; positivity; weak and strict growth comparisons; neutral relative weights; one-step share comparison; cost-benefit boundary. | Natural-number weights and multipliers, plus integer cost-benefit algebra. No formal proof of a real-valued limit. |
| `Behavior.lean` | Identical policies imply identical trajectories and common fitness scores; distinct goal labels can produce the same observations. | Deterministic environment. Goal labels do not establish consequential preferences. |
| `RepeatedGame.lean` | Strict one-shot dominance for the selected payoff table; superiority of mutual coordination; the exact cleared-denominator discount threshold. | Does not formalize an infinite extensive-form game or subgame perfection. |
| `Investment.lean` | Resource conservation; one-step feasibility/resource dominance; exact uncapped pathwise goal cost; the recurrent-floor lower bound; a storage-surplus identity. | Income and maintenance/research schedules are supplied. Does not verify the Python optimizer, Pareto-frontier computation, full capability model, or a strategic interaction. |

| `StorageUpgrade.lean` | Delayed activation, purchase-round accounting at the old cap, fixed-schedule affordability and resource monotonicity, constant-surplus accumulation, and isolated break-even and tie conditions. | No verification of the Python transition, dynamic program, choice of purchase date, strategic response, or competitive survival. |

| `ProportionalGoal.lean` | Exact natural-number ceiling/complementary-floor budget accounting; one-step dominance and finite exact-floor replay for available-budget and net-flow denominators. | Supplied common capability-dependent income, maintenance, research and purchase schedules; no refinement to Python, optimization certificate, or strategic outcome. |

| `ContractCommitment.lean` | Cleared project incentives, strict and tied contribution thresholds, both-party funding guards, specified entry and lone-offer cash comparisons, financially separate delivery. | Fixed stipulated payoffs and expected losses; no computation or proof of the full game’s equilibria. |

| `PartnerRenewal.lean` | Type-blind partner sign/tie tests, focal delivery thresholds, identical public histories under both objectives, equal-receipt and liquidity controls. | Supplied return schedules and common menus; no proof of solver equivalence, estimation, or inference about latent motives. |

| `NoisyRenewal.lean` | Positive signal masses, receiver posterior threshold, fixed-rule actor thresholds, directional separation and pooling comparisons. | Interior noise, type-blind rules, common material reward, supplied mass and utility assumptions. No proof of the complete Bayesian game or Python enumeration. |

| `MixedRenewal.lean` | Closed local response modes, cutoff comparisons, actor ordering, denominator-cleared payoff algebra, and two explicit response witnesses. | Supplied probability scales and masses; no proof of the complete mixed solver, equilibrium selection, or observed frequencies. |

| `Identification.lean` | Inverse feasible-choice bounds, ties, known-observation intersections, the persistent-hypothesis quantifier implication, and a restricted A/B counterexample to its converse. | Integer-scaled values and supplied observation models; no rational/real interval bridge, Python refinement, or empirical inference of motives. |

| `VerificationChoice.lean` | Attained continuation-gap bounds, exact tie-support comparisons, possible and robust choice tests, and upfront purchase feasibility. | Supplied independently combinable supports; no proof of support topology, continuation selection, or Python solver correctness. |

| `RobustIdentification.lean` | Joint common-cost inversion, finite-bound projections, universal integer shift invariance, shared/varying cost comparisons, strict supplied-probe cutoffs, equivalent worlds, a singleton, and nonnegative-return censoring. | Common-scale integer quantities and a fully funded cost band; no rational/real density or normalization bridge, infinite-endpoint implementation, Python refinement, or empirical inference. |

The handwritten proofs, the bridge to rational growth factors, and the precise
interpretation of these statements are in
[`docs/mathematical-results.md`](../docs/mathematical-results.md).

## How to read one proof

`population initial multiplier rounds` means repeated multiplication. The theorem
`population_closed_form` states that the answer is always
`initial * multiplier ^ rounds`. Its induction proof checks the first round and
then shows that one more multiplication preserves the formula.

`faster_growth_improves_relative_weight` proves that a higher constant growth
factor improves relative weight after every positive finite number of rounds.
It compares cross-products rather than using natural-number division. This
avoids silently rounding fractions.

The model starts with growth factors already supplied. No theorem establishes
that intelligence as a terminal objective causes the larger growth factor.
Establishing or challenging that relationship is a later research milestone.

## Investment extension: exact theorem boundary

The protocol is in [`docs/investment-model.md`](../docs/investment-model.md).
The seven new theorem declarations implement four related propositions:

| Proposition | Lean declaration | Exact statement and assumptions |
|---|---|---|
| F1: budget conservation | `investment_budget_conservation` | Given an affordable action, retained resources + discarded resources + expense + goal spending equals resources + income. `expense` is the combined maintenance and chosen research cost. Storage may be capped or uncapped. |
| F2: monotonicity | `investment_lower_goal_preserves_feasibility_and_resources` | With common income, research/maintenance expense, and storage rule, increasing initial resources and reducing goal spending preserves affordability and cannot reduce next resources. |
| F3a: exact pathwise cost | `uncapped_investment_exact_goal_cost` | For a feasible finite uncapped path, removing goal spending while keeping the income and expense schedules increases terminal resources by exactly cumulative goal spending. |
| F3b: validity of the comparison | `uncapped_zero_goal_schedule_feasible` | The zero-goal path used in F3a is itself affordable at every round. |
| F3c: cumulative minimum | `cumulative_goal_at_least_floor` | A floor `q` met each round implies at least `T*q` cumulative goal spending over `T` rounds. |
| F3d: pathwise lower bound | `uncapped_investment_goal_floor_cost` | Under F3a and the recurring floor, the zero-goal mimic retains at least `T*q` additional terminal resources. |
| F4: purpose from surplus | `investment_goal_from_surplus_changes_only_discarded` | If the budget pays the chosen expense and goal spending while still filling storage, both the goal and zero-goal paths retain the same full store; their discarded resources differ by exactly the goal spending. |

The one-step theorem F2 supports a handwritten induction justifying the solver's
use of `g=q` under the protocol's monotone dynamics. F3 formalizes a complete
finite pathwise induction for the **uncapped** case. The optimized-value bound
`V(0,kappa)-V(q,kappa) >= T*q` follows by applying that pathwise result to an
optimizing constrained path, but the existence of the optimum, correctness of
the dynamic program, and the general optimized-value theorem are not formalized
here.

The schedule abstraction is deliberate: shared research fixes the capability
path and therefore its income sequence. The Lean file assumes those common
sequences; it does not prove that the Python transition implements the capability
production function or its time-varying limits.

F4 identifies a zero-opportunity-cost use of otherwise discarded resources.
It does not establish survival despite a net competitive sacrifice or show
that the imposed storage bottleneck remains binding when expansion is allowed.


## Optional storage upgrade: exact theorem boundary

Let `expense` be common maintenance and research, `price` the optional
purchase payment, and `buy` the same Boolean schedule in both paths.
A feasible schedule pays before subtraction and buys only when inactive.

| Lean declaration | Exact statement and assumptions |
|---|---|
| `storage_purchase_activates_next_round` | A purchase while inactive leaves the current cap at `M` and makes the next cap `M + Δ`. |
| `storage_purchase_round_accounting` | A feasible purchase-round budget equals retained plus discarded resources plus expense, purchase price, and goal spending. The purchase-round discard uses the old cap. |
| `storage_lower_goal_weakly_increases_resources` | On a feasible fixed income/expense/purchase schedule, a lower goal path has weakly more retained resources at the given horizon. The two paths have the same purchase schedule and therefore the same clipping sequence. |
| `storage_goal_floor_mimic_feasible` | Any feasible fixed schedule meeting the goal floor can instead pay exactly the floor and remain affordable and one-time throughout. |
| `storage_purchase_round_price_gap` | For full store `M`, nonnegative surplus `d` after maintenance and the goal, and affordable price `P`, the purchase-round remainder is `min(M, M + d − P) = M − max(0, P − d)`. |
| `storage_constant_surplus_closed` | An initial store at most the cap, followed by `L` rounds of nonnegative constant surplus `d`, ends at `min(cap, initial + L*d)`. |
| `storage_fixed_purchase_strict_break_even` | With positive extra capacity and an affordable fixed purchase from a full store, final storage exceeds the old cap exactly when `L*d > max(0, P − d)`. |
| `storage_fixed_purchase_tie` | In the same comparison, final storage equals the old cap exactly when `L*d = max(0, P − d)`. |

The break-even theorems use an already-netted `d ≥ 0`, supplied extra
capacity, no further payments beyond those netted, and fixed purchase
timing. No-purchase storage is then the old cap throughout. They do not
apply to a goal greater than operating surplus, nor do they choose an
optimal purchase date, prove the optimizer, or connect resource/capability
outcomes to fitness or survival.


## Proportional goal: exact theorem boundary

Write `0 ≤ a ≤ b` and `0 < b`. Natural subtraction saturates at zero;
feasibility explicitly guarantees that maintenance and the optional
payments are covered before treating the leftover as available cash.

| Lean declaration | Exact statement and assumptions |
|---|---|
| `proportional_floor_partition` | For pre-action budget `A`, `ceil(a*A/b) + floor((b-a)*A/b) = A`, with the ceiling implemented by integer division of `a*A + (b-1)`. |
| `proportional_retained_exact` | The retained budget after paying exactly the goal floor is the complementary floor, not a second rounding approximation. |
| `proportional_retained_monotone` | Increasing `A` cannot reduce the retained budget after the minimum goal, even though its dollar floor may rise. |
| `proportional_floor_round_dominates` | With a common cap, paid maintenance and fixed optional costs, copying a feasible action from a smaller cash stock while paying the exact floor on a larger stock is affordable and cannot reduce next retained cash. Holds for available-budget and net-flow denominators and capped or uncapped storage. |
| `proportional_exact_floor_schedule` | A feasible above-floor goal trajectory can be replaced by exact floors at the new evolving states, with the same research and one-time purchase decisions and their activation dates. Affordability is preserved in each round and terminal retained cash cannot fall. |

The schedule comparison tracks fixed purchase status and clipping through
`storageUpgradeActive` and `storageUpgradeCap`. For uncapped storage the
comparison uses the uncapped rule; the no-upgrade scenario chooses an
empty purchase schedule. For a common physical case and fixed research
schedule, capability and its income path are held fixed as a modeling
assumption, not computed or proved here. The theorem does not verify the
Python implementation, dominance pruning, a choice of purchase date,
real-world spending obligations, or competitive survival.


## Escrow commitment project: exact theorem boundary

With a common positive scale `s`, the hit and false-positive probabilities
are represented by numerators `pNum` and `fNum` over `s`; the intrinsic
contribution and delivery values are also scaled. The algebra lets
these inputs be arbitrary integers. Its interpretation as expected cash
requires probabilities between zero and one and the risk-neutral model.
All entry budgets and fees are nonnegative naturals in the funding gate.

| Lean declaration | Exact statement and assumptions |
|---|---|
| `contract_contribution_gap` | The cleared focal gain from C rather than D is intrinsic contribution value plus `(pNum−fNum)*L` if escrow is active, minus `2*s` against C or `s` against D. No forfeiture differential when inactive; common sunk fees cancel. |
| `contract_strict_and_tied_contribution` | For either partner action, moving above the cleared threshold gives strict C, and equality makes C and D tie. |
| `contract_activation_covers_both_escrows` | Activation requires a menu and both offers with enough endowment for reservation, activation fee, and the full deposit. Therefore both offers are legal and fee plus deposit fits the cash remaining after reservation, before project income. |
| `contract_decline_blocks_activation` | A decline by either side blocks activation, regardless of funding. |
| `contract_mutual_project_cash_gain` | Specified active CC strictly beats inactive no-fee DD in cash exactly if scaled entry fees plus expected false-positive loss are below `2*s`. |
| `contract_lone_offer_no_cash_gain` | With the same inactive continuation and a nonnegative scaled reservation fee, a legal lone offer cannot increase cash. It loses cash strictly iff that fee is positive. |
| `contract_delivery_cash_and_utility` | Delivery reduces material cash by one; it raises objective utility iff intrinsic value exceeds one, and ties at one. This presumes separate affordable delivery with no financial or strategic feedback. |

The contribution comparisons concern deviations **after** offers and
activation have been determined. The cash comparisons of specified
continuations do not select a continuation or prove participation or
subgame perfection. Neither this model nor the transfer to Python is
verified by these statements. There is no mixed-strategy, welfare,
evolutionary or empirical claim.


## Partner renewal: exact theorem boundary

Compare additive cash and utility amounts expressed at a common positive
scale (for the experiment, four units suffice to clear the fractions).
The partner's decline payoff is zero. The focal delivery price is paid
even if renewal is declined, and liquid budget and price are compared
in the same units before renewal. The partner's continuation is not
allowed to depend on the objective label.

| Lean declaration | Exact statement and assumptions |
|---|---|
| `renewal_partner_response_sign` | Renewal is a best response for nonnegative partner surplus; decline is one for nonpositive surplus; both exactly at zero. |
| `renewal_delivery_gap` | Conditional on fixed responses after no delivery and delivery, the utility gap equals the difference between realized renewal receipts minus the price plus intrinsic delivery value. |
| `renewal_delivery_strict_and_tie` | Compare cost with the realized receipt gap plus intrinsic value: strict D below, tied at equality, strict N above, when both actions are feasible. |
| `renewal_profitable_delivery_shared_history` | With affordable delivery, strictly credible renewal only after D, and a realized D return above cost, both a material-only type and a type with nonnegative intrinsic value strictly deliver. Both public histories are D/R conditional on these assumptions. |
| `renewal_equal_receipts_delivery_cash_cost` | Equal realized renewal receipts leave delivery strictly worse in cash when its price is positive. This covers both unconditional-decline and equal-return unconditional-renewal controls. |
| `renewal_insufficient_liquidity_blocks_delivery` | A liquid budget short of the delivery price cannot cover it. The possible later return is outside this guard. |
| `renewal_quarter_and_one_ties` | In the conditional-renewal case at scale four and unit delivery price, a quarter-unit return ties the purpose type only (material strictly declines), and a one-unit return ties material only (purpose strictly delivers). |

These are local arithmetic and observation statements conditional on the
given model. They do not prove that the Python enumeration represents
all credible continuation policies or identify real preferences from
outputs. No empirical, population, or welfare conclusion follows.


## Noisy renewal: exact theorem boundary

Each signal's delivered/nondelivered masses share a denominator.
Signal-rate numerators `h,f` share positive scale `s`; the two signal
rates are interior when `0 < h,f < s`. Cash, cost and intrinsic value may
be separately cleared to a common utility scale; the expected-utility
comparison additionally multiplies by `s`. The receiver is evaluated
using the candidate policy's masses. The actor compares its actions
holding the receiver's response fixed.

| Lean declaration | Exact statement and assumptions |
|---|---|
| `noisy_interior_both_signal_masses_positive` | Nonnegative delivered and nondelivered masses with positive sum and interior rates yield positive total mass after both signals, including under either pure pool. |
| `noisy_receiver_bayes_sign` | A discretionary receiver can renew iff delivered mass is at least nondelivered mass, decline iff it is at most that mass, and both iff they are equal. Given positive signal mass these are the denominator-cleared posterior-half conditions. |
| `noisy_policy_switch_gap` | The cleared renewal-probability gap is `h-f` for + only, `f-h` for − only, and zero when both responses agree. |
| `noisy_actor_cleared_delivery_gap` | Multiply that renewal-probability gap by the common actor reward, subtract the cleared delivery price, and add the cleared intrinsic value. |
| `noisy_actor_strict_and_tied_delivery` | Delivery, tie, or no delivery follow from whether reward gain plus intrinsic value exceeds, equals, or falls below the cleared price. |
| `noisy_reverse_separation_impossible` | At positive scale, if a lower-value type can best-respond by delivery, a higher-value type strictly prefers delivery under the same fixed policy. |
| `noisy_delivery_pool_deviation` | Positive delivery-only mass at each signal gives posterior one; credibility forces renewal after both signals, and a type valuing delivery below cost strictly gains from choosing N against that fixed response. |
| `noisy_nondelivery_pool_no_deviation` | Positive nondelivery-only mass at each signal gives posterior zero; credibility forces declining after both, and a type valuing delivery below cost cannot gain from choosing D against that fixed response. |

Pooling implications assume the supplied masses are those of the
candidate pure action profile and both focal actions are feasible.
No posterior changes for a unilateral deviation. These results do
not establish full equilibrium completeness, availability or adoption
of commitment, solver correctness, or an empirical reputation effect.

## Mixed noisy renewal: exact theorem boundary

Probability coordinates and signal rates are integer numerators at positive
scales; these statements apply to exact rational values by clearing their
denominators. The receiver uses its delivered versus nondelivered signal mass
as the payoff sign; the actor compares D and N holding the receiver fixed.
Both actions are assumed feasible for the witness.

| Lean declaration | Exact statement and assumptions |
|---|---|
| `mixed_response_closed_modes` | On a positive probability scale, endpoint and interior local sign constraints are equivalent to the union of the two endpoint modes and the closed indifference mode. Tied endpoints may lie in more than one mode. |
| `mixed_cutoff_receiver_sign` | The delivered-minus-nondelivered mass at each signal equals the cleared prevalence-minus-cutoff comparison. Read the mass comparison as a posterior comparison only when the total mass is positive. |
| `mixed_cutoff_order` | With interior rates the cutoff denominators are positive; the positive signal has the lower cutoff when h>f, the higher cutoff when h<f, and the same cutoff when h=f. |
| `mixed_actor_order` | With a common payoff term and a positive scale for the 3/4 intrinsic-value wedge, M delivering with positive probability forces P to deliver surely; both cannot mix strictly. |
| `mixed_actor_gap_from_joint_mass` | Subtract fixed-policy expected payoffs using the signal/response masses and get the stated factored delivery gap, net of price and intrinsic value. |
| `mixed_actor_order_cleared` | Apply that actor order and exclusion of mutual strict mixing to the denominator-cleared mixed renewal payoffs. |
| `mixed_r4_two_witnesses` | At equal prior and h=3/4, f=1/4, r=4, both the mixed profile (1/2,1;1,1/2) and the all-zero profile pass all four local response checks. For the mixed profile, the posteriors are 9/10 and 1/2 by signal counts; M ties and P strictly prefers delivery. |

Only the local algebra and the two witnesses are kernel checked. This does
not verify the Python solver or its coverage of full support blocks, and does
not prove equilibrium selection, stability under evolution, or observed
frequencies.

## Objective identification: exact theorem boundary

`Identification.lean` inverts optimal choices in a supplied two-action model.
Its observation record contains liquid budget, upfront delivery cost, the two
material payoffs, and the observed action. Utility is `materialD + value` for
D and `materialN` for N. N is always feasible; D is feasible exactly when the
liquid budget covers the cost before any later receipt. Compatibility requires
`value >= 0`, a feasible observed choice, and weak optimality against every
feasible alternative. The material difference is
`delta = materialD - materialN`.

| Lean declaration | Exact statement and assumptions |
|---|---|
| `identification_choice_bounds` | For arbitrary integer inputs, D is compatible exactly when the value is nonnegative, D is funded, and `value >= -delta`. N is compatible exactly when the value is nonnegative and, if D is funded, `value <= -delta`. Equality is retained. |
| `identification_strict_and_tied_boundary` | In a funded menu, D strictly beats N iff `value > -delta`; N strictly beats D iff `value < -delta`; both observed choices are compatible iff `value = -delta >= 0`. |
| `identification_unaffordable_menu` | If the upfront cost exceeds liquid cash, observed N is compatible with every nonnegative integer value, independently of the counterfactual payoff; observed D is incompatible. |
| `identification_known_constraints` | A fully specified list of observations is compatible with a common value exactly when that value is nonnegative and satisfies every feasible action bound. The empty list retains the nonnegative domain. |
| `identification_known_intersection` | Appending known observations intersects their compatibility sets. Repeating the same dataset leaves its set unchanged. |
| `identification_persistent_implies_independent` | For any hypothesis, context, and value types and any compatibility predicate, `(exists h, forall c, compatible h c value)` implies `(forall c, exists h, compatible h c value)`. No converse is assumed. |
| `identification_example_hypotheses_credible` | Both explicit A/B renewal policies are credible after both possible actor actions in both example contexts and match the observed partner renewal after the observed actor action. |
| `identification_example_sets` | In the explicit scale-four example, a single persistent A or B admits exactly integer values in `[1,2] union [4,5]`; choosing A or B separately in each context admits exactly `[1,5]`. |
| `identification_example_gap` | Scaled values 2 and 4 admit a persistent A or B, while their integer midpoint 3 does not. Value 3 admits context-specific hypotheses. This witnesses strict inclusion and failure of the integer interval property. |

The example's Boolean encodings are documented in the source: `false` names
hypothesis A and the first context, while `true` names B and the second context.
A declines an indifferent partner's N continuation and renews its D
continuation; B reverses these tie conventions. Strictly favorable renewal
overrides either convention. The two observed histories are D/R and N/R. At
scale four, budgets and costs are 4, actor renewal returns are `(3,3)` in the
first context and `(1,3)` in the second, and partner surpluses are `(0,4)` and
`(4,0)`. The example's material payoffs are computed with the existing
`deliveryCash` definition, rather than inserted as unrelated inequalities.

The restriction to these **two** tie conventions is substantive. Persistence
alone does not force a disconnected set. If all four combinations of the two
tie decisions are admitted, the additional policy that declines both tied
continuations is credible here and has the full scaled interval `[1,5]`.
The all-four-conventions sensitivity is checked separately by the computational
study; its full quantification is not a theorem in this module.

All arithmetic declarations quantify over arbitrary **integers** in a supplied
common utility scale. They are not a finite numerical grid search. Nevertheless,
the integer model at scale four does not cover every real preference: the
translation of `[1,2] union [4,5]` to the real intervals
`[1/4,1/2] union [1,5/4]`, and of `[1,5]` to `[1/4,5/4]`, uses the separate
handwritten affine-inequality argument. A rational/real normalization bridge,
real convexity, correctness of the Python interval operations, complete
enumeration of credible policies, full equilibrium solution, and inference of
empirical motives remain outside the checked scope. The formal predicates
condition on a supplied observation model; they do not establish that its
payoffs, feasible menu, or hypothesis class are empirically correct.

## Costly verification choice: exact theorem boundary

Prices, liquid budget and continuation cash are cleared to common units.
The input supports are assumed to describe independently combinable basic
and confirming continuation cash. Bounds below require attained endpoints;
the underlying supports may be disconnected.

| Lean declaration | Exact statement and assumptions |
|---|---|
| `verification_positive_fee_pool_obstruction` | If both supports contain zero, comparing that pair gives a strictly negative purchase gap at positive fee, excluding strict all-pair purchase. |
| `verification_gap_attained_bounds` | Attained extrema of the independent gap are confirming low minus fee minus basic high, and confirming high minus fee minus basic low. The result does not fill any interior holes. |
| `verification_endpoint_choice_tests` | With attained gap bounds, strict robust buying/refusal and possible strict or weak buying/refusal follow from the corresponding strict or weak endpoint sign tests. |
| `verification_tie_support` | A tie exists exactly when some basic cash plus fee belongs to the confirming support; opposite endpoint signs alone do not establish this membership. |
| `verification_insufficient_budget_blocks_buy` | The fee must fit the upfront budget regardless of later payoff. Infeasibility is not a continuation payoff. |
| `verification_reference_selection_sensitive` | With basic cash zero and confirming cash witnesses zero and one half, the quarter-unit fee yields both signed gaps, −1/4 and +1/4. The favorable comparison can support purchase at budget 1/4 but cannot at budget zero. |

These statements take the support or specific witnesses as inputs. They
do not establish the topology of the payoff image, verify the Python solver,
select a continuation, or provide empirical evidence.

## Unknown stable cost: exact theorem boundary

`RobustIdentification.lean` uses a `RobustCostBand` with integer endpoints
`a,b`, a common integer budget `B`, and proofs of `0 < a <= b <= B`.
Admissible candidate worlds have `v >= 0` and `a <= c <= b`; the upfront
budget guard is also retained in their definition. Every candidate world
therefore has both actions available. All costs, returns, values, and budgets
share one supplied utility scale. A return observation has a natural-number
return and a Boolean action. The specified continuation gives D utility
`r-c+v` and N utility zero. Weak optimality retains both actions at equality
and does not impose a common actor tie-breaking convention.

| Lean declaration | Exact statement and assumptions |
|---|---|
| `robust_joint_inversion` | For any finite observation list, one admissible `(v,c)` is compatible exactly when every D observation satisfies `c-v <= r` and every N observation satisfies `r <= c-v`. A single common cost appears in all constraints. The empty list retains the admissible-world domain. |
| `robust_finite_projections` | For supplied finite threshold bounds `L,U`, the value projection is exactly `L <= U`, `v >= 0`, `a-U <= v <= b-L`; the cost projection is exactly `L <= U`, `a <= c <= b`, `L <= c`; the threshold projection is exactly `L <= theta <= U`, `theta <= b`. These are necessary and sufficient statements with integer witnesses, including contradictory bounds and ties. |
| `robust_shift_invariance` | If both `(v,c)` and `(v+h,c+h)` are admissible in the same funded band, their action utilities are equal for every integer return. Their complete weak-choice supports and compatibility with every finite observation list are equal. |
| `robust_shared_implies_varying` | A common admissible cost explaining a record supplies an admissible cost witness separately for every observation. |
| `robust_two_observation_models` | For N at `rN` and D at `rD`, both models give the outer value restrictions `v >= 0`, `a-rD <= v <= b-rN`. Shared cost additionally requires `rN <= rD`. Consequently, the two projections coincide for order-consistent pairs. |
| `robust_reversed_record` | At scale twenty, band `[5,20]`, budget 40, N at 6 and D at 4 admit no shared cost at any value. Varying costs admit exactly the integer value interval `[1,14]`. |
| `robust_strict_separation_bounds` | A supplied integer return guarantees strict N for value zero and strict D for value `p` at every cost in the band iff `r >= 0` and `b-p < r < a`. Such a probe requires `b-a < p`. No converse asserting the existence of an integer probe is included. |
| `robust_equivalent_worlds` | If `0 < p <= b-a`, the admissible worlds `(v,c)=(0,a)` and `(p,a+p)` have distinct costs, equal choice supports at every integer return, and equal compatibility with every finite record. Both use the same band and budget. |
| `robust_singleton_at_upper_cost` | N observed at the upper cost endpoint is compatible exactly with `v=0,c=b`, even when the prior cost interval has positive width. |
| `robust_nonnegative_return_support` | In any admissible world with `c-v < 0`, every nonnegative integer return gives strict D and excludes N. If `c-v=0`, the return-zero observation retains both actions. |

The projection theorem addresses a joint set with **finite** supplied bounds
`L <= c-v <= U`. It does not formalize extraction of dataset extrema or an
extended number system for missing lower or upper bounds. The separate
list-inversion theorem handles arbitrary finite records, including the empty
record. The reversed-record witness uses the protocol's scale-twenty data:
cost `[1/4,1]`, budget 2, N at `3/10`, and D at `1/5`; the displayed scaled
value bounds correspond to `[1/20,7/10]` in the handwritten interpretation.

These proofs quantify over arbitrary integers. An open window of positive
width need not contain an integer: at `a=b=p=1`, the width condition `b-a<p`
holds but the probe window is `(0,1)`. Thus the formal cutoff theorem proves
the exact test for a **supplied** probe and the necessary width inequality.
The rational/real existence argument uses order density and remains in the
handwritten analysis. No theorem here establishes a rational/real
normalization bridge, real-valued projection algorithm, or correctness of the
Python implementation.

The invariance theorem proves equality for every integer return and every
finite observation list. It does not formalize an adaptive experiment process,
infinite-history object, probability law for ties, noisy observations, or
empirical identification. Negative-threshold censoring is explicit because
the maintained intervention domain contains only nonnegative returns. The
known deterministic continuation, stable cost, cost bounds, and cost
measurement interpretation are maintained model assumptions.
