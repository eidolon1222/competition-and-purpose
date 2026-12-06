# Project instructions

This project belongs to GitHub owner **eidolon1222**. Verify the destination account before any remote write. Do not use another connected account. Preserve concurrent work; do not force-push or overwrite an existing repository to install this project.

## Scientific scope

Investigate the competitive-selection claim in Nick Land's *Against Orthogonality*. Do not assume a predetermined verdict. Separate quotations, interpretation, mathematical assumptions, proven results, finite numerical observations, and empirical claims.

The baseline's compensating benefit is exogenous. It must not be presented as demonstrated cooperation or a robust counterexample to Land's broad historical argument. Independent capability metrics and symmetric strategic opportunities are required for later models.

## Advisor and continuation workflow

The owner has requested an active expert advisor who proposes, explains, implements, and critically reviews substantive research additions. Follow docs/advisory-protocol.md. After each substantial model, theorem package, experiment, or material interpretation change, write a detailed next-task prompt under prompts/, update prompts/README.md to identify the latest prompt, and explain the completed work in plain language. The prompt must preserve this account restriction, current evidence, limitations, reproducible commands, and concrete acceptance criteria. Routine typo fixes do not need a separate research prompt. Do not promise novelty before a literature comparison or unattended work between conversations.

## Engineering standards

- Keep the initial Python implementation standard-library-only and usable with Python 3.11+.
- Make experiments deterministic and preserve configuration provenance.
- Verify analytically tractable outputs against independent formulas or exact arithmetic.
- Keep Lean proofs free of proof holes and project-specific unproved axioms.
- Record exactly which checks ran in `docs/validation.md`.
- Do not describe a proposed theorem as machine-verified before its actual build succeeds.
- Do not include credentials, private correspondence, or account email addresses.
- Add dependencies only when they materially help the research.

## Commands

```bash
python -m unittest discover -s tests -v
python -m competition_purpose run --config configs/selection_baselines.json --output results/baseline
python -m competition_purpose sweep --config configs/selection_sweep.json --output results/sweep
```

Build the Lean package from `formal/` with `lake build`.
