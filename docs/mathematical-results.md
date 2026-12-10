# Mathematical results and proof boundaries

## What these results establish

We begin with a small selection model and a separate coordination game. The
calculations identify assumptions that would support or weaken a reconstructed
competitive-selection claim. They do not establish that the assumptions describe
real AI systems or economies.

The central distinction is between a **mathematical implication**, an
**implemented calculation**, and an **empirical conclusion**. A simulation may
reproduce an implication without supplying evidence for its assumptions.

| Result | Handwritten proof | Lean status | Empirical status |
|---|---|---|---|
| Fixed-factor population closed form | Below | Natural-number version checked | No empirical claim |
| Neutral growth preserves relative share | Below | Cross-product version checked | No empirical claim |
| Higher constant growth improves relative share | Below | Finite-time cross-product version checked | Growth advantage assumed |
| Constant growth advantage causes asymptotic fixation | Below | Real-valued limit not formalized | No empirical claim |
| Cost-benefit boundary | Below | Integer-scaled algebra checked | Costs and benefits assumed |
| Identical policies can conceal distinct goal labels | Below | Deterministic version checked | Does not establish meaningful goal persistence |
| Repeated-game coordination threshold | Below | Payoff facts and cleared inequality checked | Infinite-game equilibrium argument is handwritten |
| Investment conservation and monotonicity | Below | Conditional one-step resource facts checked | No empirical claim |
| Uncapped recurring-purpose cost | Below | Feasible pathwise induction and cumulative floor checked | Optimized-value application is handwritten |
| Purpose from otherwise discarded resources | Below | Conditional storage-surplus identity checked | Fixed bottleneck is an assumption |
| Exact investment frontier | Below and in protocol | Python optimizer is not Lean-verified | Finite deterministic model only |

See [`formal/README.md`](../formal/README.md) for the exact compiler, theorem
inventory, source hashes, and axiom audit. These are elementary starting results;
no novelty claim is made for them.

## 1. Fixed-factor selection

### Assumptions

There are two types, `L` and `G`, with nonnegative initial weights `L_0` and `G_0`
and positive total initial weight. For statements about an interior share,
both initial weights must be positive.
Type names do not affect the equations. They may be interpreted as organizational
types or resource shares; this interpretation is a modeling choice.

Their growth factors `w_L` and `w_G` are fixed and strictly positive. There is no
entry, mutation, migration, frequency dependence, or change in growth technology.
The model does not itself optimize either type's investment decisions.

For G, let $r,c,b$ be rates per period relative to the same initial stock for that period. Then $w_G=1+r-c+b$ is dimensionless and $R_{t+1}=R_t w_G$. For example, $50 \times 1.05=52.5$ resource units.

The weights follow

$$
L_{t+1}=w_L L_t,\qquad G_{t+1}=w_G G_t.
$$

The share of type `L` is

$$
p_t=\frac{L_t}{L_t+G_t}.
$$

### Proposition 1: closed form

For every nonnegative integer `t`,

$$
L_t=L_0w_L^t,\qquad G_t=G_0w_G^t.
$$

**Proof.** At `t=0`, each multiplier is raised to zero and the expression equals
the initial weight. If the expression holds at `t`, multiplying it by the growth
factor gives the expression at `t+1`. Induction proves the claim. The natural-
number version is `population_closed_form` in Lean.

Substitution gives the recurrence used by the numerical model:

$$
p_{t+1}=\frac{p_tw_L}{p_tw_L+(1-p_t)w_G}.
$$

For `0<p_0<1`, the odds have the particularly transparent form

$$
\frac{p_t}{1-p_t}
=\frac{p_0}{1-p_0}\left(\frac{w_L}{w_G}\right)^t.
$$

This equality is an algebraic consequence of the two closed forms. It separates
initial conditions from relative growth.

### Proposition 2: neutrality

If `w_L=w_G`, then `p_t=p_0` for every `t`.

**Proof.** The common positive factor `w_L^t` cancels from the numerator and
denominator of the share. Lean verifies the division-free identity

$$
\mathrm{population}(x,w,t)y
=\mathrm{population}(y,w,t)x.
$$

When the initial weights and multiplier are positive, this identity expresses
the same preservation of relative weight.

### Proposition 3: finite advantage and asymptotic fixation

Assume `0<p_0<1`. If `w_L>w_G`, then `p_t` strictly increases and tends
to one. If `w_L<w_G`, then `p_t` strictly decreases and tends to zero.

**Proof.** For the first case, rewrite the share as

$$
p_t=\frac{1}{1+\frac{1-p_0}{p_0}(w_G/w_L)^t}.
$$

The ratio `w_G/w_L` lies strictly between zero and one, so its powers decrease
to zero. The denominator therefore decreases to one. The second case follows
by exchanging the type names.

