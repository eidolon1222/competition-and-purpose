# CP225 | Occasional naming changes the menu of settlements

**Result inside the model.** Occasional naming and matched
anonymous labels give exactly the same attainable outcomes at
each of four tested announcement rates. The *rate* still matters.
Increasing it can remove settlements as well as add them, even
though the opening bids and full opening score sets do not change.

## Matched public switch

The underlying high-cash slot is uniformly drawn after the actual
paid award, before a grant. A separate public switch is independent
of the slot, award and grant. With probability rho it is on; otherwise
it reveals only whether the paid winner can buy. When on, one
policy reveals the actual slot and the other reveals eligibility
plus a matched anonymous token as in
[CP224](anonymous-verification-labels.md). The anonymous token
reproduces public label weights, not the physical slot. Neither
policy supplies an extra private cue. The physical cash, allowed
payer, notice law and provider price are unchanged.

All four switch rates (0, 1/3, 2/3, 1) are compared at prices
0, 1/12, 17/192 and 7/64 and both objectives. A switch branch
with zero probability gives no additional choice. At rho=0
the public game is CP223 eligibility-only. At rho=1 it is CP224
named/matched. At interior rates, separate pure continuations
can depend on the observable switch even at unchanged eligibility.

## Worked case: more disclosure, fewer attainable settlements

At price 1/12 and material weight, a material f2 winner still
buys if it sees a blank and is eligible. Opening purchase mass
remains 1/36, provider receipt 1/432 and expected retained f2
cash 107/432 in every arm. The two ineligible slots jointly
have probability 2/3 conditional on that winner. With the switch
on at rate 1/3, their named labels each have mass 1/9 and the
pooled off label has mass 4/9. They can choose between the same
two tied continuations. The attainable mass on one continuation,
in units of ninths, is {0, 1, 2, 4, 5, 6}, not all values
between the extremes. At rate 2/3 the three labels each have
mass 2/9, giving only {0, 2, 4, 6}. The missing-middle
physical pair (f5 paid mass, B1 fee) =
**(4301/6912, 157/6912)** requires mass 1/3 and is present at
rho=1 but absent at either interior probe. None of this changes
the cash gate or purchase probability.

| Material price | Never name | On 1/3 | On 2/3 | Always on |
|---|---:|---:|---:|---:|
| 1/12, strict purchase when eligible | 2 | 6 | 4 | 3 |
| 17/192, purchase/refusal tie | 6 | 33 | 27 | 7 |
| 7/64, no purchase on the supported opening | 4 | 10 | 10 | 4 |

Counts are distinct linked later outcome vectors, not occurrence
frequencies. At 17/192 the interior switch rates add purchase masses
1/108 and 1/54 (provider 17/20736 and 17/10368) to the endpoint
choices 0 and 1/36. At 7/64 the ten physical outcomes are the
same at both interior rates even though nobody buys on the supported
material opening. At zero, changing the switch changes only linked
free report-use possibilities, with ordinary physical outcomes
and provider receipts unchanged. The two interior purpose arms at
zero have 512 such vectors each; this is not 512 different
production outcomes or mixed strategy selections.

## Exact checks and scope

Neither the switch rate nor the choice to reveal names changes
any complete opening score vector or directed deviation sign set
at a fixed price and objective. All supported opening bids are 3;
the middle seller offers base at material weight and extra at
purpose weight. No positive-mass pure gap appears, total H5 award
mass remains 17/24, and H5 paid extra work has zero mass.

The [registration](../configs/occasional-verification-disclosure.json)
and [archive](../studies/archives/competition-purpose-cp225-occasional-verification-disclosure.zip)
pin independent exact joint-mass and normalized literal replay:
64 arms, 2,880 opening profiles, 23,040 directed comparisons,
15,696 public labels and 7,848 matched label pairs. All 32
named/anonymous case pairs and 32 prior endpoint controls match.
One inherited bank uses 4,256 native calls and 1,950,005 counted
operations. Eight scoped Lean 4.19.0 checks verify abstract
transport and worked probability and cash arithmetic. The game
calculations are finite, not proofs for arbitrary switch rates.
They do not model private leaks, actual credit, social welfare,
real-market data or strategic mixed play.
[Next: solve the full material switch-rate line](../prompts/225-next-research-step.md).
