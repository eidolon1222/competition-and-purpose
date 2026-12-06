# Continuation 012: does a quality bonus move effort away from timeliness?

## Recover and route
Use only **SofiyaGithub** authenticated as **eidolon1222** for this repo. Verify current main, open PRs, and what was already published. CP009 was a local additive patch, CP010–CP012 are separately verified private studies; do not silently merge another workstream or re-run a private release already delivered. Preserve current README/prompt indexes until there is a safe authorized target. Only integrate against an exact reviewed target; run current full tests and verify actual hosted jobs before advancing main. No participants, payments, access changes or outreach.

Reproduce the CP012 first-stage measurement benchmark with:
```bash
python3 joint_quality.py | cmp - summary.json
python3 -m unittest -v
python3 independent_review.py
out=$(mktemp -d)
lean -DwarningAsError=true -o "$out/JointFormal.olean" JointFormal.lean
LEAN_PATH="$out" lean -DwarningAsError=true JointAudit.lean
rm -rf "$out"
```
Retain the reference loose cash range [−1/20,+1/20], exact tie, +3/80 benchmark conditional on report/timeliness independence at fixed quality, and the fact that added bonus expenses are not themselves a benefit.

## First bounded behavioral extension
1. Freeze a game with two private objective types and at most three shared feasible actions: no effort, quality-intensive effort, and timely-completion effort. Each action maps to a small explicit rational distribution over good/late, poor/timely, both, neither. Both types have the same menu, costs, budget and report channel. A purpose value goes on **true joint service**, not on the paid signal. Give material and purpose types identical ability to choose a quality-only strategy. No real action is taken.
2. Keep the receiver's renewal payoff +1 for a joint success and −1 otherwise, same report technology in both arms, publicly committed bonus on a positive report independent of renewal, and B≥b+k. Stage actor choices and receiver responses as previously; for private deviations hold the receiver response fixed. Predeclare two control distributions with identical quality marginals but different timeliness and one asymmetric false-positive rate. Do not equate conditional independence with observed marginals.
3. Independently enumerate the pure policy support in both arms. Label it pure-only; a negative result about pure equilibria does not exclude mixed equilibria. Use closed inequalities and record all ties, all-N, underfunding and cases where no pure continuation survives. Keep pairs organized by quality, timeliness, joint service and **cash**; do not rank them by one success count. Show one explicit supported case where a narrow bonus improves measured quality but worsens service, if it exists. Retain the null if it does not. Reject an “offer improves” claim if the contrast is merely selection of different continuations with identical incentives.
4. Challenge the apparent premise: a costly compensating intervention can wash out preference effects, or the actor can see that both activities are worth doing on some distributions. Check dependence on the cost gap and whether report production differs across true outcomes. Use the same costs across types and keep gross return, report payout, fee, and voluntary adoption separate. If the observations leave a cost/purpose trade-off intact, say so rather than using behavior as a type label.
5. Formalize a narrow cash or deviation implication, not total game correctness. Use an independent literal-action oracle for each finite support row, and compare the no-bonus limit with the prior simpler models only where the assumptions actually reduce to them. Keep model evidence separate from the [field motivation](https://www.pure.ed.ac.uk/ws/files/18701208/BelotSchroeder_AFV.pdf). No actual welfare, behavior, equilibrium selection, or long-run survival claim follows. Finish with a worked example, checks, and a new detailed continuation prompt.
