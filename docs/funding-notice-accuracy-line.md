# CP210: exact funding-notice accuracy thresholds

**Claim CP210-A:** In this finite game, any symmetric common notice
strictly better than a coin flip changes the named material seller's
stay/retire rule. Every supported opening still bids 3 throughout
the full 50% to 100% accuracy range.

## What was held fixed

The [prospective registration](../configs/funding-notice-accuracy-line.json)
keeps the [CP209](noisy-funding-notice.md) budget, actual grant odds
17/24, charge 1, discount 3/4, explicit cash-one dry fee 1/14, and
all named opportunities unchanged. After the realized H3 award, the
common notice S is public before the simultaneous L choices. Actual
G is revealed after L and alone controls spendable buyer cash. Both
notice labels have positive probability across the range; at perfect
accuracy, the contradictory grant labels have zero joint probability
and are retained in the underlying branch comparisons.

We partition accuracy at all exact late deviation roots, including
off-path and nonbinding ones. Within each L interval the feasible
complete opening score vectors are affine in accuracy. We check all
directed H3 differences for interior roots, preserving the same
source vector for every unilateral comparison. Pure support requires
pure continuation in every applicable public L game. The no-notice
case is checked separately, not relabeled as the fair coin.

## Results across the closed line

| Objective | Interior L roots | Points and open intervals | Minimum supported H3 deviation loss |
|---|---|---:|---:|
| Material, w=0 | 21/38 | 5 | 1/5 |
| Purpose, w=3 | 21/38, 3077/3413, 181/197 | 9 | 9211/15360 |

The material 1/2 endpoint also has exact L ties. No additional H3
root occurs within a fixed-L interval; no late pure gap occurs.
The only strict pure opening under either objective bids 3 at all
three seats, with f2 offering base service (material) or the extra
(purpose). Paid H3 extra remains 0 or 1/3 respectively. Total H5
payment stays 17/24 and paid H5 extra stays zero *on these openings*.
The purpose opening score and paid/cash bundle are invariant here,
despite changes in off-path responses and tightest deviation loss.
Threshold counts are named-game comparisons, not observed frequencies.

## Worked case: signs change before the opening bid does

When f2 wins the first base-service award, its material L
wait-minus-retire score is −17/70 without funding and +1/10 with
funding. Let a be notice accuracy. For S=1, the unnormalized
difference is (17/240)(2a−1); for S=0 it is the negative of that.
Dividing by the respective positive notice probability leaves the
sign unchanged. At exactly 1/2 both signs are zero. Above 1/2, f2
retires on a negative notice and waits on a positive one, even if
the notice is only slightly informative. This choice is at the
named material base receipt, not every seller at every receipt.

Across all named opening payees, the unique realized material
outcome for a>1/2 has:

- Middle seller opening score 4/3 + 17(2a−1)/960.
- Fresh seller f5 paid probability (17/24)(1−a/6).
- Expected H5 B1 exit fee 1/48 + (1−a)/144.

For example, at 75% those last two quantities are 119/192 and
13/576. The limit as accuracy approaches 1/2 from above is the
fair-coin midpoint (187/288, 7/288). At exactly 1/2 the coin admits
that same joint midpoint **and** both no-notice endpoints
(85/144, 1/36) and (17/24, 1/48). A shared coin coordinates tied
actions but cannot change conditional funding beliefs. Do not mix
payment and fee coordinates from different strategies.

## What the evidence does not establish

- **Exact finite computation:** rational affine closure on this
  one-dimensional domain. A separate raw wallet/route solver
  independently derives all L knots and checks the same support,
  whole H3 score vectors and joint physical outcomes at all cuts,
  midpoints and held probes. All eight CP209 arms match.
- **Machine-checked:** Lean checks positive scaling and arithmetic
  at worked roots and cash/payment anchors. It does not certify
  the Python enumeration or empirical interpretation.
- **Empirical:** none. Symmetric, free, common notices, an exogenous
  grant, and fixed cash rules were stipulated. A different prior,
  asymmetric error, costly notice, a mixed strategy or another
  horizon may differ. No welfare, novelty or market-selection claim.

[Bergemann and Morris, 2016](https://www.econtheory.org/ojs/index.php/te/article/viewArticle/20160487)
distinguish the payoff game from the information structure. This
fixed public-signal pure study does not apply their correlated
solution concept.

[Replay archive](../studies/archives/competition-purpose-cp210-funding-notice-accuracy-line.zip) ·
[Validation](validation.md#cp210-exact-symmetric-funding-notice-accuracy-line-12-december-2026) ·
[Next experiment](../prompts/210-next-research-step.md).