Lean verifies the finite-time natural-number growth and cross-product
comparisons, including `faster_growth_improves_relative_weight` and
`higher_growth_increases_share`. The geometric limit over the real numbers is
currently a **handwritten proof**, not a Lean theorem in this repository.

At `p_0=0` or `p_0=1`, the share stays at that boundary. A type absent from the
population cannot reappear in a model that excludes entry and mutation.

### Why natural-number multipliers can represent rational cases

Suppose positive rational growth factors have a common denominator:

$$
w_L=a/d,\qquad w_G=b/d,
$$

where `a,b,d` are positive integers. Express the initial weights with a common
positive denominator as well: `L_0=x/s` and `G_0=y/s`.
Then the weight pair at round `t` is

$$
\left(\frac{xa^t}{sd^t},\frac{yb^t}{sd^t}\right).
$$

The positive common denominator cancels from normalized shares. Thus the
integer pair `(x*a^t, y*b^t)` gives exactly the same shares, even when the actual
growth factors are below one. This bridge is a handwritten argument. The Lean
files deliberately avoid using truncated natural-number division as if it were
rational division.

## 2. The cost-benefit boundary

Write the fixed growth factors as

$$
w_L=1+r,\qquad w_G=1+r-c+b,
$$

and require both factors to be positive. The growth factors are dimensionless
multipliers per round. Here `r`, `c`, and `b` are per-round rates: `c` reduces
the growth factor for pursuing the alternative purpose and `b` offsets it.
If the weights represent wealth, monetary costs and benefits cannot be
added directly to these multipliers; they must first be expressed relative
to a specified wealth base. In a substantive application we would normally
require `c,b>=0` and explain how the costs and benefits arise.

The difference is exactly

$$
w_G-w_L=b-c.
$$

Consequently, for an interior initial share:

| Assumption | Conclusion within this model |
|---|---|
| `c>b` | `L` has the higher growth factor and gains relative share. |
| `c=b` | The two types preserve their relative shares. |
| `c<b` | `G` has the higher growth factor and gains relative share. |

The integer-scaled algebraic comparisons are formally checked. Together with
the constant-factor selection results, they identify a boundary under the
model's assumptions.

**Interpretive limit:** a positive `b` is an input to the baseline model. Giving
purpose-oriented agents an exogenous benefit does not establish that such a
benefit exists, that competitors cannot copy it, or that cooperation creates it.
The research must eventually derive `b` and `c` from agents' best responses in a
shared environment. Both types must have access to maintenance, cooperation,
research, and strategic adaptation.

The cost must also recur in the assumed manner. A one-time expenditure is not
equivalent to a permanently reduced growth factor.

## 3. Time-varying advantage: an important boundary

This extension is currently analytical; it is not among the Lean theorems.
If growth factors vary by round but remain positive, then

$$
\log\frac{p_t}{1-p_t}
=\log\frac{p_0}{1-p_0}
+\sum_{k=0}^{t-1}\log\frac{w_{L,k}}{w_{G,k}}.
$$

Therefore `p_t` tends to one **if and only if** the accumulated log growth
advantage tends to positive infinity, assuming an interior initial share.

Merely having a positive advantage in every round is insufficient. For example,
take `p_0=1/2` and

$$
\frac{w_{L,k}}{w_{G,k}}=\exp(2^{-(k+1)}).
$$

Every round favors `L`, but the accumulated log advantage tends to one. Its share
therefore tends to `e/(1+e)`, approximately `0.731`, rather than one. This
illustrates why a claim about eventual elimination needs stronger conditions
than a sequence of positive but shrinking advantages.

## 4. Identical policies and distinct goals

Consider a deterministic state transition `T(s,a)`, an initial state `s_0`, and
two state-dependent policies `pi_A` and `pi_B` satisfying
`pi_A(s)=pi_B(s)` for every state.

### Proposition 4: equal trajectories

The agents produce the same state after every finite number of rounds, and
therefore the same value of every common state-based fitness measure.

**Proof.** The initial states are equal. If the states are equal at round `t`,
the policies select equal actions, so the common transition function returns
equal next states. Induction establishes equal trajectories. Applying the same
fitness function preserves equality. These claims are checked in Lean as
`same_policy_same_trajectory` and `same_policy_same_fitness`.

The file also constructs two different Boolean goal labels attached to the
same policy. They yield identical observable trajectories. This is a precise
non-identification example: behavior alone in that environment does not recover
a unique label.

**Interpretive limit:** a label is not a demonstrated terminal preference. This
example does not show that an agent can repeatedly sacrifice growth for another
purpose and remain competitive. The stronger research target requires both
consequential choices and competitive persistence. A competent intelligence
optimizer must also be allowed to make cooperative or cautious choices whenever
they improve its own long-term objective.

