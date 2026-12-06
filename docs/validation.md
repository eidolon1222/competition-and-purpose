# Initial verification record

**Date:** 6 December 2026. **Project version:** 0.1.0.

This record describes checks actually completed on the initial project. It does not report a GitHub Actions run or an empirical validation of the research hypothesis.

## Completed checks

| Check | Observed result | Evidence or reproduction command |
| --- | --- | --- |
| Python tests | All 22 tests passed. | `python -m unittest discover -s tests -v`; see [test sources](../tests/). |
| Baseline command | Completed all three configured 100-round cases. | `python -m competition_purpose run --config configs/selection_baselines.json --output results/baseline` |
| Parameter sweep | Completed 49 cases: 21 L-favoring, 7 ties, 21 G-favoring. | `python -m competition_purpose sweep --config configs/selection_sweep.json --output results/sweep` |
| Repeated-game calculation | Exact threshold 1/2; at 1/2 cooperation and one-shot deviation both have value 6. | `python -m competition_purpose game --discount 1/2` |
| Lean compilation | All 16 named theorem declarations compiled with Lean 4.19.0. | [Formal verification report](../formal/verification/report.json) and [build output](../formal/verification/build.txt). |
| Compiled axiom audit | No proof holes or dependencies outside the standard allowlist. | [Axiom output](../formal/verification/axioms.txt); `python formal/verify.py`. |
| Reproducible outputs | Automated tests reproduced artifact bytes under the same environment and inputs. | `tests/test_runner.py`; configuration and implementation hashes in the example summaries. |
| Plot readability | The selection SVG was rendered and visually inspected. | [Selection figure](../examples/baseline/selection.svg). |
| Documentation review | A separate review checked source-to-model qualifications and formalization scope. | [Protocol](research-protocol.md), [mathematical results](mathematical-results.md), and [formal README](../formal/README.md). |

The compiled theorem audit allows only `propext`, `Classical.choice`, and `Quot.sound` when required by Lean's standard foundations. Some theorems use none. There are no additional project-specific unproved axioms. This is different from claiming that every mathematical theorem is axiom-free.

## Observed baseline values

All cases begin with an L share of 0.5 and use a baseline growth increment of 0.1, a recurrent goal-cost parameter of 0.05, and 100 rounds.

| Case | Assumed benefit | L share after 100 rounds | G share after 100 rounds |
| --- | ---: | ---: | ---: |
| Reinvestment advantage | 0.00 | 0.9905477153472683 | 0.0094522846527317 |
| Equal net growth | 0.05 | 0.5 | 0.5 |
| Compensating benefit advantage | 0.10 | 0.0115989236614484 | 0.9884010763385516 |

The complete outputs and provenance are in [examples/baseline](../examples/baseline/) and [examples/sweep](../examples/sweep/). These numbers are consequences of stipulated growth factors. They are not measurements of actual AI systems or evidence that a real goal produces the assumed benefit.

## What is machine-checked

The Lean package checks finite-time statements about natural-number weights, integer-scaled growth comparisons, deterministic behavioral equivalence, a concrete payoff table, and the cleared-denominator discount boundary. Its evidence record includes the compiler version and hashes of the checked source files.

The natural-number representation bridge to rational normalized shares, real-valued asymptotic arguments, and the full infinitely repeated-game equilibrium explanation are handwritten mathematical arguments. See [mathematical results](mathematical-results.md) for the explicit distinction.

## What remains unverified or unimplemented

- GitHub Actions is configured but has not yet run on a remote repository.
- No real-world dataset has been collected or analyzed.
- The baseline does not implement cognitive tasks or strategically optimizing agents.
- Compensating benefits are assigned, not derived from cooperation or institutions.
- There is no model of endogenous goal modification, entry, or institutional survival yet.
- The project has not established a novel theorem or a verdict on Land's philosophy.

## Reproduce the formal audit

Install the official Lean toolchain manager, then run `python formal/verify.py` from the project root. If Lake is installed in a nonstandard location, supply `--lake /absolute/path/to/lake`. The initial version used the official Lean 4.19.0 Linux release, compiler commit `6caaee842e94`.

The verifier checks theorem audit coverage, builds the package, and examines compiled axiom dependencies. Add `--record` to refresh the evidence under `formal/verification/`; ordinary verification leaves the committed record unchanged. A successful run establishes the checked source revision's results under Lean's stated foundations. It does not establish that the chosen model faithfully represents a real competitive environment.

