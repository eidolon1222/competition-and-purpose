# CP216: exact partial confirmation with unchanged label frequencies

**Claim CP216-P:** In the finite model, any positive informativeness
after a blank resolves the material seller's local waiting tie.
It changes payment allocation and fees, but every strict pure
opening still bids 3 across the full range.

## Matched model

The [prospective registration](../configs/partial-blank-confirmation-line.json)
keeps the [CP215](blank-confirmation.md) grant chance 17/24, charge 1,
discount 3/4, cash-one dry fee 1/14 and all opportunities. The
first notice is delayed with probability 1/4 independent of
actual G; timely notice accuracy is 3/4 within each state. Only
after a blank, everyone sees a supplemental public label before L.
With probability q the label is truthful; otherwise it is drawn
independently with Pr(1)=17/24. Sellers do not observe which
method produced it. The label is always delivered in this arm;
q is not the chance of delivery. The actual grant and spending
eligibility are unchanged; H3 bidders see no message or grant.

The two supplemental labels have the same probabilities for all q.
Conditional on the blank, their funding posteriors are
(17/24)(1−q) after label 0 and 17/24+(7/24)q after label 1.
At q=1, retain the two contradictory G labels with zero joint
mass. Keep the no-extra comparison separate from q=0.

## Exact partition and opening support

| Objective | Interior L roots | Points and intervals | Minimum supported opening deviation loss |
|---|---|---:|---:|
| Material, w=0 | 1/7 | 5 | 529/2560 |
| Purpose, w=3 | 1/7, 2741/3893, 385/513 | 9 | 1883/3072 |

Material play also has exact ties at q=0. The calculation
retains every exact late deviation root, including nonbinding
ones, and every tied supported selector. None of the applicable
L games lacks pure support. No H3 deviation sign crosses in a
fixed L interval. The unique strict pure opening always has
price-3 bids at all three seats, with f2 offering base service
under material scoring or extra service under purpose scoring.
Paid opening extra is 0 or 1/3 respectively. Total H5 paid is
17/24; there is no paid H5 extra in either supported opening.
Purpose opening scores and compatible physical outcomes do not
vary, though some off-path incentives do.

## Worked case and compatible physical outcomes

At the named material f2 base3 win after a blank, the conditional
wait-minus-retire score is −17q/70 on supplemental label 0 and
+q/10 on label 1. For every q>0 the seller therefore retires on 0
and waits on 1. At q=0 it can choose either action on each label;
there are four pure joint outcomes without any change in its
opening score. No extra message has just two such outcomes.

When q>0, the supported material outcome, averaged over all
named opening payees, has:

- Fresh seller f5 paid probability (8585−119q)/13824.
- Expected H5 B1 exit fee (323−17q)/13824.
- Expected H5 B1 owner payout (323−17q)/512.
- Middle seller opening score 10291/7680 + 17q/3840.

At q=1 these give f5 paid 1411/2304 and fee 17/768, matching
CP215 truthful confirmation. The right-hand limit at q=0 is
(8585/13824, 323/13824): one of the four public-draw pairs,
the one that waits only on label 1. The other three exist at
the exact tie, not just above it. This is a change in who gets
paid and the expected amount transferred by exit fees, not a
change in the number of paid jobs or a welfare conclusion.

## Evidence and limits

- **Exact finite computation:** affine rational enumeration over
  all q, with independent normalized posterior and paired-endpoint
  audits on all six open intervals and literal cash/payoff checks.
  All six prior CP215 arms match, and all 14 closed-line strata
  preserve unique strict initial bids.
- **Machine-checked:** Lean checks positive scaling and arithmetic
  at selected roots, score and payment anchors. It does not prove
  the full game or empirically validate its assumptions.
- **Empirical:** none. A public, equally accessible, costless
  confirmation channel and cash gate are stipulated. There is no
  claim about a private-signal game, mixed play, implementation
  cost, novelty, welfare or population selection.

The distinction between payoffs and information follows the
conceptual framing in [Bergemann and Morris, 2016](https://www.econtheory.org/ojs/index.php/te/article/viewArticle/20160487);
this is not their correlated solution concept.

[Replay archive](../studies/archives/competition-purpose-cp216-partial-blank-confirmation-line.zip) ·
[Validation](validation.md#cp216-exact-partial-confirmation-line-13-december-2026) ·
[Next experiment](../prompts/216-next-research-step.md).
