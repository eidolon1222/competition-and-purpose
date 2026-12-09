# Competition and Purpose

**Can agents keep pursuing meaningful goals other than self-improvement and remain competitive?**

A student research project owned by [eidolon1222](https://github.com/eidolon1222). It investigates a precise competitive-selection claim in Nick Land's *Against Orthogonality* through conceptual analysis, elementary mathematics, Lean proofs, and reproducible experiments.

**Status: CP113 solves the voluntary-credit game exactly. No positive fee preserves both repeat add-on delivery and cash parity on the same supported pair.** The project includes the initial selection baseline and an exact finite-horizon allocation model. These show what follows from explicit assumptions. They do not establish that Land's philosophy is true or false, and they contain no empirical data about real firms, governments, or advanced AI systems.

[CP122's exact mixed-filing result](docs/delivery-finance-mixed-filing.md) finds that a payoff-irrelevant public bit can change the supported chance of no award while leaving average filings unchanged. The result is model support, not equilibrium selection.

[CP123 preregisters a same-strategy cash-parity and paid-purpose test](docs/delivery-finance-joint-paid-purpose-design.md). It fixes the terminal cash and actual paid-event definitions, keeps one policy across credit slices, and rules out combining marginally favorable but incompatible outcomes. No new grid results are reported.

[CP124 runs the same-policy test](docs/delivery-finance-joint-paid-purpose.md): mixing adds no qualifying case, and the one qualifying configuration (plus its role mirror) ties on expected cash while falling behind on every paid-purpose path. This holds only in the locked model.

[CP121's mixed-filing design](docs/delivery-finance-mixed-filing-design.md) preregisters how to distinguish public rotation from independent private mixing, even when both average one filing.

[CP120's tie sensitivity](docs/delivery-finance-tie-sensitivity.md) shows that most modeled placebo winner rotations survive strict filing, but work tie-breaking removes most average purpose/cash parity cases.

[CP119's exact signal comparison](docs/delivery-finance-public-signal-support.md) finds that a placebo cue can change who wins even at the same expected filing-count support. It does not predict which supported outcome occurs.

[CP118's literal public-signal ledger](docs/delivery-finance-public-signal-ledger.md) verifies that an honest notice and a placebo leave the same held transactions intact before comparing how vendors respond.

[CP117's preregistered public-signal control](docs/delivery-finance-public-signal.md) separates knowing whether credit is available from having a shared cue for coordinating entry.

[CP116's exact pure filing solve](docs/delivery-finance-disclosure-strategy.md) finds opposite entry effects from early credit disclosure and separates average parity from parity in the states where purpose is delivered.

[CP115's literal disclosure ledger](docs/delivery-finance-disclosure-ledger.md) verifies that changing when credit is revealed leaves a fixed award's later payments intact. It does not choose who applies.

[CP114's preregistered disclosure experiment](docs/delivery-finance-disclosure-protocol.md) separates telling vendors about credit before they file from revealing the same terms after award. Its original design fixes the scope of the CP116 solve.

[CP113's exact strategy comparison](docs/optional-delivery-advance-support.md) shows why refusing can keep a plan in play without sustaining the purpose it was meant to fund.

[CP112's held-path replay](docs/optional-delivery-advance-ledger.md) shows that the same buyer invoice can pay for base work without continuing a paid add-on when the seller refuses credit.

[CP111's voluntary credit protocol](docs/optional-delivery-advance-protocol.md) gives both sellers the same ex ante right to refuse the advance, without changing prices, work preferences, buyer offers or repayment terms.

[CP110’s exact fee intervals](docs/priced-delivery-advance-support.md) show that pure support survives positive fees in every matched row, but no pair keeps both purpose recurrence and cash parity there.

[CP109’s priced ledger](docs/priced-delivery-advance-ledger.md) verifies that the buyer pays the same invoice and only the borrower pays the fee.

[CP108's priced advance protocol](docs/priced-delivery-advance-protocol.md) keeps the buyer's invoice fixed and checks whether a charge paid from the borrower's own clearance changes the same-menu result.

## Start here

1. Read the [student guide](docs/student-guide.md) for a plain-language introduction.
2. Read the [research protocol](docs/research-protocol.md) for the claim, definitions, hypotheses, and limitations.
3. Inspect the [mathematical results](docs/mathematical-results.md) and [Lean proof package](formal/README.md).
4. Run the experiments below and compare their output with the equations.
5. Read the [archived research through CP107](studies/README.md), [research agenda](docs/research-agenda.md), [delivery advance design](docs/delivery-bridge-protocol.md), and [detailed next-task prompt](prompts/108-next-research-step.md).

The [verification record](docs/validation.md) distinguishes checks actually completed from future work. The [advisory workflow](docs/advisory-protocol.md) explains how each substantial addition receives an explanation, adversarial review, and continuation prompt.

The [dynamic renewal design](docs/dynamic-renewal-design.md) proposes a
two-vendor comparison in which settled cash can fund capability before
renewal. The [adversarial review](docs/dynamic-renewal-review.md) sets
conditions for the first implementation. The [CP088 forward ledger](studies/README.md#cp088-renewal-ledger)
checks declared paths, not optimal choices. The [CP089 preregistration](docs/renewal-evaluation-protocol.md)
fixes the first strategic comparison, now [executed in CP090](studies/README.md#cp090-strategic-renewal).
Recurring purpose and expected cash parity did not coexist on any
of the tested pure-plan supports. The [CP092 sensitivity](studies/README.md#cp092-renewal-cost)
finds jointly recurring delivery and cash parity when the pilot
cost rises, even with the opening menu held constant. The same
plans pay the purpose vendor less; the rival loses a profitable
deviation. The [CP093 design](docs/second-renewal-protocol.md) tests
whether that coexistence depends on a single order by holding opening
buyer reserves constant while making a second order available. [CP095](studies/README.md#cp095-slot-comparison) finds that both earlier qualifying settings lose cash parity with recurrence on pure support once the extra order gives the rival a better response. The earlier fixed plans themselves keep the same cash and recurrence. [CP096](docs/second-renewal-price-protocol.md) preregisters a separate price for the second order to test whether that change depends on its margin; it reports no new payoff. [CP097](studies/README.md#cp097-second-price-ledger) implements the receipt chronology on locked hand paths without changing delivery or first-slot timing. It does not solve the priced game. [CP098](studies/README.md#cp098-affine-price) then lets sellers reoptimize and finds qualifying pure pairs at second prices 1–3 but none at 4 or 5, given the committed-offer rule. That is not evidence of actual buyer demand or long-run survival. [CP099](docs/buyer-participation-protocol.md) preregisters an opt-out based on public capability and stipulated beliefs before the second vendor incurs delivery costs. It reports no new ledger or strategy result. [CP100](studies/README.md#cp100-buyer-participation) independently replays 24 literal paths, including a positive buyer forecast followed by base-only delivery at a loss. It does not compute strategy or measure buyer demand. [CP101](docs/buyer-strategy-execution.md) freezes the strategy test and its separate checks for eligibility, actual payments, and what vendors choose after hearing the buyer rule. [CP102](studies/README.md#cp102-capability-strata) completes it. No core cell qualified; at price 4 the rising belief restored only the old continuity-cell qualifiers. These are stipulated finite outcomes, not market evidence. [CP103](docs/matched-liquidity-record-protocol.md) freezes a 2×2 cash and record-accuracy comparison on the same recipe menu. [CP104](studies/README.md#cp104-matched-liquidity-and-record) executes it: both cash 5 and accurate reports are needed for qualification in this block, and fixed/falling still have no qualifying pair. Expanding the high-cash menu changes no support or qualifier masks here.
The [CP094 ledger](studies/README.md#cp094-second-renewal-ledger) verifies
the literal second-order paths. The two-order strategic comparison
has not run.

## What this project tests

We distinguish three questions:

- **Capability:** does an agent become better at solving tasks?
- **Purpose:** does an alternative goal continue to affect its choices, including costly tradeoffs?
- **Competition:** can agents making those choices remain viable against strategically capable rivals?

Selection for useful capabilities does not, by itself, identify an agent's ultimate purpose. The stronger question is whether competition makes other purposes behaviorally irrelevant.

## The first model

Let `p` be the share of an intelligence-prioritizing type and let `w_L`, `w_G` be positive, constant growth factors. Selection updates the share according to:

```text
p_next = p * w_L / (p * w_L + (1 - p) * w_G)
```

The alternative-purpose type has a recurring cost `c` and an assumed compensating benefit `b`:

```text
w_L = 1 + r
w_G = 1 + r - c + b
```

| Scenario | Assumption | Expected baseline behavior |
| --- | --- | --- |
| Land-favoring | `c > b` | The intelligence-prioritizing type gains share. |
| Neutral | `c = b` | Relative shares remain constant. |
| Purpose-favoring | `b > c` | The alternative-purpose type gains share. |

**The benefit is an input, not a discovery.** These three cases check the model and identify its boundary. They do not show that a real institution can generate the benefit. The investment extension below derives a resource cost from actual choices; cooperation and strategic interaction remain later milestones.

A separate repeated-game calculation illustrates when restraint can be sustained in an indefinitely repeated Prisoner's Dilemma. It does not establish that a real population will coordinate, that preferences change, or that all competitive pressures can be controlled.

## The exact investment model

The planner earns income, pays maintenance, and chooses research spending. A recurring goal requirement must be met in every round. All comparisons use the same physical rules and an exactly optimized resource reference. The model reports capability separately and retains executable witnesses for its Pareto endpoints.

For each recurring goal floor, it asks: **how many terminal resources can be retained while matching the reference capability?** The difference from the unrestricted optimum is the goal's resource opportunity cost.

The supplied grid contains 100 world/horizon/goal-floor combinations, including infeasible cases. In the eight-round case with one unit of goal spending per round, productive research gives a resource cost of 8. A fixed storage bottleneck permits a zero-cost tie by replacing discarded resources. Removing that storage limit restores the cost. These are finite allocation results, not competitive-survival claims.

See the [model specification](docs/investment-model.md), [results and interpretation](docs/updates/001-investment-frontier.md), and [example artifacts](examples/investment/). The [removable storage extension](docs/removable-storage-model.md) lets both policies buy more capacity. At a one-unit recurring floor, the tie disappears in 26 of 40 upgrade-offer cells and remains in 14. These are equal-opportunity finite comparisons, not fitness estimates.

The [proportional purpose extension](docs/proportional-purpose-model.md) separates a share of available cash from a share of new net income. At a 25% target in the same fixed-store control, the former has positive cost and the latter ties. A fixed floor matched to the cash rule’s first payment is infeasible at eight rounds. These are different model definitions of sustained purpose, not evidence that one reflects actual motivations.

In the [shared commitment game](docs/shared-commitment-model.md), all actors can use the same voluntary escrow. Being willing to contribute after an active contract is not the same as being willing or able to activate it. Thirty of the 776 design cells support both activation and mutual contribution, but all still admit no offer. Project cooperation alone does not distinguish the optional public-delivery motive.

In the [voluntary renewal model](docs/voluntary-renewal-model.md), delivery can be copied if renewal makes it materially worth doing. Both objectives can deliver in 48 of the 225 affordable matched settings, but both must in only nine. Identical receipts need not reveal motive.

The [noisy-evidence model](docs/noisy-reputation-model.md) calculates what a partner should infer from reports when each type takes a stipulated equilibrium action. Pure discretionary support includes no delivery in every case. A binding rule can induce both types to deliver but can also make the partner renew at a loss.

The [mixed reputation extension](docs/mixed-reputation-model.md) computes probability support without a rounded grid. Positive delivery is attainable in 78 of 135 discretionary settings rather than 34 under pure policies. The attainable values can be disconnected; neither probability ranges nor equilibria supply observed frequencies.

The [costly verification extension](docs/costly-verification-model.md) lets a partner pay for better evidence before delivery. A better report can make renewal more valuable without making the upgrade worthwhile under every supported behavior.

The [matched-verification extension](docs/updates/009-matched-verification.md)
compares upgrades at matched behavior, including the identical-report control.
The [eight reproducible companion archives](studies/README.md) extend the study
to funded verification, exact fee bands, joint outcomes, effort substitution,
matched payouts, explicit outside options, and funded joint-service contracts with delayed collection.

## Run it

Requirements: **Python 3.11 or newer**. The simulation and tests use the Python standard library; no API key, GPU, paid service, or Python package installation is required.

Run these commands from the project directory:

```bash
python -m unittest discover -s tests -v
python -m competition_purpose run --config configs/selection_baselines.json --output results/baseline
python -m competition_purpose sweep --config configs/selection_sweep.json --output results/sweep
python -m competition_purpose game --discount 1/2
python -m competition_purpose invest --config configs/investment_frontier.json --output results/investment
python -m competition_purpose storage --config configs/removable_storage.json --output results/storage
python -m competition_purpose purpose --config configs/proportional_purpose.json --output results/purpose
python -m competition_purpose commitment --config configs/shared_commitment.json --output results/commitment
python -m competition_purpose renewal --config configs/voluntary_renewal.json --output results/renewal
python -m competition_purpose reputation --config configs/noisy_reputation.json --output results/reputation
python -m competition_purpose mixing --config configs/noisy_reputation.json --output results/mixing
python -m competition_purpose verification --config configs/costly_verification.json --output results/verification
```

The experiments produce tabular results, metadata, and SVG figures. Open an SVG in a browser to inspect it. Generated files under `results/` are excluded from Git by default; the checked baseline results are kept under [`examples/`](examples/README.md).

For Lean, install the official [Lean toolchain manager](https://lean-lang.org/install/) and run:

```bash
cd formal
lake build
```

From the project root, `python formal/verify.py` also checks audit coverage and rejects theorem dependencies outside the documented standard axioms. The project pins its Lean version in `formal/lean-toolchain`. See [formal/README.md](formal/README.md) for the exact statements and their scope.

## Repository map

| Path | Purpose |
| --- | --- |
| `competition_purpose/` | Selection, repeated-game, exact investment models, and command-line interface. |
| `configs/` | Explicit, reviewable experimental assumptions. |
| `tests/` | Independent arithmetic and behavioral checks. |
| `formal/` | Lean sources, pinned toolchain, and build instructions. |
| `docs/` | Protocols, results, proofs, student guide, research agenda, advisory workflow, and validation. |
| `prompts/` | A detailed continuation task after every substantial research addition. |
| `bibliography/` | Primary sources and bibliographic metadata. |
| `examples/` | Reproducible snapshots of the selection and exact investment experiments. |
| `.github/` | Automated checks and research issue templates. |

## Research standards

- State assumptions before presenting a theorem or simulation result.
- Keep cognitive capability separate from competitive success.
- Give competing agents comparable action spaces and strategic competence.
- Distinguish goal preservation, goal expression, and population survival.
- Include cases favorable and unfavorable to the proposed mechanism.
- Treat finite simulations as finite observations, not proofs about infinite time.
- Report uncertainty, counterexamples, and unsuccessful experiments.
- Treat the source-to-model translation as an argument that needs independent review.

This foundation was developed with AI assistance. The owner should understand and review each claimed result before presenting it as their research. A completed build checks the formal statements; it does not certify the historical interpretation or empirical relevance.

## Sources and next contribution

The primary reading is Land's *Against Orthogonality* (2013), considered alongside the orthogonality and instrumental-convergence literature. See the [annotated bibliography](bibliography/README.md) for source links and limitations.

The next contribution tests how much the value of verification depends on comparing different underlying delivery behavior. Follow the [latest continuation prompt](prompts/README.md) for the next executable task.

See [CONTRIBUTING.md](CONTRIBUTING.md) before adding a claim or changing a model. No publication license has been selected for this initial research draft.
