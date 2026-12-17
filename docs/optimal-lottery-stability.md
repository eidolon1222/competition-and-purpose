# CP316: Every exact optimum is unique, but near-optimal lotteries can differ

**Finite synthetic result.** Each of the 128 CP315 rows has exactly
one training-score-maximizing distribution on the same 21 eligible
pairs. The reported training optimum isn't hiding alternate
score-tied lotteries in these cases. Near that optimum, the
room to use other pairs depends strongly on the case and the
allowed score loss.

## Exact optimal face

[Registration](../configs/optimal-lottery-stability.json) keeps
all of [CP315](sparse-price-certificates.md)'s 128 rows, pooled
and subgroup mean constraints, union draw-risk constraint,
candidate affordability cap 3, and two original held structures.
It does not use held outcomes or cost to choose a policy.

A candidate's slack is how far below the dual score ceiling it
sits. For a feasible lottery, the shortfall from the optimum
equals its expected candidate slack plus the total priced unused
cap. All terms are nonnegative. At zero shortfall, only
zero-slack pairs can carry positive probability and each
positively priced cap is met exactly. We solve the full weight
interval on the remaining pairs, retaining all other caps.
Sixty rows have one tight pair; the other 68 have two, but
their feasible optimal intervals collapse to a point. Every
unique mass agrees with the CP315 witness.

## Near-optimal bounds

Allow a shortfall of `delta` in synthetic training recovery
credits. If the smallest positive candidate slack is `m`, mass
outside the tight roster cannot exceed `min(1, delta/m)`.
Positive price `lambda` also bounds unused cap by
`delta/lambda`. The table gives universal bounds and feasible
witnesses, not a claim that every bound is sharp.

| Allowable score loss | Outside-tight bound range | Rows attaining that bound on a tested ray |
|---:|---:|---:|
| 0 | 0 | 128 |
| 1 | 5/1206 to 1/14 | 52 |
| 5 | 25/1206 to 5/14 | 52 |

No outside-mass bound reached the trivial 100% in these cases.
In 40 of the 68 one-price rows, the priced-unused-cap bound is
strictly tighter than the trivial cap-minus-minimum bound for
each tested tolerance. The clipped unused-cap bound is attained
on a tested ray in all 68 one-price rows at each tolerance.
The 60 unpriced rows have no such priced constraint.

**Worked example.** With paired folds, surcharge 6, allowance 46
and chance cap 1/10, the unique exact optimizer uses [6, 9] at
1/10 and [9, 12] otherwise. The smallest positive slack is 14.
Giving up five training credits permits at most 5/14, about 36%,
outside those two pairs. The tested rays exhibit 25/209, about
12%, but do not reach the 36% ceiling. Independently, the priced
unused-risk cap is at most 5/278, and a tested ray attains it.
These are different quantities.

## Verification and limits

The [archive](../studies/archives/competition-purpose-cp316-optimal-lottery-stability.zip)
rechecks 2,688 exact candidate slacks against CP315 and retains
all 8,064 ray endpoints with their gap terms, independent checks,
and synthetic tie, infeasible and vacuous controls. Each ray
starts at the CP315 optimum and adds weight on one candidate.
Its witness can use up to three candidates. The best tested
ray is a feasible lower bound on possible departure, not
exhaustive over the full probability simplex.

Lean checks the scaled-integer gap identity given expanded bill
identities, and checks that nonnegative terms imply the stated
mass and budget bounds. It does not prove a refinement of the
Python calculation. The results only cover the specified modeled
scores, caps and menu: uniqueness in training is not empirical
robustness, a welfare conclusion or a new held performance result.
In particular a near-optimal score need not imply near-identical
held behavior or costs.

[Next: sharpen the outside-mass bounds where a gap remains](../prompts/316-next-research-step.md).
