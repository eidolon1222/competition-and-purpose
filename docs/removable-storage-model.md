# Removable storage: protocol for increment 002

**Claim ID CP-A02.** When does a positive recurring goal floor permit the
same terminal resources at the reference capability after everyone gets
an optional storage upgrade? The strongest objection is that the original
zero-cost result forced both planners to discard surplus. A competent
reference can exploit any profitable expansion. Even a surviving tie may
reflect short horizons, high prices, or residual capacity limits, not
genuinely costly purpose surviving selection.

## Design recorded before the main results

Opening resources 4, initial capability and capability cap 1, income 2,
maintenance 1, initial storage cap 4. Cross horizons {2,4,6,8}, goal floors
{0,1,2}, prices {0,1,2,4,6} and added capacities {4,8}. Include one no-offer
control per horizon/floor: 120 offer and 12 control cells. This is a finite
design grid, not a statistical sample. Both policies inherit identical
production, foresight, ordinary actions, upgrade terms and initial state.
Reference selection maximizes terminal resources, then capability among ties.
Within each physical case every floor uses the same q=0 reference capability.

Earn income, pay maintenance, then choose research, goal expenditure and
whether to buy. All payments must be affordable together. The purchase
cost is paid now and the old cap still clips this round's remainder.
The new cap starts next round as an addition to the otherwise applicable
finite storage schedule. There is no resale, credit, interest, production
bonus or repeat purchase. At a fixed DP layer purchase status distinguishes
states with otherwise identical resources and capability. The past
purchase date remains in the witness, but gives no extra options once the
upgrade is active. Preserve the original research tie break; after it,
prefer declining, then an earlier purchase date. Retain purchase and
decline alternatives to separate infeasible, inferior, tied and useful
offers. A selected witness is not a behavioral prediction.

### Why minimum goal spending suffices

Take a feasible schedule meeting the constant floor q each round. Follow
the same purchases and research, replacing the original goal payments by
q. Induct on time: opening resources are at least as high, capability
and purchase status are equal, so income, prices and the applicable cap
agree. Shared payments remain affordable. Subtracting a weakly smaller
goal payment leaves weakly more before clipping, which is monotone at
the common cap. The next state preserves the induction. This preserves
feasibility and weakly improves resources at identical capability. It
does not preserve expenditure above q or establish anyone's preferences.

### Independent closed-form check

Let s be income less maintenance, d=s−q≥0, and the store open the
purchase round at the old fixed cap M. With affordable price P≤M+d,
after purchase and clipping the balance is min(M,M+d−P), equivalently
M−max(0,P−d). With L subsequent rounds, each adding d under fixed
expanded cap M+Δ, the terminal balance is:

    M + min(Δ, L*d − max(0,P−d)).

Declining yields M under these conditions. For Δ>0, strict improvement
requires and is implied by L*d>max(0,P−d). Equality ties; less future
surplus loses. A last-round purchase cannot strictly improve this
endpoint. If Δ is small, it bounds the gain. The formula is not a legal
witness for an unaffordable P, q>s, changing base caps or productive
research. It is not a proof of the Python optimizer.

Example: M=4, d=1, P=2 and Δ=4 gives 3 after purchase. One remaining
round restores 4, a tie; three remaining rounds give 6, a gain of 2.
If q=1 and s=1, the exact same price cannot be recovered because d=0.
The outcome follows from remaining surplus, not from restricted access
to the upgrade technology.

## Prior work and limits

[Roijers et al.](https://roijers.info/pub/roijers13a.pdf) and
[Li, Ju and Shroff](https://proceedings.iclr.cc/paper_files/paper/2025/hash/f8290ccc2905538be1a7f7914ccef629-Abstract-Conference.html)
place Pareto methods in established multiobjective decision research.
[McDonald and Siegel](https://www.nber.org/papers/w1019) study investment
timing with stochastic benefits and costs; our optional timing is
deterministic, with no information revelation. No novel algorithm or
general investment theorem is claimed.

No agents compete here. Resource cost is not observed fitness, and the
capability state is not a cognitive test. Neither the finite outputs nor
their Lean accounting lemmas establish empirical evidence, a general
counterexample to Land, or enduring cooperation.

## Amendment log

2026-12-06, 10:13 UTC: full grid and objection recorded before outcomes,
starting from 72f207e6ebd9c488c1039bc4bad9cbb300444e25. The no-upgrade
model remained unchanged; the new experiment uses next-round activation.
