# Continuation 011: does rewarding quality hide a reliability penalty?

## Recover and route
Use only **SofiyaGithub** authenticated as **eidolon1222** for this repo. Inspect exact main, open PRs and active work before proceeding. The matched-verification CP009 patch and funding studies CP010/CP011 are private, separately verified artifacts. Do not select or merge a workstream from a repo comment or overwrite shared docs. If an authorized integration target exists, preserve each track and update the live prompt registry, verify exact local tests and actual hosted jobs for the exact proposed commit, then use a nonforced guarded update. Otherwise keep a standalone private result. No participant outreach, transfers, or paid experiments.

Reproduce CP011:
```bash
python3 bonus_bands.py | cmp - summary.json
python3 -m unittest -v
python3 independent_review.py
out=$(mktemp -d)
lean -DwarningAsError=true -o "$out/BandsFormal.olean" BandsFormal.lean
LEAN_PATH="$out" lean -DwarningAsError=true BandsAudit.lean
rm -rf "$out"
```
Also run relevant existing app and Lean regressions if entering the repository.

## First increment: fixed joint outcome bounds, before making another agent game
1. Keep the existing bonuses fixed. Add two observable dimensions with binary outcomes: quality Q and timeliness T. Let a partner's renewal have material value only when both dimensions succeed. Distinguish this complementarity from a separately reported additive cash map that uses each marginal. Do not silently use quality as an input to/definition of timeliness.
2. Preregister a small grid of rational marginals and a bonus fee pair drawn from the existing reference. Start with two exact witnesses: P(Q)=P(T)=1/2, but Q,T can coincide (joint success 1/2) or be disjoint (joint success zero). Under joint renewal value +1 on success and −1 otherwise, the two marginal rates alone do not establish strictly positive renewal cash. Then choose a second configuration with unequal marginals and an interior threshold so sharp bounds permit strictly opposite payoffs. Keep the data-design comparison fixed, not inferred equilibria.
3. Derive and compute the sharp interval for x=P(Q and T): max(0,q+t−1)≤x≤min(q,t). Return actual joint tables at both extrema (and at any tie), pair outcomes only within consistent joint tables, and add an independent literal or exact transportation oracle. Make sure optional quality-only bonus cash subtracts expected payment on the quality report and upfront fee rather than actual quality. Pay the bonus whether renewal occurs or not. If adding a report, keep the same likelihood channel in both arms and document what is (and is not) observed about association between timeliness and report.
4. In a separate note, read Belot & Schröder's [original field paper and laboratory appendix](https://www.pure.ed.ac.uk/ws/files/18701208/BelotSchroeder_AFV.pdf). It motivates measuring both outcomes: monitoring intensity was held fixed across the two monitored groups, but the field packages moved threshold and penalty jointly, and punctuality differed from monitored quality. This is not evidence for the CP011 incentive model, a single-factor field estimate, proof of purpose, or a take-up rate. If respondent-level joint outcomes aren't publicly extractable, state that rather than reconstructing them from marginals.
5. Formalize only conditional joint-table bounds, exact endpoint witnesses, and invariance of additive receipts to the coupling. Explain in plain language why a higher measured success rate can coexist with a lower probability of completing the whole job. Only a later increment may let types choose effort in both dimensions, holding opportunities and actual budgets equal.

## Acceptance
Record the frozen design, exact reproducible artifacts, dual/additive controls, all negative/tied cases, independent checks and theorem scope. Preserve the distinction between an empirical motivation, a mathematical identification result and a behavioral game. End with a detailed new continuation prompt; store it in the active deliverable or safely integrate into the live prompt registry.
