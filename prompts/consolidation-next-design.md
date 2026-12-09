# Next decision after consolidation: design one dynamic renewal test

This is a proposal for a separately authorized design task, not an instruction
to launch a study automatically. Use only the SofiyaGithub connection for
`eidolon1222/competition-and-purpose`, authenticated as `eidolon1222`. Confirm
the latest actual main, research and identification heads and do not touch
existing PRs or shared history. Never force-push.

## Starting point and verification

Read the [consolidation](../docs/research-synthesis.md), its
[pinned source commits](../docs/project-status.md) and the
[verification record](../docs/validation.md#synthesis-and-formatting-review).
The consolidation's own source commit is the introducing commit of this
file: in a checkout containing it, use
`git log --diff-filter=A -1 --format=%H -- prompts/consolidation-next-design.md`.
Do not substitute a newer branch name for the pinned evidence.

Main CP008 is based on `b83447ba007d94e6e3aaf129c17ebe61d222c54b`.
Numbered CP084 is at `7d66ce0d13dfdfd1b43040aeaf24d2f8cad40726`.
The [verification record](../docs/validation.md#synthesis-and-formatting-review)
lists exactly what was freshly checked and which hosted evidence was inspected.
On the pinned numbered snapshot, the catalog commands are
`python studies/verify.py python` and `python studies/verify.py lean`
with Lean 4.19.0. They replay archived certificates, not every optimizer.
On main, the project test and theorem commands are
`python -m unittest discover -s tests -v` and `python formal/verify.py`.
The starting renewal experiment reproduces with
`python -m competition_purpose renewal --config configs/voluntary_renewal.json --output results/renewal`.

## The only proposed task: design and challenge, not implement

Reuse CP005's observable-delivery setting. Specify a small dynamic game
with actor cash, dated expenditures and receipts, an investment technology,
a capability-dependent next opportunity, and an entry or displacement rule.
Both types must have common access to saving, investment, cooperation,
commitments and delivery. Define the material rival's horizon and objective so
no myopic strategy is installed by assumption. Distinguish recurrent costly
delivery, continued solvency, surviving entry, and any change in share.

State one proposition that would discriminate between mechanisms, its
quantifiers, time horizon and outcome. Include a fixed-response copying
control, a zero-cost control, an uncompensated recurring-cost control and
one explicit candidate mechanism for a result that survives those controls.
Specify how partner response and credibility arise, who pays, and what
happens under adverse equilibrium selection. State a no-adoption or
no-survival result as plainly as a positive one.

## Acceptance and stop conditions

- Produce one short design with a toy hand-worked case and a skeptical
  review of assumptions. Do not implement, run or publish a study at this step.
- Make the feedback loop explicit: spendable cash to investment to
  capability to the next competitive opportunity. Do not prescribe fitness
  rankings and call the resulting dynamics a mechanism.
- Stop or revise if the claimed difference requires an unmodeled trust
  premium, an unexplained sponsor, asymmetric access or a terminal convention
  chosen to manufacture persistence. If a credible design is not possible,
  recommend ending with a bounded theoretical and reproducibility portfolio.
- If later asked to implement, use a frozen protocol, independent exact
  verification where applicable and a separate continuation prompt under
  `prompts/`. Respect concurrent work and keep mathematical proof, exact
  model results and empirical evidence separate.
