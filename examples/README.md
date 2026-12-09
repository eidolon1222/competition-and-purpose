# Reproducible experiment snapshots

The files in this directory are generated from the checked-in configurations using the same commands as the README, with output paths directed here. They are illustrative model outputs, not empirical observations. For later registered ZIPs, use the [studies landing page](../studies/README.md).

- `baseline/`: three constant-growth selection scenarios.
- `sweep/`: the cost-versus-benefit boundary under the baseline assumptions.
- `investment/`: the recurring-spending frontier, Pareto witnesses, and infeasibility results from version 0.2.
- `storage/`: complete shared capacity-upgrade grid, endpoints, and accounting witnesses.
- `purpose/`: cash-share, income-share, and matched fixed floors, with a round-by-round budget ledger.
- `commitment/`: all case summaries, factorized pure project continuations and offer witnesses, outcomes, and the commitment figure.
- `renewal/`: type-paired public supports, case witnesses, cash and utility outcomes, and the support figure.
- `reputation/`: matched discretionary and binding response supports, posterior/deviation witnesses, and exact partner payoffs.
- `mixing/`: exact mixed support regions, projections, and reference witnesses.
- `identification/`: pure-policy inverse value sets, observation witnesses, incentive interventions, institutional sensitivity, and an exact interval figure.
- `robust-identification/`: joint value/cost sets, shared versus context-specific cost comparisons, exact separation windows, bounded cost measurements, and a joint-set figure.

- `verification/`: exact partner payoff and purchase-difference sets, budget flags, and placebo controls.

To reproduce:

```bash
python -m competition_purpose run --config configs/selection_baselines.json --output results/baseline
python -m competition_purpose sweep --config configs/selection_sweep.json --output results/sweep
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

Compare numerical data, configuration hashes, and the model-source hashes. Environment or Git-revision fields in metadata may differ between runs. The baseline and sweep snapshots preserve the initial implementation's provenance; the investment snapshot identifies version 0.2. See [the verification record](../docs/validation.md) for completed checks and [the main costly-verification update](../docs/updates/008-costly-verification.md) for interpretation.

For CP-ID01, use the artifact paths listed in `identification/summary.json`; the manifest is authoritative. Generate changed configurations in a fresh output directory so older shards are not mixed with a newer run. Compare source/configuration hashes and numerical artifacts; Git revision or environment fields can differ on replay. See the [identification note](../docs/analysis/objective-identification.md) for interpretation.

For CP-ID02, `robust-identification/artifact-manifest.json` lists and hashes every other artifact, including `summary.json`. The runner requires an absent or empty output directory; use a fresh path for a replay. CSV shards preserve exact rational values, and the summary records source, configuration, protocol, oracle, and test hashes. Compare numerical artifacts and hashes while allowing disclosed environment or Git metadata differences. See the [shared-cost identification note](../docs/analysis/robust-objective-identification.md) and its [analysis protocol](../docs/analysis/robust-objective-identification-protocol.md) for assumptions and interpretation.
