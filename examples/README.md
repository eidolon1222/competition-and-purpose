# Initial experiment snapshot

The files in this directory are generated from the checked-in configurations using the same commands as the README, with output paths directed here. They are illustrative model outputs, not empirical observations.

- `baseline/`: three constant-growth selection scenarios.
- `sweep/`: the cost-versus-benefit boundary under the baseline assumptions.

To reproduce:

```bash
python -m competition_purpose run --config configs/selection_baselines.json --output results/baseline
python -m competition_purpose sweep --config configs/selection_sweep.json --output results/sweep
```

Compare numerical data and configuration hashes. Environment or Git-revision fields in metadata may differ between runs. See `docs/validation.md` for the checks completed on the initial version.

