# CP153: when either entrant can take the other's place

**Exact finite model and analytic boundary, 11 December 2026.**
When both entrants can revise their H3 bids, the model can support
**either one bidding while the other retires**. At a 50% chance of
a later funded order and an owner-payout weight of 19/20, this is true
when the second entrant is material. If the second entrant instead
values the add-on, the only supported pair at the same parameters is
the first entrant retiring and the second entering with the extra work.
The comparison is over response sets, not a prediction of which pair
is played.

## Same opportunities and one shared later tender

The [prospective registration](../configs/joint-entry-cash-response.json)
pins [CP152](early-purpose-reoptimization.md). Hold both prior H1
declarations, H1 paid to f1, and H2 paid to f2. At H3 f1 has 2 cash
and no kit, f2 has 3 cash and its kit's last date, old tag withdraws,
and f3 offers and completes funded base at the floor. f1 and f2
simultaneously have their full seven and ten feasible H3 choices.
Purposive and material objectives face the same menus at the same
state. Quotes at 4 are admissible, but cannot beat f3 at 3. A selected
failure returns escrow without selecting a runner-up.

The two entrants can wait or retire on the low-demand date L if
active. They know the common p (probability the next order is funded)
before H3 and L, not its realization until H5. At that last tender
both can use their full lawful menus, with the same seeded f5 in
both arms (floor/base if funded, wait if dry), other survivors held
at waiting, no credit. The date payoff is closing capacity plus
w times **own paid** add-on plus λ times **actual owner payout**.
Use common discount 3/4. The two weights 0 and 3 never change what
is feasible. No invented distributions from retained firm cash.

The shared H5 award matters, so the calculation checks both entrants'
joint L and H5 choices on the **same ticket**, rather than assuming
two individually optimal bids can each be paid. In this history only,
f1 never has more than 1 cash or any remaining kit after L. Its best
paid H3 path buys a kit, does base at 3, closes H3 with 2 and a last
kit date, then pays 1 more while the kit expires. It thus cannot
both buy another kit and finance base at H5. Owning a one-unit
wallet can still permit buying the kit alone, not a funded bid.
Both owners' L and H5 action payoffs remain invariant to the other
one's simultaneous continuation choice on every tested ticket.
This establishes separability for this reachable subtree, not a
general assertion about sharing funded tenders.

## Exact pure support

Below the relevant cutoff, each entrant strictly prefers bidding;
at equality both bidding and retiring are supported; above it
retirement wins. f1 only uses floor/base; f2's floor work is base at
w=0 and the paid extra at w=3. f1's own weight cannot affect these
payoffs because it cannot afford an add-on on any reached date.

| Entrant | Against the other's floor | Against the other's retirement |
| --- | ---: | ---: |
| f1, either weight | 8/9 | 8/5 |
| f2, material | (56+27p)/(108+36p) | 1 |
| f2, costly purpose | 4/3 | 16/7 |

In detail, let a3 and a2 be the f1 cutoffs and b3 and b2 the f2 cutoffs
in those columns. Let B mean the entrant's own optimum floor work
and R mean retirement. The complete pure correspondence is:

| H3 pair | Condition |
| --- | --- |
| (B, B) | λ ≤ min(a3,b3) |
| (B, R) | b3 ≤ λ ≤ a2 |
| (R, B) | a3 ≤ λ ≤ b2 |
| (R, R) | λ ≥ max(a2,b2) |

All inequalities are inclusive. These are conditions for both
entrants' responses at once, not four mutually exclusive bins.
For every p from 0 to 1, the two opposite replacement pairs
coexist when λ is in **[8/9, 1]** for material f2, and **[4/3, 8/5]**
for purpose f2. There are also exact endpoint ties outside those
intervals. Even both retiring does not mean market shutdown: held
f3 still bids.

**Worked example.** At p=1/2, λ=19/20, if f2 bids floor/base, f1
gets a one-in-three chance to earn capacity and later payout. That
is score **217/240**, less than the **19/20** from retiring.
If f2 retires, f1 can bid against f3 alone, yielding **217/160**,
more than retirement. For material f2, bidding against f1's floor
scores **73/48**, below its immediate exit payout score **19/10**;
if f1 retires, its floor/base score becomes **77/40**, above that
payout. Hence either entrant may be the only one of the two bidding.
At the same parameters purpose-weighted f2 bids the add-on even
if f1 is at the floor, so only f1 retiring and f2 bidding survives.

## Why the boundaries hold beyond the check grid

For a paid f1 base ticket the capacity score is 2 and the best later
payout is 1 on L; H5 cannot add value. Its floor score is `(2+3λ/4)/n`
against immediate retirement λ, with n=3 if f2 also offers at
the floor (even if it would fail) or n=2 otherwise. Other f1
choices score zero. For f2, the n=3 condition exactly reproduces
CP152. Without f1 at the floor, n=2 and a floor delivery scores
`[1+w·addon+(3/4)V_paid+(n−1)(3/4)λ]/n`. A nonpaid plan scores only
`3λ/4` while retirement scores `2λ`.

Material f2's paid-base L continuation strictly dominates its
paid-add-on continuation. At λ=1 the post-base firm retires
on L rather than waiting, so the floor/base score `1/2+3λ/2`
ties `2λ`. Purpose f2's add-on strictly dominates base whenever
it can beat retirement: up to λ=3/2 the advantage of base in
L continuation is at most 13/4, and from 3/2 to 16/7 it is λ
because both L continuations retire. Both bounds are less than 4;
after H3 discount the advantage cannot offset the paid add-on's
3 goal units. At λ=16/7, the post-add-on firm retires on L, so
floor/add's score `2+9λ/8` ties `2λ`. Continuous nonretirement
payoff pieces have slopes at most 3/2, below 2 for immediate
retirement, ruling out recrossing. This is a finite-model analytic
check, not extrapolation from anchors.

## Evidence and limits

- **Finite model:** exact CP152 replay and all 125 fixed-f1 H3
  valuations reproduced. Then 5,250 fresh book calls keep 236
  H3 tickets, 854 joint L profiles and 4,000 later tickets, with
  48 and 112 selected refunds on H3/H5. A separate wallet solver
  agrees on all 70 payoff pairs and pure supports at 300 exact
  parameter cells, including equality controls. An independent
  mathematical review checks the continuous argument.
- **Formal:** six audited Lean 4.19.0 declarations check local kit
  financing, scaled cutoffs, coexistence examples and slope
  arithmetic. They do not prove the simulator, equilibrium of
  earlier play or a real-world claim.

The strongest objection is that f3 still acts by rule and H5
separability depends on f1's cash constraint. A later charged or
subsidized rival could invalidate the guard. Neither purpose
preferences nor future order probabilities were estimated, and pure
support is not observed play, lasting survival, or a verdict on Land.
[Next task](../prompts/153-next-research-step.md).

Reproduce with `python3 studies/verify.py manifest`, both Python
archive shards (`python3 studies/verify.py python --archive-shard early`
and `python3 studies/verify.py python --archive-shard late`),
`python3 formal/verify.py`, and `python3 studies/verify.py lean`.
