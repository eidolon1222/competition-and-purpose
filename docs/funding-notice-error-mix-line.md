# CP212: exact error-mix thresholds at fixed overall accuracy

**Claim CP212-E:** Holding funding-notice correctness at 75% does
not fix which material seller gets paid, or the exit fees. Across
the entire admissible error mix, the unique strict pure opening
still bids 3. Late choices do have exact off-path thresholds.

## Matched model

The [prospective registration](../configs/funding-notice-error-mix-line.json)
keeps the [CP211](asymmetric-funding-notice.md) grant chance 17/24,
charge 1, discount 3/4, cash-one dry fee 1/14 and all opportunities.
After the actual opening award, everyone sees the same binary S
before the simultaneous stay-or-retire choices at L. The actual
grant G is shown only afterward and alone controls spendable buyer
cash. Opening bidders see neither.

Write t for the chance a funded job is flagged positive and u
for the chance an unfunded job is flagged negative. Fixed overall
correctness requires u=(18−17t)/7 with t from 11/17 to 1. This
moves the same 1/4 error probability between missed grants and
false alerts. Both notice labels have positive marginal
probability throughout; individual contradictory G labels can
have zero joint mass at the boundaries and are still retained.
The no-notice control is separate, not a point on this line.

## Complete partition

| Objective | Interior L roots in t | Points and open intervals | Minimum supported opening deviation loss |
|---|---|---:|---:|
| Material, w=0 | 33/34 | 5 | 1361/6720 |
| Purpose, w=3 | 33/34, 2213/2261, 979/995 | 9 | 66109/107520 |

There are no pure L gaps, including off path, and no new H3
deviation roots inside the fixed-L intervals. The opening remains
price 3 at each seat, with f2 offering base service (material) or
the extra (purpose). Paid H3 extra remains 0 or 1/3 respectively.
Total H5 paid is still 17/24 with no paid H5 extra on the supported
openings. The purpose opening score and physical bundle are fixed,
although some off-path incentives and available continuations move.

Every root above was detected by exact L deviation signs, including
comparisons that need not bind. Whole score vectors and whole cash
and payment bundles stay compatible with their source strategies.
We do not combine coordinate extrema from different selectors.

### Worked receipt and continuous material outcome

At the named material f2 base-service win, the wait-minus-retire
difference for a positive notice, before dividing by its positive
probability, is 17(11−10t)/1680. The negative-notice difference
has the opposite sign. Thus f2 always retires on a negative
notice and waits on a positive one **at this receipt**, even as
the frequency and consequences of the two error types change.

Across all named opening awards, the exact supported physical
bundle is affine along the line:

- Fresh seller f5 paid: 17/24 − 17t/144.
- Expected H5 B1 exit fee: 5/504 + 17t/1008.
- Expected H5 B1 owner payout: 15/56 + 51t/112.
- Material f2 opening score above no notice: 17(11−10t)/6720.

At t=11/17 all errors are missed grants. On the named receipt f2
retires when the job is in fact funded, so f5 gets the whole award
rather than half. At t=1 all errors are false alerts. On that
receipt f2 waits when unfunded, so the dry terminal fee is 1/7
rather than 1/14. At either extreme the relevant event is 1/4
conditional on this named receipt, or 1/12 after weighting by its
1/3 opening chance. As t moves left to right, expected fees rise
1/168 and f5's payment chance falls 1/24. Total paid jobs do not
change. Lower f5 payment chance is not evidence that fewer jobs
were delivered, or that overall welfare rose or fell.

## Evidence and limits

- **Exact finite computation:** affine sign enumeration tracks the
  whole closed line. Literal normalized posteriors, terminal cash
  and paired endpoint checks agree at all cuts, representative
  interval points, and the eight held CP211 arms. Each fixed-L
  interval preserves the same selector when comparing its limits.
- **Machine-checked:** Lean checks mass conservation, a sign bound
  and the worked arithmetic. It does not machine-prove the game
  or validate substantive assumptions.
- **Empirical:** none. Grant odds, common costless notices and the
  liquidity gate are stipulated. No mixed play, novelty, welfare
  or broader historical selection claim; this is one error-mix line.

[Bergemann and Morris, 2016](https://www.econtheory.org/ojs/index.php/te/article/viewArticle/20160487)
distinguish payoff games from information structures. The pure
public-notice criterion here is not their correlated concept.

[Replay archive](../studies/archives/competition-purpose-cp212-funding-notice-error-mix-line.zip) ·
[Validation](validation.md#cp212-exact-funding-notice-error-mix-line-13-december-2026) ·
[Next experiment](../prompts/212-next-research-step.md).
