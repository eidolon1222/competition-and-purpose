# Can stationary entry sustain date-2 floor competition without prescribing later rivals?

Use the SofiyaGithub connection for [eidolon1222/competition-and-purpose](https://github.com/eidolon1222/competition-and-purpose). Verify the authenticated login `eidolon1222` and numeric account ID `266383255` immediately before each remote write. Keep all project deliverables in the GitHub repository, preserve concurrent branches and PRs through non-forced updates, and inspect `AGENTS.md`, `docs/advisory-protocol.md`, `docs/project-status.md`, and `prompts/README.md` before starting.

## Verified starting point

Resolve the current remote `main` head (or `research/strategic-equipment-rival` if still under review) before branching. The strategic entrant interruption increment registered in `docs/strategic-equipment-rival-registration.md` and reported in `docs/strategic-equipment-rival.md` evaluates a fresh seed-3 entrant `R` across its two-date loan-maturity subgame (`age = 1` arrival `H` tender plus `age = 2` maturity settlement) under the posted one-unit pre-award equipment contract (`studies/pre_award_equipment.py`) and three-unit directed input credit line (`studies/funded_input_credit.py`).

Reproduce the verified baseline from the repository root with Python 3.11+ and Lean 4.19.0:

```bash
python -m studies.verify_pre_award_equipment --check studies/pre-award-equipment-results.json
python -m studies.verify_strategic_equipment_rival --check studies/strategic-equipment-rival-results.json
python -m unittest discover -s tests -p "test_*equipment*.py" -v
(cd formal && lake env lean continuing_review/PreAwardEquipment.lean)
(cd formal && lake env lean continuing_review/StrategicEquipmentRival.lean)
```

Across every public `H` opening (`H1`, `H2`, `H3`), conserved equipment-bank state (`cash = 1`, `debtor = "T"`, `debtor = "P"`, `loss_to`), and contingent strategy of `T`, sequential optimization over the two-date maturity window yields a uniform conditional tag-interruption bound `delta >= 1/2` for material entrants (`weight = 0, cost = 1`) and purpose entrants (`weight = 3`), under both compulsory date-2 rival withdrawal and open date-2 re-bidding when a date-2 floor competitor `R2` is active. Two diagnostic controls isolate the boundary of this certificate:

1. **Myopic one-date truncation (`horizon = 1`)** produces `min_interruption = 0` because a grant recipient closing date 1 with `cash = 2, kit = 1` (abstaining) ties `cash = 4, kit = 1` (winning at `3`) on immediate capacity `2` and zero `cap = 4` sweep.
2. **Uncontested date-2 continuation (`r2_present = False`)** produces `min_interruption = 0` on `H1` and `H2` (while preserving `1/2` on `H3 -> L`) when `T` exits at date-1 close and `R` anticipates an uncontested premium sale at `4` on date 2 (`2 - 1 + 4 - 1 - 1 = 3` cash, `capacity = 1` after kit expiry).

## Open weakness and closest literature

In the open re-bidding arm (`compulsory_withdraw = False`), the arrival entrant's strict preference to contest date 1 on `H1` and `H2` relies on floor-level competition from `R2` at date 2. Prescribing `R2`'s bid at `3` shifts the exogenous assumption one date forward rather than eliminating it. Compare Markov-perfect and overlapping-generations entry equilibria in dynamic procurement and industrial organization (for example Maskin and Tirole 1988; Ericson and Pakes 1995; Doraszelski and Satterthwaite 2010, alongside the project's literature notes in `docs/payment-linkage-and-literature.md`).

## Recommended next task: overlapping two-cohort equilibrium closure

Test whether a **symmetric cohort-consistent rule** closes the date-2 floor-competition premise without prescribing `R2` exogenously.

1. **Model specification.** Start with material founders (`weight = 0`), `cap = 4`, `extra_cost = 1`, and the exact `H1 -> H2 -> H3 -> L` four-phase cycle with `1`-unit pre-award equipment bank and `3`-unit input bank. Each willing date admits one fresh seed-3 founder `R_t` that lives at most two dates (active arrival on `H_t`, optional active re-bidding or withdrawal at maturity `t + 1`, compulsory exit after `t + 1` settlement) alongside the long-lived tagged firm `T`.
2. **Shared action space and information.** Give `T`, active newcomer `R_t`, and maturing cohort `R_{t-1}` the identical feasible action menu (`menu`), public grant observation, simultaneous bid/package choice, delivery/failure option, and lexicographic `(primary, net_owner)` objective with discount `3/4`. No player observes a future draw or uses uncollected receivables before settlement.
3. **Favorable, unfavorable and boundary cases.**
   - Check `H3` arrival first (`H3 -> L` has no `R2` on `L`, so its `1/2` interruption bound is already independent of `R2`).
   - Induct backward from `H3` to `H2` (`H2 -> H3`, where `R_{H3}`'s optimal `H3` entry supplies endogenous competition on `H2`'s maturity date!) and then from `H2` to `H1` (`H1 -> H2`).
   - Include pure-support ties, three-way floor ties (`T`, `R_{t-1}`, `R_t`), scarce-grant rationing among two or three eligible applicants, and any history where `R_{t}` prefers price `4` or abstention when `R_{t+1}` optimizes endogenously.
   - Retain empty pure-support cells explicitly without rounding onto mixed grids; if pure mutual best responses fail at some reached state, solve or bound exact mixed entry/bid support on that finite cell or stop with the minimal reachable obstruction.
4. **Implementation and verification.** Keep Python standard-library-only (`fractions.Fraction`), deterministic, and within `500,000` counted transitions and `810` seconds. Cross-check every one-date settlement against both `settle` and `direct`, and verify backward-inducted cohort values against an independent integer-scaled oracle. Machine-check any new cash or backward-induction inequalities in Lean 4.19.0 (`formal/continuing_review/`) with audited standard axioms only.
5. **Reporting and handoff.** Register parameters and stop rules before computing final outputs, freeze the exact JSON result, document what survives and what remains open in `docs/`, update `docs/validation.md`, `docs/current-results.md`, and `prompts/README.md`, verify all GitHub Actions jobs in `research-checks.yml`, and write the next executable continuation prompt under `prompts/`.
