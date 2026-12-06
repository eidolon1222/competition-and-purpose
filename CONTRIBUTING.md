# Contributing

Changes should make the project easier to reproduce, harder to misinterpret, or more capable of answering the research question.

## A research contribution

State the claim being investigated and the evidence it would require. Identify every new assumption, explain how agents choose their actions, and separate a model result from a claim about the world.

Provide a case favorable to the mechanism, a case that challenges it, and an explanation of the boundary. When adding cooperation, allow all relevant agent types to cooperate and best-respond. When claiming persistence, specify whether this means a stored preference, consequential behavior, or competitive survival.

## A code contribution

Include the configuration that produced the result, independent checks for analytically solvable cases, and instructions to reproduce the experiment. Keep generated caches and credentials out of commits. Explain a dependency before adding it.

Run the Python tests and affected experiments. If a Lean statement changes, build the Lean package and update the theorem-to-code mapping. Record limitations honestly; CI configuration is not evidence that CI has run.

## Review checklist

- Is the source accurately represented?
- Is the claim new, or a known baseline from existing literature?
- Are assumptions explicit and relevant?
- Does the proof or experiment support the stated conclusion?
- Could an alternative goal induce the same behavior?
- Are physical limits, horizon, observation, and selection mechanism specified?
- Can a strategically capable opponent remove the claimed advantage?

Use the issue templates for a hypothesis, counterexample, or reproducibility problem. Maintain a constructive tone focused on arguments and evidence.