## 5. A repeated coordination game

The following numerical payoffs are illustrative assumptions, not measured data.
The first entry is the row player's payoff.

| | Other coordinates | Other races |
|---|---:|---:|
| Coordinate | `(3,3)` | `(0,5)` |
| Race | `(5,0)` | `(1,1)` |

Racing strictly dominates coordinating in a single round: `5>3` against a
coordinator and `1>0` against a racer. Nevertheless each player prefers mutual
coordination to mutual racing, since `3>1`. These payoff comparisons are checked
in Lean.

Now suppose the same players interact indefinitely with common discount
`0<=delta<1`, perfect public observation, and discounted-sum preferences.
Consider the strategy: coordinate while neither player has raced; after any
race, race forever.

On a cooperative history, staying with the strategy gives

$$
V_C=\frac{3}{1-\delta}.
$$

A first deviation gives five now, followed by one per future round:

$$
V_D=5+\frac{\delta}{1-\delta}.
$$

Thus cooperation is an optimal response on cooperative histories when

$$
\frac{3}{1-\delta}\ge5+\frac{\delta}{1-\delta}
\quad\Longleftrightarrow\quad
\delta\ge\frac12.
$$

After punishment has begun, racing is an optimal response in each round by the
one-shot payoff comparison. On a cooperative history, any deviating strategy
either never first defects or first defects at a finite round; the displayed
inequality compares the continuation values at that first defection. Hence no
unilateral continuation deviation improves payoff when `delta>=1/2`. This is a
handwritten subgame-perfect-equilibrium argument for the specified game.

For a rational discount `delta=p/q`, with `0<=p<q` and `q>0`, clearing positive
denominators yields

$$
5q\le3q+4p\quad\Longleftrightarrow\quad q\le2p.
$$

Lean checks this exact arithmetic boundary as `grim_trigger_boundary`. It does
not yet contain the infinite game, its strategy spaces, geometric-series
semantics, or a formal subgame-perfection theorem.

**Interpretive limit:** equilibrium existence does not predict equilibrium
selection. Imperfect observation, limited horizons, entry, exit, enforcement
costs, or different objectives change the problem. The game also does not
establish that an agent's terminal goal changes.

## 6. Chosen investment and the cost of recurring purpose

The [investment protocol](investment-model.md) replaces the assumed growth-factor cost with an explicit finite allocation problem. Its arithmetic is exact over nonnegative integers. This is a deterministic planner problem, not an interacting competitive game.

Let $\Pi(q,\kappa)$ be the feasible paths satisfying $g_t\ge q$ in every round and $k_T\ge\kappa$. When this set is nonempty, define

$$
V(q,\kappa)=\max_{\pi\in\Pi(q,\kappa)}r_T(\pi),
\qquad C(q,\kappa)=V(0,\kappa)-V(q,\kappa).
$$

Every comparison holds $\kappa$ fixed. The resource-optimal $q=0$ endpoint supplies the displayed reference capability, with capability maximized among resource ties.

### Proposition 5: tightening the goal requirement cannot improve the resource optimum

If $q_2\ge q_1$ and both constrained sets are nonempty, then

$$
V(q_2,\kappa)\le V(q_1,\kappa).
$$

**Handwritten proof.** Every path satisfying the stronger recurring requirement also satisfies the weaker one. Thus $\Pi(q_2,\kappa)\subseteq\Pi(q_1,\kappa)$. Maximizing the same function over a subset cannot increase its value. This optimizer-set theorem is not a Lean declaration in the current package.

In particular, $C(q,\kappa)\ge0$. A negative computed cost would be a correctness problem or a change in the comparison criterion, not a discovery that the constrained planner beats its own unrestricted optimum.

Zero cost occurs exactly when a resource-optimal path also meets the recurring goal requirement and common capability floor. This equivalence presumes the finite feasible optima exist.

### Proposition 6: reducing spending to the floor is sufficient

For the current dynamics, a path spending $g_t\ge q$ can be replaced by a path spending exactly $q$ and following the same research schedule, with identical capability and weakly more resources at every date.

**Handwritten induction.** Begin from the same state. At a given date, common research implies common capability and income. More available resources and a lower goal bill preserve affordability. Subtracting the lower bill and applying the same monotone storage clipping gives weakly more next resources. Research yields identical next capability, so the argument repeats.

Lean checks the one-step resource/affordability fact as **investment_lower_goal_preserves_feasibility_and_resources**. The full capped-path induction, capability bridge, and optimizer reduction remain handwritten.

This reduction would generally fail if spending changed income, partners, or future opportunities. Those effects must be modeled before using it in a cooperation extension.

### Proposition 7: exact uncapped path cost and an optimized lower bound

