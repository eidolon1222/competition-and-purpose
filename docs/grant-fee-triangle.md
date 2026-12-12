# CP207: Opening price 3 holds across the joint grant and exit-fee range

**Result.** In this model, all three opening sellers bid 3 at the
unique strict pure profile for every grant probability from 0 to 1
and every cash-one exit fee from 0 to 1/6. The middle seller offers
base service under material scoring and extra service under purpose
scoring. Jointly varying the fee and grant probability does change
when the paid material base seller waits, and who gets the final
paid award, even though it does not change opening prices.

## Same cash and information, two parameters

This closes the joint range between [CP205](cash-one-refusal.md)
laws B and C. Only the H5 exit fee x after explicit buyer refusal
at cash B=1 varies with the common grant odds p. B=0 remains dry
at fee 1/6; B=3 or 4 remains open. The charge is 1. Grant
authorization is 0 or 3, revealed after L but before H5. All 69
named H3 receipts, 552 L routes, both grant branches, 45 opening
profiles and both objective weights remain. No positive B1 sale
can clear at price 3 or 4. A seller can be charged only for a
voluntary H5 exit, up to positive post-service cash. The 118 pure
B1 H5 labels are invariant across x, as checked in
[CP206](cash-one-fee-line.md). Exit transfers are not service
payments.

The varied fee applies to B1 only under G=0. Substituting
**t = (1−p)x** turns all mover payoffs into affine forms in p and
t and maps the rectangle to the exact triangle with vertices
(0,0), (1,0), and (0,1/6). At p<1 the inverse is x=t/(1−p).
At p=1 the realized outcomes agree for all x; this does not
identify the ledger of the conditional no-grant branch, which
has zero chance and can still have an x-dependent fee.

## Exact coverage of the full triangle

| Objective | Interior polygons | Open edge segments | Vertices | Minimum strict H3 loss |
| --- | ---: | ---: | ---: | ---: |
| Material | 3 | 8 | 6 | 1/5 |
| Purpose | 5 | 14 | 10 | 331/640 |

There are 46 total relative-open cells including all boundary
faces. Material L lines are 2−3p+6t=0 (36 edges) and 3−4p=0
(56). Purpose L lines are 32−213p+96t=0 (36),
48−229p=0 (32) and 3−4p=0 (24). The only additional active
H3 cut is off-path in the purpose arm, 560−591p+576t=0. On the
relevant region it compares f2's extra4 to base3 when one outer
seller bids 4 and the other waits (profiles 17/26 and 31/40).
It changes that comparison, not the opening equilibrium.

Each cell retains its complete feasible L profiles and their
whole score vectors. The H3 lottery combines one compatible
continuation per named award; it does not splice different
versions of the same source payoff vector. At each H3 cell,
all eight directed deviations are tested (not just alternatives
to price 3), including weak ties. All L subgames have pure support;
both objectives have exactly one strict H3 profile that survives
every compatible pure continuation. The smallest H3 losses
include limits on open faces and exact edge and point values.

The polygon solver independently checks incidence and triangle
area; an independent literal solver uses a vertical decomposition
with 62 faces and verifies all 46 published cells, their
representatives and the signs at their vertices. Both CP205
fee boundaries and the CP206 fixed-p line are reproduced, with
36 base-cell and 40 refined-cell controls, including actual
payment and cash outcomes.

## Worked case: the opening bids stay put, the final recipient changes

For material receipt 1, keep rivals' L labels at retire. The
paid base seller f2 waits exactly when the relevant
wait-minus-retire score is positive:

    -1/5 + (3/10)p - (3/5)t.

In the original variables the tie is at
**p = (2/3 + 2x)/(1 + 2x)**. Raising x from zero to 1/6 moves
the cutoff from 2/3 to 3/4. The interior test x=1/14 gives
p=17/24 and t=1/48. On the exact tie, both actions are supported.
Below the grant cutoff f2 retires at L, and fresh f5's paid
probability is p. Above it f2 stays, and on this one H3 receipt
it splits the funded award with f5. Weighting all three actual
H3 award receipts gives f5 paid probability 5p/6. At the tie
these two probabilities are attainable pure alternatives, not a
continuous range.

| Material L choice at p=17/24 and x=1/14 | Fresh f5 paid probability | Expected B1 exit fee | Expected B1 owner payout |
| --- | ---: | ---: | ---: |
| Wait | 85/144 | 1/36 | 3/4 |
| Retire | 17/24 | 1/48 | 9/16 |

The fee and payout columns already incorporate the chance of no
grant, 7/24. They travel with their own continuation choice,
not as independent intervals. Purpose fresh f5 is paid with
probability p. Both objectives always have H5 payment probability
p on the pure opening support and no H5 paid extra. H3 paid extra
is still 0 for material and 1/3 for purpose. The code keeps
overall paid service, the specific recipient and exit cash
separate.

## Evidence and limits

- **Machine-checked:** eight Lean 4.19.0 declarations check
  scaled triangle bounds, zero mass, worked thresholds, cash
  arithmetic and incidence counts. Lean does not prove execution
  of the full game or anything about actual procurement.
- **Exact model computation:** immutable matched bank replay plus
  independent geometry, payoffs and physical outcome certificate,
  with 4,256 inherited native calls and 1,700,856 counted
  operations. The continuing result is conditional on the specified
  game, not on arbitrary cash or information rules.
- **No new empirical evidence or novelty claim:** the strongest
  objection is that the cash lock, grant timing, fee and finite
  menus are stipulated. There are no observed grant odds here.
  The result excludes mixed equilibria, population selection,
  and causal conclusions about suppliers or Land's argument.

[Replay archive](../studies/archives/competition-purpose-cp207-grant-fee-triangle.zip)
and [next executable task](../prompts/207-next-research-step.md).
