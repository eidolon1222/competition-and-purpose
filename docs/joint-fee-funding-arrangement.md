# CP197: Exit fees and funding can change whether sellers wait

**Question.** Could the earlier fee edge and funding line miss a pure
continuation gap or alternative payoff in the interior? In this
registered game they do not: for every fee and funding probability in
the closed unit square, every complete final-stage selector admits a
pure wait-or-retire continuation. Choices can tie, but all attained
continuations give the same three-seller intermediate payoff vector in
each public history and objective. This result is for H5 and L only;
it does not extend the earlier H3 price result to the square.

## Model and coverage

The game still has 45 early profiles, 69 named award histories and
138 public L scopes for the two service charges. The objective weight
on f2 paid extra is 0 or 3. No player receives a new feasible action,
more information about the funding draw, or different funding terms.
Cash/service charge is assessed before wait-or-retire settlement;
later funding is revealed before H5 choices, not at L. H3 is an
observed prefix here. All L deviations are compared under the same
complete selector of H5 equilibria, not reselected for each seller's
deviation. No H5 label multiplicity is used as a probability.

The audited CP188 and CP190 projections preserve all 1,104 names and
95 exact physical classes. CP192 determines funded H5 options. CP195
and an independent literal fee-and-cash calculation agree on each
dry affine piece, its action labels, and its ties at 11/16 and 13/16,
including comparison with the old dry endpoints and fee 1/6. No
native transactions are replayed or introduced.

For a fixed fee slab, write the dry value as a + b·x and funded value
as F. Set u = (1−p)·x. The expected term is then
`a + (F−a)·p + b·u`, before discount and current L value. For
p < 1 that coordinate change is invertible. Every unilateral L
comparison is an affine function inside a triangle with
`lo·(1−p) ≤ u ≤ hi·(1−p)`. Exact signs can change only on its
zero line. Keep parallel/coincident lines and zero comparisons
distinct from roots that cross the interior; deduplicate geometry,
not histories. At p = 1, all fee values map to u = 0. Keep **seven
original fee strata** separately there (three open fee intervals and
four fee points), so zero-weight dry labels are not erased.

## Exact results

The preregistered census found 11 distinct nonconstant comparison lines
per fee triangle, five of which cross each triangle. Closed-triangle
counts of vertices/edges/polygons were **14/20/7**, **13/18/6** and
**13/18/6**. One interior intersection in the first slab occurs at
`(p,x) = (32/79,49/141)`; a crossing of comparison lines is not
necessarily a crossing of two equilibrium choices in the same history.
Solving interiors, their lower-dimensional cells, the p = 0 edge,
four separate fee rays and seven full-funding slots gives **95 disjoint
strata**. There are 88 at p < 1.

Across 28,690 complete-selector/stratum checks, no selector has empty
pure L support, no public scope has a selector-dependent L mask, and
none has more than one attained L value vector. In 895 scope/stratum
cases multiple syntactically different affine forms attain the outcome.
Equality is checked on all vertices in the cell's affine hull; equality
at a single representative would be insufficient. Some different L
actions still tie. The second method reconstructs the planar graph
by rational vertex intersections and checks 8,190 closed local cells
across the three slab closures, in addition to the fee rays and
boundary controls. It matches all 95 canonical representative records,
including complete selector masks, multiplicities and attained values.

**Worked reversal.** With purpose weight 3, charge 0, f2 actually
paid after `(wait, extra3, bid3)`, and its two rivals retiring,
f2's L gain from waiting is
`−1/5 + (213/160)·p − (3/5)·(1−p)·x`. At funding probability
**1/4**, the gain is **+37/640** at fee 1/6, exactly zero at
**85/288**, and **−203/640** at fee 1. It goes from wait, to a tie,
to retire. A higher fee lowers what the seller can recover if it waits
and later liquidates without funding. This is a fixed named history,
not a switch in the initial bidding equilibrium.

## Reproduction and limits

Both methods recover CP193's 828 prior exact intermediate probes and
all 60 CP196 coefficient/mask digests on the fee-1/6 line. CP195's
seven dry-edge representatives match all 138 public scopes under
both objective weights. CP194's 540 prior H3 payoff rows and 4,320
directed comparisons are controls only, not a new H3 calculation.
The operations count is **1,553,825**, with zero new native ledger
calls. The H3 census is 136,800 directed comparisons at the existing
95 representatives before any extra early roots: this is not a
complexity bound or exhaustive H3 certificate.

See the [registration](../configs/joint-fee-funding-arrangement.json),
[archive](../studies/archives/competition-purpose-cp197-joint-fee-funding-arrangement.zip),
[validation](validation.md), and [next prompt](../prompts/197-next-research-step.md).
Lean checks the scoped algebraic transformation and exact arithmetic;
it does not certify the Python refinement or the whole game. The
strongest remaining objection is that single-valued L payoffs can
still vary with fee and funding enough to shift early incentives.
No claim for mixed strategies, extra feasible actions, the whole
dynamic equilibrium, actual motives, empirical effects, or Land's
general thesis.