For a feasible path with unbounded storage, keep its research schedule and remove goal expenditure. Common research yields common income and research expenses. The comparison path is feasible and satisfies

$$
r^0_T=r^G_T+\sum_{t=0}^{T-1}g_t.
$$

If every $g_t\ge q$, then

$$
r^0_T-r^G_T\ge Tq.
$$

**Proof.** The one-round gap increases by exactly $g_t$; induction sums the gap over the horizon. Explicit affordability prevents natural-number subtraction from concealing an impossible action. The new Lean file checks the full uncapped path induction, feasibility of the zero-goal comparison, and the cumulative floor bound.

Apply this construction to a maximizing constrained path. It meets the same terminal capability floor because research is unchanged. The unrestricted optimizer is at least as good as this feasible comparison path, so

$$
V(0,\kappa)-V(q,\kappa)\ge Tq.
$$

The final optimizer argument is handwritten. The Lean package verifies the pathwise premises and bound; it does not prove that the Python dynamic program computes the optimum.

The inequality can be strict: recurring spending may also delay productive research. Equality is possible when the same research schedule stays optimal and affordable.

### Proposition 8: spending otherwise discarded resources can leave the state unchanged

Write $e=m+cn$ for maintenance plus the chosen research bill. If

$$
M+e+g\le r+y,
$$

then both the goal-spending and zero-goal paths fill storage to $M$, with the same research action and next capability. Their discarded amounts differ by exactly $g$.

This arithmetic identity is checked by **investment_goal_from_surplus_changes_only_discarded**. It locates the source of a zero-cost tie: the spending replaces a loss imposed by the storage ceiling.

It does not establish that the ceiling is technologically unavoidable. It also does not establish survival despite a positive net competitive cost.

### Why the finite computation is exact within its domain

At each time, enumerate every affordable research action under the stated limits. For paths with $g=q$, time and the resource/capability state determine all remaining transitions. Merging identical states therefore loses no achievable future endpoint; a deterministic action sequence is kept as a witness.

At the end, remove only resource/capability outcomes dominated by another feasible outcome. Proposition 6 ensures that a path with larger spending cannot add an undominated resource/capability outcome.

This is a handwritten correctness argument and is checked against an independently implemented exhaustive oracle on small cases. It is not a machine-checked proof of Python, a verification of general goal-dependent dynamics, or a claim that truncated searches are exact.


## 7. What remains to be demonstrated

The allocation models solve finite tradeoffs between resources, capability and goal expenditure. Spending can replace otherwise discarded output at a fixed storage ceiling. The [removable-storage model](removable-storage-model.md) lets both policies pay to expand the ceiling and reoptimizes the comparison. The commitment, renewal and verification games already allow rivals to imitate or deviate.

The [dated research update](current-results.md) follows finite games from credit and private filing to the final tender. In the regular no-credit CP126 market, a new argument bounds a fresh founder's chance of its own receipt. Its first paid sale must occur within two dates. Two disjoint founding cohorts can take enough receipts to force eventual exit of any particular seller. The probability bound is conditional on sequential capacity best responses with fair tickets and limited working funds. Five Lean integer lemmas check budget steps. The strategic incentive and survival argument are handwritten. [Theorem, controls and literature](continuing-market-receipt-bound.md) · [Funded-credit extension](funded-input-credit.md)

A third-date receipt under input credit can generate zero material continuation value. Bounding that value recovers positive probabilities of two distinct early rival receipts, which suffice for almost-sure exit of the original tag. The weight-3 free-add-on control has an exact late payoff of 27/16. Its two-window incentive bound is inconclusive. [Proof, exact cases and five additional local Lean lemmas](funded-input-credit.md)

These proofs provide checked foundations for that work. They do not justify a
claim that Land has already been proved right or wrong. The philosophical
motivation comes from Land's
[*Against Orthogonality*](https://endchan.org/.media/a65c7f6237d1b69dd98a0ec66e0179e5-applicationpdf.pdf)
and should be compared with Bostrom's separate claims about possible goals and
instrumental convergence in
[*The Superintelligent Will*](https://nickbostrom.com/superintelligentwill.pdf).

## Financed equipment and missed payments

A one-unit equipment loan breaks the input-only upper bound on the discounted value of two receipt-free opening dates. Under an infinite sequence of prescribed funded floor bids, the probability of exit over any five dates is at least 1/16 at cap 4 and over any nine dates at least 1/128 at cap 8. The proof uses the tag’s cash drain and fair tickets. Establishing analogous probabilities under optimizing rivals is open. [Argument and assumptions](pre-award-equipment-credit.md#what-happens-to-the-exit-argument) · [Local Lean lemmas](../formal/continuing_review/PreAwardEquipment.lean)
