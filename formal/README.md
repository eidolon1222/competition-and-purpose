# Formal proofs

**Status: compiled and axiom-audited with Lean 4.19.0 on 6 December 2026.**

This directory contains 16 elementary theorem declarations for the project's
baseline models. All three source modules compiled successfully. The recorded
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

`verify.py` checks that every theorem declared in the project's three modules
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
