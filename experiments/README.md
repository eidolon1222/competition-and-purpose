# Reproducing the experiments

Run from the repository root with Python 3.11 or newer. The core uses only the
Python standard library; no API keys, model downloads, GPU, or pip dependencies
are needed.

```bash
python -m unittest discover -s tests -v
python -m competition_purpose run --config configs/selection_baselines.json --output results/baseline
python -m competition_purpose sweep --config configs/selection_sweep.json --output results/sweep
python -m competition_purpose game --discount 1/2 --output results/game.json
python -m competition_purpose invest --config configs/investment_frontier.json --output results/investment
```

## Outputs

| Command | Files |
| --- | --- |
| `run` | `trajectories.csv`, `summary.json`, `selection.svg` |
| `sweep` | `sweep.csv`, `summary.json`, `regimes.svg` |
| `game` | JSON on stdout and optionally at `--output` |
| `invest` | `frontier.csv`, `witnesses.csv`, `summary.json`, `frontier.svg` |

The selection CSV reports both type shares and L's log odds, including round 0.
JSON summaries contain exact rational parameter strings, explicit assumptions,
a configuration SHA-256, a model-source SHA-256, the Python version, and a Git
revision when the project is in an initialized Git repository. The dirty-worktree
field records whether uncommitted changes exist. Source hashes are provided
because a commit identifier alone cannot identify uncommitted model changes.
No timestamps or random draws are used. Files generated from the same sources,
configuration, runtime and Git state are byte reproducible. Different Python or
Git metadata can legitimately change the JSON provenance.

## What these runs establish

The three baseline cases illustrate the algebra of constant-fitness selection:

| Case | r | c | b | w_L | w_G |
| --- | --- | --- | --- | --- | --- |
| Reinvestment advantage | 1/10 | 1/20 | 0 | 11/10 | 21/20 |
| Neutral comparison | 1/10 | 1/20 | 1/20 | 11/10 | 11/10 |
| Compensating-benefit advantage | 1/10 | 1/20 | 1/10 | 11/10 | 23/20 |

All start at p_L = 1/2 and run for 100 rounds. The sweep explores 49 combinations
of c and b; it is a sensitivity demonstration, not a statistical experiment or a
calibration to historical data.

**The benefit b is assumed.** There is no cooperation mechanism, learned agent,
competitive best-response search, or measurement of intelligence in this first
model. Positive c represents a stipulated recurrent expenditure for another
purpose; it does not demonstrate goal persistence in a real agent. The model
therefore cannot establish Land's historical thesis or its falsity.

The repeated-game command independently checks the exact inequality for
grim-trigger cooperation under infinite repetition, constant payoffs, a common
discount factor below 1, and perfect public observation. At the default payoffs,
the threshold is 1/2. This calculation does not generate b in the selection model.

## Numerical and validation details

The trajectory integrates the log-odds recurrence
`z[t+1] = z[t] + log(w_L / w_G)`. The equivalent closed form is evaluated directly
at each round to avoid accumulated rounding drift. Exact rational functions are
available for small independent checks; tests compare the closed form with
repeated exact rational updates.

An interior initial share remains strictly between zero and one after every
finite number of rounds when both growth factors are positive. Printed floating
shares may saturate to 0 or 1 at long horizons. Such saturation is reported in the
summary and must not be interpreted as proven finite-time extinction. Initial
shares at 0 or 1 are absorbing in this model without entry or mutation.

Configurations reject unknown fields, duplicate scenario names or sweep values,
nonfinite input, negative expenditure/benefit rates, nonpositive growth factors,
and invalid initial shares. Use rational strings (`"1/20"`) for exact rates. The
CLI limits output to 200,000 data rows to catch accidental oversized runs. This
is an operational guard, not a theoretical restriction.

## Exact investment experiment

The investment command solves 100 deterministic world/horizon/goal-floor points. It retains all Pareto resource/capability endpoints under the justified minimum-spending reduction, with executable research witnesses. The common capability target prevents a resource-only comparison from hiding a capability loss. Infeasible requirements are reported explicitly and are not plotted as zero cost.

The implementation uses integer arithmetic; floating point is used only for figure coordinates. Its independent tiny-case oracle enumerates larger spending as well as research choices. See [the model protocol](../docs/investment-model.md) and [increment 001](../docs/updates/001-investment-frontier.md) for exact scope and results.

The next experiment makes storage expansion available to every policy, as specified in [continuation prompt 001](../prompts/001-removable-storage.md).

## Later interacting model

An endogenous strategic model must let both types invest, produce, cooperate,
defect, and preserve resources. Any claimed compensating benefit should survive
the rival's best response and should be paid for by a modeled mechanism. A
separate implementation should address this question rather than silently
changing the meaning of this baseline's exogenous parameters.
