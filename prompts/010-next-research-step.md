# Continuation 010: find the exact bonus band, not the best grid cell

## Recover first, publish only against a safe target
Use **eidolon1222/competition-and-purpose** only with **SofiyaGithub** authenticated as **eidolon1222**. Review latest refs, open PRs, and both prior tracks. CP010 was delivered privately while concurrent work remained open; recover the artifact rather than redoing it. CP009, the matched-verification module, also has a separately verified additive patch. Do not select or merge a parallel branch on your own, overwrite a prompt index, or modify anyone else's account/permissions. No payments, outreach, or claims of empirical adoption. Once there is a safe authorized target, integrate scoped files, their tests and the prompt index and verify GitHub Actions for the exact proposed commit. Otherwise keep a distinct private additive result.

From the CP010 artifact reproduce:
```bash
python3 funded_bonus.py | cmp - summary.json
PYTHONPATH=/path/to/clean-CP008-clone python3 -m unittest -v
out=$(mktemp -d)
lean -DwarningAsError=true -o "$out/Formal.olean" Formal.lean
LEAN_PATH="$out" lean -DwarningAsError=true ProofAudit.lean
rm -rf "$out"
```
Replay the current target's complete regressions and CLI examples before proposing publication.

## Question
For which **continuous bands** of funded bonus b and fee k can the offer (a) remove all-N and (b) be strictly more profitable than no offer across every supported continuation? The finite CP010 grid does not certify the boundaries, and a set of selected grid points can hide both more favorable open bands and bad isolated ties. Start with fixed signal technology in both arms and no-renewal-value mechanism r=0, then apply the same algorithm to r=2 as the stress case. Keep equal menus, common interior prior, exact objectives, both report labels, and full worst-case upfront reserve.

## Preregister and implement
1. Freeze a small set of `(p,r,h,f)` cases including the CP010 worked example, an uninformative report, the same reversed report with the bonus still payable on +, and one asymmetric rate. Report every case, not just successes. Preserve closed receiver best response and explicit sender indifference at all boundaries.
2. For each fixed receiver cutoff and each open m segment, the active receiver rule bounds `q+−q−`; all constraints on `b` for feasible sender status are rational linear inequalities. Compute their exact breakpoints in `b`. Between breakpoints, the feasible delivery support does not change except isolated sender-mixing lines at boundaries; prove this for the implemented case. Evaluate both open b cells and the boundary points with the full receiver box. For every b cell compute the worst offer cash as a lower envelope of finitely many affine cash functions from all admissible m endpoints and compare to the **best** free cash. Preserve exact crossing points; don't silently fill excluded boundary points.
3. Add constraints `b≥0,k≥0,b+k≤B,b(h−f)>1/4` and `k<min_offer_cash_gross_fee−max_outside_cash`. Give the allowable fee ceiling with strictness, list disconnected b intervals if any, and report maximum robust advantage or supremum when a boundary isn't attainable. A no-offer is not “chosen credibly” merely because it is available. If desired, separately report possible gain against a weak outside continuation without confusing it with robustness.
4. Work by hand as a control: at r=0, p=3/4, h=9/10, f=1/10, on the interior separation band `5/16<b<5/4`, `m=3/4`, and the offered gain is `13/20−(7/10)b−k` versus a unique zero outside payoff. Check liquidity `b+k≤B`. Derive the exact behavior at both b boundaries from indifferent types rather than assuming this formula gives a worst case there. Show how a budget increase can widen the feasible band without guaranteeing voluntary use. Add a stronger objection: even an exact band presupposes enforceable commitment and fixed noise; it is not an empirically measured take-up rate.
5. Produce an independent literal sender/receiver-status oracle for all selected parameters, rational boundary/near-boundary checks, and monotonicity in liquidity. Formalize only closed arithmetic implications in Lean, including strict fee cap and nonbinding-budget controls. Label handwriting vs code vs Lean vs evidence, preserve negative, tied, disconnected and unaffordable cases. End with a fresh detailed continuation prompt. Keep empirical and long-run competitive selection claims out of this increment.

## After the band
Test whether the guard survives a shared bounded report-manipulation channel and reserve verification. Do not give purpose types extra observability, funding, or private access by assumption. Treat this as a separate model only after the simple band resolves.
