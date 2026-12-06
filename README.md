# Competition and Purpose

**Can agents keep pursuing meaningful goals other than self-improvement and remain competitive?**

A student research project owned by [eidolon1222](https://github.com/eidolon1222). It investigates a precise competitive-selection claim in Nick Land's *Against Orthogonality* through conceptual analysis, elementary mathematics, Lean proofs, and reproducible experiments.

**Status: initial research baseline.** The current models show what follows from explicit assumptions. They do not establish that Land's philosophy is true or false, and they contain no empirical data about real firms, governments, or advanced AI systems.

## Start here

1. Read the [student guide](docs/student-guide.md) for a plain-language introduction.
2. Read the [research protocol](docs/research-protocol.md) for the claim, definitions, hypotheses, and limitations.
3. Inspect the [mathematical results](docs/mathematical-results.md) and [Lean proof package](formal/README.md).
4. Run the experiments below and compare their output with the equations.
5. Follow the [roadmap](docs/roadmap.md) to move beyond the baseline.

The [verification record](docs/validation.md) distinguishes checks actually completed from future work.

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

**The benefit is an input, not a discovery.** These three cases check the model and identify its boundary. They do not show that a real institution can generate the benefit. The next research milestone is to derive benefits and costs from a strategic interaction in which both agent types can optimize, cooperate, and respond.

A separate repeated-game calculation illustrates when restraint can be sustained in an indefinitely repeated Prisoner's Dilemma. It does not establish that a real population will coordinate, that preferences change, or that all competitive pressures can be controlled.

## Run it

Requirements: **Python 3.11 or newer**. The simulation and tests use the Python standard library; no API key, GPU, paid service, or Python package installation is required.

Run these commands from the project directory:

```bash
python -m unittest discover -s tests -v
python -m competition_purpose run --config configs/selection_baselines.json --output results/baseline
python -m competition_purpose sweep --config configs/selection_sweep.json --output results/sweep
python -m competition_purpose game --discount 1/2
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
| `competition_purpose/` | Selection model, game calculation, and command-line interface. |
| `configs/` | Explicit, reviewable experimental assumptions. |
| `tests/` | Independent arithmetic and behavioral checks. |
| `formal/` | Lean sources, pinned toolchain, and build instructions. |
| `docs/` | Protocol, proofs, glossary, student guide, roadmap, and validation. |
| `bibliography/` | Primary sources and bibliographic metadata. |
| `examples/` | A reproducible snapshot of the initial experiments. |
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

The next substantive contribution is an endogenous cooperation model: can an alternative purpose create a credible commitment that remains useful after an intelligence optimizer is allowed to find its best response?

See [CONTRIBUTING.md](CONTRIBUTING.md) before adding a claim or changing a model. No publication license has been selected for this initial research draft.
