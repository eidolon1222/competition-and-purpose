# CP215: truthful confirmation does more than a public draw

**Claim CP215-C:** After a blank, a truthful public report produces
a joint settlement that a public draw with the same label
frequencies cannot produce in pure strategies here. Opening bids
stay at 3 in each arm.

## Matched design

The [prospective registration](../configs/blank-confirmation.json)
keeps the [CP213](missing-funding-notice.md) independent delay law:
one in four notices arrives late, and timely notices are 75%
correct conditional on each grant state and delivery. Grant odds
remain 17/24, charge 1, discount 3/4, cash-one dry fee 1/14 and
all opportunities unchanged. After the realized H3 award, sellers
see the timely report or a blank before the simultaneous L choices.
H3 bidders see neither. Actual grant status is formally shown
after L. Given an opening receipt, cash eligibility depends on the
actual grant, not on the notice.

Only after a blank, compare three laws: no extra message; a shared
random draw, independent of actual grants and marked 1 with
probability 17/24; or a truthful report, marked 1 exactly when
the grant exists. The draw and report have identical label
frequencies. Thus both can provide a coordination event; only the
report reveals funding. Retain the zero-mass contradictory grant
labels of a truthful report. Apply one late profile to both
actual grant states within each publicly observed label.

## Worked case and physical outcomes

At the named material f2 base-service win, the seller is indifferent
between waiting and retiring on an unresolved blank. The same
tie survives after either value of the unrelated draw, since the
funding posterior stays 17/24. Using the draw to choose a tied
action adds settlement possibilities without improving the seller's
score. The truthful report changes the posterior to 0 or 1:
the seller retires in the dry branch and waits in the funded branch.

The following pairs are expectations over all named opening awards,
funding and notice branches. They must be read as pairs, not
mixed into ranges.

| Response on the blank | Fresh seller f5 paid | Expected H5 B1 exit fee |
|---|---:|---:|
| Always wait | 1411/2304 | 55/2304 |
| Always retire | 493/768 | 17/768 |
| Wait only on unrelated label 0 | 8755/13824 | 313/13824 |
| Wait only on unrelated label 1 | 8585/13824 | 323/13824 |
| Truthful report: wait funded, retire dry | 1411/2304 | 17/768 |

No extra message permits the first two pairs. The public draw
permits the first four, but cannot attain the fifth: it cannot
selectively split funded awards without the dry waiting that
raises exit fees. Under truth, the expected B1 owner payout is
153/256, matching a blank-retire pure outcome rather than an
always-wait outcome. The total H5 paid chance remains 17/24,
and no H5 extra service is paid on the supported openings.

The material seller's conditional blank score rises from 12/5 to
593/240, since the funded state gives the waiting action an extra
1/10. After the blank chance 1/4, its receipt chance 1/3, and the
3/4 discount, this gives an opening score gain of 17/3840. The
other two opening seller scores are unchanged. Purpose opening
scores and compatible physical outcomes remain unchanged, while
the worst-case opening deviation loss changes off path.

## What was checked

All 1,518 late subgames have some pure support, and 270 opening
profile evaluations preserve the same strict pure opening by
objective. All three bid 3, with base service for material scoring
and extra service for purpose scoring. Actual paid H3 extra is
respectively 0 or 1/3.

- **Exact finite computation:** independent joint-mass and literal
  normalized-posterior methods match all pure supports, complete
  opening payoff vectors, and joint physical outcomes. The held
  CP213 and CP214 cases match. The draw reproduces all blank
  conditional scores and support but not the aggregate outcome set.
- **Machine-checked:** Lean checks probability and worked score
  and cash formulas, not the whole game or its assumptions.
- **Empirical:** none. Confirmation is perfectly accurate,
  costless and shared by assumption. We do not infer funding
  authorization from a message, or make a welfare, mixed
  equilibrium, technology-cost or historical-selection claim.

[Bergemann and Morris, 2016](https://www.econtheory.org/ojs/index.php/te/article/viewArticle/20160487)
distinguish the payoff game from the information structure. Their
correlated concept is not the fixed public-notice pure criterion here.

[Replay archive](../studies/archives/competition-purpose-cp215-blank-confirmation.zip) ·
[Validation](validation.md#cp215-truthful-confirmation-after-silence-13-december-2026) ·
[Next experiment](../prompts/215-next-research-step.md).
