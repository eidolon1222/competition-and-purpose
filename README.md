# Competition and Purpose

## Financing Rules and the Limits of Competitive-Selection Arguments

Can competitive pressure force a firm that pursues a costly goal out of business? In this tender model, a seller starts with 3 cash and waits twice. If a lender buys its kit before the next award, one feasible sale leaves it with 3 cash and a debt of 1. Repayment and upkeep leave 1. Financing only the winning order's ordinary inputs leaves zero on the matched sale. This breaks a bound used to prove eventual exit under the earlier contract. Whether optimizing rivals can force exit under the equipment contract remains open.

[Read the research brief](docs/research-brief.md) · [See the dated transfers and argument](docs/pre-award-equipment-credit.md) · [Compare the models](docs/model-comparison.md) · [Detailed research record](docs/current-results.md)

**Reproduce the headline calculation** from the repository root with Python 3.11 or newer. It runs offline using the standard library.

```sh
python -m studies.verify_pre_award_equipment --check studies/pre-award-equipment-results.json
```

A successful run prints `EQUIPMENT_RESULT` with 64 exact cases, 736 decision states and 29,359 counted calls. The command solves the experiment again and compares every cell and worked witness with the saved result. [Verification record](docs/validation.md#publication-verification) · [Citation](CITATION.cff) · [Version and release notes](docs/publication/release.md) · [Reuse terms](LICENSE)

## Reading the wider project

This student research project by [eidolon1222](https://github.com/eidolon1222) translates Nick Land's claim about competitive self-improvement into questions with specified competitors, financing rules and outcomes. The [student guide](docs/student-guide.md) introduces the terms. The [research protocol](docs/research-protocol.md) specifies how philosophical claims become testable propositions.

- [Studies and exact source revisions](studies/README.md) distinguish integrated results, later numbered work and the [historical synthesis through CP084](docs/research-synthesis.md).
- [Mathematical results](docs/mathematical-results.md), [Lean sources](formal/README.md) and the [literature comparison](docs/payment-linkage-and-literature.md#competition-financing-and-the-survival-question) document the arguments and their scope.
- The [research agenda](docs/research-agenda.md), [prompts](prompts/README.md) and [advisory workflow](docs/advisory-protocol.md) record open questions and ownership.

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

The resource stock is measured in units. The baseline rate `r`, recurring cost rate `c` and assumed benefit rate `b` use the same starting resource base. Their growth factor is dimensionless. Starting with 50 resource units and a factor of 1.05 gives $50 \times 1.05 = 52.5$ resource units.

```text
w_L = 1 + r
w_G = 1 + r - c + b
R_next = R × (1 + r - c + b)
```

For an interior initial share, the three cases are:

| Scenario | Assumption | Expected baseline behavior |
| --- | --- | --- |
| Land-favoring | `c > b` | The intelligence-prioritizing type gains share. |
| Neutral | `c = b` | Relative shares remain constant. |
| Purpose-favoring | `b > c` | The alternative-purpose type gains share. |

At an initial share of zero or one the share stays at that boundary, since this model has no entry.

**The benefit is an input, not a discovery.** These three cases check the model and identify its boundary. They do not show that a real institution can generate the benefit. The investment extension below derives a resource cost from model choices. The subsequent commitment and renewal models add strategic interaction without closing the dynamic selection loop.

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
## Parallel track: inferring purpose from behavior

[CP-ID01: objective identification](docs/analysis/objective-identification.md) asks which stable delivery values are compatible with observed choices. Exact interval calculations retain affordability, ties, unknown off-path responses, and a common institutional hypothesis. A designed incentive sequence narrows the possible value to `[7/10,4/5]`; a separate example shows why restricting unobserved institutions can create a misleadingly narrow set. The analysis is conditional on pure partner policies and known material consequences, with an explicit mixed-policy counterexample and no empirical motive or survival claim.

See the [figure and reproducible artifacts](examples/identification/), [recorded verification](docs/validation.md), and the [CP-ID01 continuation completed by CP-ID02](prompts/parallel-objective-identification-next.md). The primary track above retains its own next task.

[CP-ID02: separating a purpose from an unknown cost](docs/analysis/robust-objective-identification.md) retains the joint set of a stable delivery value and an unknown shared cost. Return interventions constrain their difference; shifting both by the same admissible amount preserves every utility comparison. The exact calculation distinguishes shared from context-specific costs, retains boundary ties, and compares another return probe with an independent cost reading of stated precision. See its [analysis protocol](docs/analysis/robust-objective-identification-protocol.md), [joint-set figure and reproducible artifacts](examples/robust-identification/), and [latest parallel continuation on affordability interventions](prompts/parallel-affordability-identification-next.md). These are conditional choice-identification results, with no empirical motive or competitive-survival conclusion.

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
python -m competition_purpose.identification_runner --config configs/objective_identification.json --output results/identification
python -m competition_purpose.robust_identification_runner --config configs/robust_objective_identification.json --output results/robust-identification
```

The experiments produce tabular results, metadata, and SVG figures. Open an SVG in a browser to inspect it. Generated files under `results/` are excluded from Git by default; the checked baseline results are kept under [`examples/`](examples/README.md).

The CP-ID02 runner requires an absent or empty output directory. Use a fresh path for each replay so obsolete shards cannot survive a changed configuration.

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

The [current claim map](docs/current-results.md#claim-and-evidence-map) records the model-specific exclusion and the remaining questions about financing, relative survival and real supplier outcomes. The [prompt index](prompts/README.md) tracks the next experiments.

See [CONTRIBUTING.md](CONTRIBUTING.md) before adding a claim or changing a model. The owner's original Python and Lean code, including proofs and tests, uses the [MIT License](LICENSES/MIT.txt). Original research prose and explanatory figures use [CC BY 4.0](LICENSES/CC-BY-4.0.txt). Datasets, frozen outputs, historical archives, quotations and external material have separate terms. [License scope](LICENSE) · [Source notices](THIRD_PARTY_NOTICES.md)
