# CP196: Full funding line at a fixed exit fee

**Question.** Do the strict early price-3 outcomes found at three probes
survive when later funding varies independently of the exit fee? Yes in
this registered game, for every funding probability (p) from 0 to 1
with exit fee (x=1/6) held fixed. This is a whole-line pure-support
result, not a result for the full fee/funding square.

## Matched model

Three sellers act simultaneously at H3. Each outer seller can bid 3 or
4 or actively wait; the middle seller f2 may also offer base or extra
work at either price. These are identical menus across objective
weights. Material values paid extra at zero; purpose adds 3 to f2's
score only when f2 actually delivers paid extra. The lowest named bid
wins: tied minimum bids are equally likely, with no silent substitution
or second award. Keep all 45 early profiles and 69 named award records.
After observing them the three sellers wait or retire at L after the
same service charge (either 0 or 1). At H5 funding is realized before
terminal actions, with all four sellers' existing feasible choices.
The timing does not give H3/L players advance knowledge of the draw.

H3 and L score capacity and current owner credit at 4/5. H5 additionally
scores retained cash at 1/4. The single discount per transition is
3/4. For a fixed compatible terminal selection, the L value is
`L immediate + (3/4)*[(1-p)*dry + p*funded]`; from H3 the corresponding
value is `H3 immediate + (3/4)*L value`, averaged only over actual named
H3 awards. Multiplicity of the same continuation score is not a draw.

The CP188 H3 receipts, CP190 projected wallets and class membership,
and published CP191/CP192 source lineage are digest pinned. The two
solvers reconstruct all 1,104 named public prefixes against those
records, reuse all 95 final classes, and retain every terminal label
by immutable reference, including 221 dry and 343 funded pure labels
per respective terminal arm at zero branch weight. No new settlement
calls. This is validation of the projection, not a re-execution of
the original ledger in this study.

## Exact results

- Five interior L comparison cuts: **48/229, 1/3, 80/223, 40/79, 3/4**.
  Some cuts affect only comparisons outside support. Classify each
  of 302 complete selectors, including every unilateral deviation, in
  every region and on the cut itself. Across all strata there is no
  empty pure L continuation or distinct attained H3-origin vector
  within the same public history and objective. Named actions can tie.
- One more interior H3 cut: **656/687**. The cut is outside the early
  equilibrium and does not change it. In all **15 strata** (7 open
  intervals and 8 points) both charges give the same unique strict
  pure H3 profile: all bid 3; f2 offers base under material value and
  extra under purpose value. Minimum loss of a unilateral deviation
  by objective/charge is **7/40, 1/5, 7/15, 331/640** in order
  `(material,0), (material,1), (purpose,0), (purpose,1)`.
  One fixed strictly profitable deviation excludes each of the 176
  alternatives across the entire line in its own arm.
- At (p=1), 53 material and 70 purpose public L scopes have a
  different complete-selector support mask from (p=0), out of 138
  per objective. Stable bids do not imply stable continuation choices,
  receipts, or payoffs. The statement concerns the early pure profile,
  not a unique full dynamic strategy.

**Worked intermediate choice.** After `(wait, extra3, bid3)`, f2 is
actually paid and its two rivals retire. With purpose and charge 0, f2's
wait-minus-retire at L is `-3/10+(229/160)*p`. It retires at 1/5,
ties at 48/229, and waits at 1/4. The whole-profile masks are 128,
160 and 32. High enough funding makes retaining the chance of a later
offer more valuable than cashing out immediately.

**Worked early counterexample to blanket bid rankings.** With purpose
and charge 1 against `bid4, wait` from the outer sellers, f2's gain
from moving from base3 to extra4 is `41/80-(687/1280)*p` on
([3/4,1]). The same comparison is present when the two outer actions
are reversed. Gain goes from **+563/5120** at 3/4, through zero at
656/687, to **-31/1280** at 1 even though the fee never changes. With
more reliable later funding, the opportunity cost of today's choice
can reverse the preference. Neither tested rival pattern is the early
pure equilibrium.

## What was checked

Fixing the fee and a complete H5 selector makes each L payoff affine
in (p). A nonconstant affine gain has at most one root; cutting at
every root, checking each cut separately, and checking the sign on
the intervening open interval exhausts the line. Identically zero
gains remain ties throughout. The equality of attained affine
vectors, not just value equality at one midpoint, is checked for each
L scope. For H3, the named lottery then gives affine payoff vectors
within each L interval. Isolate remaining H3 roots, explicitly
evaluate every point, and take affine endpoint minima for fixed
uniform deviation certificates. No grid interpolation or assumption
of continuity across cuts is required.

Two independent implementations match all **3,624 L gain
coefficients**, each complete selector's mask/multiplicity and each
attained vector, and **21,600 directed early gains** across the 60
arm/stratum combinations. The older checks are CP193's 828 exact
scope vectors/masks, CP194's 12 entire early matched arms, all 28
CP195 entire early arms with zero funding, and 64 CP187 restricted
endpoint records (1,536 gains). We also checked 1,440 old-menu
comparisons against their CP187 slab envelopes over the new line;
envelope inclusion is weaker than equality at arbitrary old fees.
At (p=0) the previously established early fee invariance applies;
at (p=1) dry choices still exist but their weight is zero. The
solvers and comparisons cost 861,439 counted operations, below the
2,000,000 cap.

See the [registration](../configs/continuous-fixed-fee-funding.json),
[reproducible archive](../studies/archives/competition-purpose-cp196-continuous-fixed-fee-funding.zip),
[validation](validation.md), and [next prompt](../prompts/196-next-research-step.md).
The compiled Lean declarations certify the listed arithmetic,
endpoint weighting and affine positivity, not Python refinement or the
entire game. The strongest remaining objection is that fixing the fee
may hide interacting fee/funding changes in terminal and intermediate
best replies. No claim is made for other fees, mixed equilibria,
unregistered actions or funding sources, long-run competitive selection,
observed motives, empirical calibration, or Land's broad thesis.
