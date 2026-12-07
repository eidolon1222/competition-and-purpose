# Continuation 070: Reoptimize both classes under the same count guard

Use only SofiyaGithub for eidolon1222/competition-and-purpose.
Read AGENTS.md, the agenda, advisory protocol, and verification guide.
Ensure both run locks are idle. Verify research ref, main and PR #2
directly and through SofiyaGithub and confirm the exact CP070 hosted
checks. Keep main and PR #2 unchanged; no forced update, outreach,
spending, or permission/visibility change.

Read CP070's locked design and CHECKS.md from the registered
competition-purpose-cp070-frozen-fee.zip. Replay its report,
summary and literal arrangement exactly and audit Lean. CP070
reports 14 sign changes with fixed witnesses, including matched-cap
s11 at weight 0 below the baseline fee. This does not tell us how
either class fares when it can choose its policy again.

## Make one controlled change

Before solving, lock weight 0 at four common fees: 0, 1/120, 1/60
and 1/24. At each fee compute the archived CP069 common witness's
two repriced worst net losses in s12 and s13 and use these as the
identical easier ceilings for both classes. Impose the same
per-composition upper bound on expected count in both classes:
the CP069 common witness's constant count 9317456/7204725.
Reuse all worlds, gross definitions, occupancy and information
constraints. The common witness is an explicit feasibility
control at every fee; adaptive can copy all of it. Do not retain
a fixed hard loss cap: minimize worst net loss on s11 subject to
the two easier ceilings and the count guard. Compare eight arms
exactly. Confirm full easier attainment and count feasibility.
The baseline CP069 common optimum is an exact control for s11:
it attained both easier caps there and already optimized s11
without the extra count guard.

Verify primal and dual certificates from independently reconstructed
world/loss/count rows, and literal common→adaptive embedding that
preserves occupancy, prices and realized quantities. Report the
frozen scores from CP070 at each fee, then the **separate**
reoptimized same-cap advantage, actual easier loss and count
bounds, whether the guard binds, and exact ties. Nesting predicts
weak dominance under matched constraints, not a strict gain.
The only price effect identified is internal to the exact finite
model, with no behavioral or liquidity calibration. The repriced
easier caps intentionally follow the old common witness: do not
describe this as holding the numerical caps constant across fees.

## Acceptance

Use an explicit witness, exact certificates and reproducible
artifacts; include the zero-fee adverse frozen comparison and a
worked reoptimized case. Lean may verify scalar guard and projected
set-inclusion implications, not solve or certify real behavior.
State if the modeled fee changes affordability assumptions before
claiming feasibility, and stop if a locked arm fails validation
rather than adjusting bounds afterwards. Replay CP070, run full
repository gates and immutable independent review, package the
archive and an indexed next prompt, update the exact expected
research ref without force, and verify hosted Actions on the SHA.
