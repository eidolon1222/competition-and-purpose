# CP206: The material seller flips at a cash-one exit fee of 1/14

**Result.** With grant odds fixed at 17/24, the paid material
base seller waits below an exit fee of 1/14, retires above it and
can do either at the tie. Waiting changes who gets paid in the
final auction; it does not change the overall chance of a paid
award. Every fee from 0 to 1/6 retains the same unique strict pure
opening bids at price 3 for both objectives. The middle seller
offers base under material scoring and extra service under purpose
scoring.

## What changes and what stays fixed

This closes the fee line between [CP205](cash-one-refusal.md) laws
B and C at common grant odds p=17/24. It changes only the
cash-capped H5 voluntary exit fee (x) on the explicitly refused
B=1 branch. Cash zero remains dry at fee 1/6; cash 3 and 4 remain
open under the old rules. The grant authorization remains 0 or 3,
realized after L. L service charge 1, all quotes, three early
sellers and f5's terminal entry, information and both objectives
are unchanged. There are 69 named H3 receipts, 552 L routes,
45 H3 profiles and both G outcomes. In the B=1 branch no service
can be paid, no kit or verification is purchased, and buyer cash
closes at 1. The fee is charged only if a firm voluntarily exits
at H5, capped by its own positive cash after service.

## Whole-line strategic check

| Objective | Interior L roots | Interior H3 roots | Total strata | Minimum strict H3 deviation loss |
| --- | --- | --- | ---: | ---: |
| Material | 1/14 | None | 5 | 1/5 |
| Purpose | None | None | 3 | 629/1024 |

The 44 B1 terminal states provide 176 seller seats: 68 strict
retire choices throughout the fee line, 53 wait/retire ties
throughout, and 55 inactive seats. Thus all 118 pure named
terminal profiles remain supported. An integer post-service
reserve is either zero or at least one, so the fee cap introduces
no interior break for x ≤ 1/6. The selected payoff vectors
are affine even when different action labels tie.

The material L root comes from 36 unilateral edges at nine named
receipts (indices 1, 4, 6, 26, 28, 29, 50, 52, 53). At any
receipt and stratum, all pure continuation labels give one
complete mover payoff vector or affine vector; this is checked,
not assumed from the size of the support. No L pure subgame is
empty. H3 compares each complete vector against all eight
unilateral deviations and finds no new root. The eight strata
include each fee endpoint and the material root itself as a
separate point. The minima use affine endpoint limits as well as
exact point faces. A separate endpoint-pair solver also finds
these roots and complete payoff vectors. Both prior CP205 fee
endpoints at the stipulated grant odds reproduce all labeled
L supports and H3 values.

## Worked case: waiting can tie on score and change who gets paid

After the named material f2 base3 award (receipt 1), f2's cash
of 4 becomes 3 after L service. Fix the two other L labels to
retire. Exiting now is worth 12/5. If f2 waits, its cash-one H5
withdrawal score is (8/5-(4/5)x), while its funded H5 score
is still 2. Mixing the two grant outcomes and discounting 3/4
gives this wait-minus-retire score:

    -1/5 + (3/10)p - (3/5)x(1-p)
    = 1/80 - (7/40)x at p = 17/24.

At the tie, both the wait and exit are pure-supported. If f2
waits it splits the later paid tender with the fresh seller on
that one receipt; if f2 retires at L, the fresh seller takes it
alone. Averaging the three actual early awards, not the strategy
labels, gives two joint outcomes at x=1/14:

| Material choice on receipt 1 | Fresh seller H5 paid probability | Total H5 exit fee if no grant | H5 owner cash if no grant |
| --- | ---: | ---: | ---: |
| Wait | 85/144 | 2/21 | 18/7 |
| Retire | 17/24 | 1/14 | 27/14 |

Fee and cash entries are expectations across named receipt draws
conditional on no grant. Multiplying the fee by 7/24 yields actual
expected outflows of 1/36 or 1/48 across grant draws. No value
between the two fresh seller probabilities is added to pure
support. Below the threshold the material fresh seller is paid
with probability 85/144; above, the probability is 17/24. For
purpose it is 17/24 throughout. Final paid service remains 17/24
regardless of objective or fee. No H5 paid extra occurs; actual
H3 paid extra remains 0 under material and 1/3 under purpose.
B1 retained terminal seller cash is zero along these supported
opening paths.

## Evidence and limits

- **Machine-checked:** eight Lean 4.19.0 declarations check
  reserve bounds, worked cutoff/receipt fractions and census
  identities. They are not a formalization of the entire game.
- **Exact model computation:** independent affine and endpoint-pair
  solvers agree on H5/L/H3 support and all eight strata. A separate
  settlement calculation checks jointly attainable payments,
  fees, payouts and retained cash. Replays use 4,256 inherited
  native calls and 1,397,709 counted operations. No new native
  cases are needed for this finite-model calculation.
- **No new empirical evidence or novelty claim:** the fee and
  grant odds are assumptions, not estimates. The scope is a
  single fee line at one grant probability in a finite pure game.
  It does not imply a joint fee-probability result, mixed support,
  population selection, or a conclusion about real suppliers.

[Replay archive](../studies/archives/competition-purpose-cp206-cash-one-fee-line.zip)
and [next executable task](../prompts/206-next-research-step.md).
