# Reproducible experiment snapshots

The files in this directory are generated from the checked-in configurations using the same commands as the README, with output paths directed here. They are illustrative model outputs, not empirical observations.

- `baseline/`: three constant-growth selection scenarios.
- `sweep/`: the cost-versus-benefit boundary under the baseline assumptions.
- `investment/`: the exact recurring-spending frontier, Pareto witnesses, and infeasibility results from version 0.2.

To reproduce:

```bash
python -m competition_purpose run --config configs/selection_baselines.json --output results/baseline
python -m competition_purpose sweep --config configs/selection_sweep.json --output results/sweep
python -m competition_purpose invest --config configs/investment_frontier.json --output results/investment
```

Compare numerical data, configuration hashes, and the model-source hashes. Environment or Git-revision fields in metadata may differ between runs. The baseline and sweep snapshots preserve the initial implementation's provenance; the investment snapshot identifies version 0.2. See [the verification record](../docs/validation.md) for completed checks and [the new research update](../docs/updates/001-investment-frontier.md) for interpretation.
