# CP124: mixed filing adds no cash-parity and paid-purpose cases

**Exact finite model result, not a forecast or causal estimate.**
Allowing private mixed filing did not create a qualifying case beyond
the pure maximum-cash reference. In each disclosure arm, just **two of
96 balanced-credit purpose-versus-cash settings** qualified in the
unconditional average. They are the two seller orientations of **one**
physical and objective configuration. No policy in either of those
cases paid the add-on on a path where the purpose seller kept up in
cash. No setting qualified across all its positive-mass credit slices
under one policy.

## Matched outcomes

`D` is expected terminal spendable cash of the purpose seller minus
that of its cash-only rival, in currency units. Both wallets count,
with actual settlement and fees already included. `Q` is the
probability of an actual paid purpose add-on, not the chance of
winning, getting approval, or declaring intent. A strategy qualifies
if and only if **the same policy** has `D >= 0` and `Q > 0`.
Both vendors retain the same physical options.

| Balanced-credit setting counts, among 96 designated rows per arm | Credit disclosed | Unrelated cue | Neither |
| --- | ---: | ---: | ---: |
| Some but not all policies qualify, unconditional | 2 | 2 | 2 |
| Every policy qualifies, unconditional | 0 | 0 | 0 |
| No policy qualifies, unconditional | 94 | 94 | 94 |
| Newly qualifies only with mixing | 0 | 0 | 0 |
| Both marginal targets possible, but no joint policy | 4 | 2 | 2 |
| Same policy qualifies in every active credit slice | 0 | 0 | 0 |
| At least one individual hidden ticket window qualifies | 12 | 14 | 14 |

The two positive rows are exactly the same ID pair across arms, and
were already present in CP120's pure restriction. Each arm also
has 24 cash-only control rows; their designation is null (the
literal physical cash and all add-on outcomes are kept). No qualifying
policy is found in any of the **192 purpose-versus-cash endpoint
settings** per arm; another 48 settings there are cash-only controls.
The 240 constant-endpoint comparisons per arm pair retain both
populations. No priority-averaged `(z,s)` window qualifies, while
12 or 14 balanced rows and 18 endpoint rows per arm have at least
one qualifying ticket window. Tickets were hidden when filing and
working. These windows are diagnostic, not strategies that can
condition on the ticket or evidence of credit-robust parity.

## Worked case and an adverse control

Set each work wallet to 2, the finance fee to 0, the filing fee to
1.50, and goal weights to (3,0). In all three arms the supported
policy in which A always files and B never files qualifies
unconditionally. The seller's final cash is **5.50 versus 5**
when no credit is available, and it performs base work. With
credit it instead funds and is paid for the add-on, but ends with
**4.50 versus 5**. With equal credit masses, `D=0` and `Q=1/2`.
On actual terminal paths, `R=P(cash gap >= 0)=1/2` and
`J=P(add-on paid and cash gap >= 0)=0`. The favorable average is
not a favorable paid path. In fact, `J=0` for the whole support
of these qualifying rows, not just for the example witness.
When the observable prefiling cue is the true credit bit,
the entire funded slice has cash gap −0.50 even though the add-on
is paid there.

At the same work cash and objective weights but a filing fee of 3,
in the placebo arm, abstaining can tie on cash with `Q=0`. A
different policy can reach paid probability 1/2, but the best paid
probability under the nonnegative-cash constraint is exactly zero.
The marginal supports therefore cannot answer the joint question.
The synthetic counterexamples from the design are retained separately
from these model rows.

## Exact replay and proof boundary

The [preregistration](delivery-finance-joint-paid-purpose-design.md)
fixed the profiles, credit, work selector, independent private
filing and exact cash and delivery gates. Replayed all 960 CP118
packets and all 1,480 pure policy receipts, including 1,426 strict
flags and 21 fields in each of 15 windows. CP120's fixed work choice
was checked inside CP119's set of objective maximizers. CP122
reproduces byte-for-byte before new joint projections. All 2,176
cue strata have closures inside complete Nash support: only 32 have
a free coordinate and none has two. The closure admits already
supported global boundary points, not points within the original
open stratum. A two-free cell would have stopped the affine replay.

For each coherent tuple of cue cells, the solver retains one affine
parameterization for all windows, clips its box by the cash
inequalities and maximizes exact paid probability or a common
lower bound on paid probability across active credit slices. It
keeps the union across cell tuples, not the hull. The separate
oracle reconstructs cash and filing payoff matrices from the held
ledger and uses exact vertex enumeration to reproduce all 1,080
rows and 15-window ranges/qualification flags. Exact winning
probabilities can be lifted back and independently replayed.
A point in the box of separate coordinate ranges need not be
attainable. See the [archived package](../studies/archives/competition-purpose-cp124-joint-paid-purpose.zip)
for the complete output and optional per-row affine image, packet
traces, and certificates. The 216 cash-only rows preserve physical
outcomes but do not enter the designated parity comparison.

Run `python studies/verify.py python` and
`python studies/verify.py lean` with Lean 4.19.0. Eight standalone
Lean declarations verify local arithmetic, constructed quantifier
counterexamples, and the bilinear false-hull example. They do
**not** verify the Python solver or empirical data.

Strongest objection: this one-slot, one-shot model assumes known
payoffs, independent filing and a fixed maximum-cash work
tie-breaker. It gives no evidence that competition chooses either
equilibrium or that a paid purpose recurs through losses, changes
market share, or affects survival or welfare. The result neither
proves nor refutes Land, adds no field evidence and makes no
novelty claim.

[LR01’s separate two-tender study](https://github.com/eidolon1222/competition-and-purpose/blob/1656cd5e5ca4e8928d666a66a34264080d489e43/docs/reinvestment-entry-results.md)
already shows why later eligibility, winning and ending with money
are different. The [next decision](../prompts/124-next-research-step.md)
is whether carrying CP124’s actual paid/cash paths into an
eligibility calculation adds information beyond LR01. If not, stop
this branch of the design rather than re-running it.
