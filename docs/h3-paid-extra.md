# CP161: the same H3 bid price with or without a paid extra

**Question.** Does the second seller’s base bid remain optimal when it
can quote the same price and perform a costly extra only on an order it
actually wins and delivers? [CP160](joint-h3-bid-or-wait.md) could only
compare base bidding with waiting. That smaller menu could not answer
this question.

**Result (exact finite model).** For every registered continuation
selection, the material-score seller f2 strictly prefers base to either
waiting or extra, under either choice of f1. With the same menu and
purpose weight 3, f2 instead strictly prefers the paid extra over both
alternatives. Which bid/wait choice is supported for f1 is unchanged. The
extra is not selected because it raises material return: when f2
supplies the order, it receives the same wholesale payment but spends
one more input unit.

## Registered comparison

[Registration](../configs/h3-paid-extra.json) was frozen first. Hold the
actual H1 payment to f1 and actual H2 payment to f2 under the base
declaration. At H3 the old incumbent withdraws, the fresh f3 offers
kit/floor/base at price 3, f1 opens at cash 2 with no kit, and f2 opens
at cash 3 with its last usable kit. f1 can buy the kit and bid base
(**B**), or wait (**W**); its two units cannot also finance the one-unit
extra. f2 can offer base (**B**), wait (**W**), or offer base plus the
extra (**A**) at the same floor 3. f1 buys its kit before the award; A
costs f2 an additional unit only if its own ticket actually delivers.
The two weight settings do not change the feasible actions.

The H3 roster is f1/f2/f3 with BB or BA, f1/f3 with BW, f2/f3 with WB or
WA, and just f3 with WW. Ties are uniform over those named awards. A
paid f2 base ticket closes at cash 4; its paid A ticket closes at 3. Its
kit expires in either case. The ledger records base input and the paid
extra separately and preserves the actual wholesale deposit of 3.
In all three losing-A tickets, f2 spends no base or extra input, closes
at 2 exactly as with the matched B ticket, and all 48 corresponding
L/H5 bank cells match their physical controls. The different offer
remains public: we do not force the same continuation choice at different
public profiles just because their physical state matches.

After each public H3 profile and its actual named receipt, both sellers
can wait or retire at L. H5 demand is revealed later and is funded with
stipulated probability 1/2. Keep the existing no-credit constraints,
funding and production menus, named transfers and refund without
reassignment, and f5's held floor/base bid if funded. Compare L charge
0 and 1, owner-payout weight λ ∈ {1/5, 4/5, 8/3, 3}, and weights
`(0,0)` or `(0,3)`. The objective at each date is capacity plus
own weight × actual paid extra plus λ × actual owner payout. Relative
to H3, L has weight 3/4 and H5 has weight 9/16. Cash retained in a
firm is not automatically an owner payout.

At every later public node, retain all pure joint H5 mutual best
responses and compare L deviations against the same full H5 selection,
including off-path decisions. Pool each profile only over its actual
named H3 awards and retain jointly attainable payoff pairs and their
counts. Compare each H3 pair with every unilateral alternative under
one complete six-profile continuation selection. In particular, BB
must survive f2's deviation to BA as well as BW; BA must survive both
BB and BW, and f1's deviation to WA. Independence of later choices
across distinct public histories justifies multiplying their
multiplicities; it does not put probabilities on strategy profiles.

## Exact support and worked case

Every complete selection in each row has the indicated H3 support.
A paired label denotes f1's and f2's actions in that order. At λ=8/3
both listed profiles are supported in the same game, not alternative
answers from selecting different continuations.

| L charge | λ | Material f2 | Purpose f2 |
|---:|:---|:---|:---|
| 0 | 1/5 or 4/5 | BB | BA |
| 0 | 8/3 | BB, WB | BA, WA |
| 0 | 3 | WB | WA |
| 1 | all four tested | BB | BA |

Taking the smallest strict f2 margins across all covered rows and
compatible selections, base beats extra by **29/320** with f1 bidding
and **99/640** with f1 waiting (material arm). Extra beats base by
**1/4** and **3/8** respectively (purpose arm). The respective margins
against waiting are 683/960 and 683/640 for base in the material arm,
and 67/48 and 67/32 for extra in the purpose arm. These are minima
on the registered finite grid, not uniform bounds beyond it.

At L charge 0 and λ=4/5 with f1 bidding:

| f2 objective | Base score | Extra score | Extra minus base |
|:---|---:|---:|---:|
| Material, w₂=0 | 29/15 | 26/15 | −1/5 |
| Purpose, w₂=3 | 1859/960 | 1351/480 | +281/320 |

In the material comparison both profiles lead to f2 retiring at L on
the actual paid-f2 branch. The extra reduces that branch’s payout by
one, lowering expected L payout from 8/3 to 7/3 over the three
equiprobable tickets. The discounted score loss is
`(3/4)(4/5)(1/3)=1/5`. H5 pays no extra for f2 in these two cases.

In the purpose comparison the H3 extra occurs with probability 1/3
and adds `3(1/3)=1` to score. L owner payout stays 4/3 in expectation;
the H5 paid-extra rate stays 1/12 and the identity distribution of the
H5 payee is unchanged. But f2's H5 expected owner payout drops from
1/2 to 1/3. On the paid-f2 H3, funded-H5, lost-H5 path the smaller
wallet also lowers H5 capacity by one. That path has mass
`(1/3)(1/2)(1/2)=1/12`. The two losses cost
`(9/16)(4/5)(1/6) + (9/16)(1/12)`, leaving a score gain of 281/320,
not a cash gain.

## Evidence and boundaries

The finite calculation rebooks 13 H3 paid histories and 208 H5 bank
cells, including 1,059 H5 action pairs, 1,335 tickets and 138 refunds.
The 128 old physical cells and all 64 overlapping profile-score
multisets match CP160; the 48 losing-extra cells are a separate matched
control. The run uses 3,214 counted bookings of all six profiles and
52,541 conditional H5 selections, 116 named pooling products and 30
compact H3 payoff products. Their implied 117,019,360,787,341,461,970,426,527,744
full selections **summed across rows** are strategy multiplicities, not
chance. No actual empty pure H3 set occurs here. A synthetic empty set
is retained to test that the solver does not silently drop it.

The standalone direct-wallet oracle checks the entire normalized bank,
all 16 rows, H3 states and real input spending, and the digest of each
joint payoff/dated extra/payout/named H5 projection. The
[archive](../studies/archives/competition-purpose-cp161-h3-paid-extra.zip)
includes reproducible bytes, exact selections and one complete joint
witness per support set. Lean checks the conditional strict-choice
reduction, tied first response, local settlement and worked arithmetic.
It does not prove that the simulator implements the rules or establish
the enumerated inequalities by itself.

**Strongest objection.** f3 and f5 are prescribed floor bidders; prices
and post-award failure choices at H3 were deliberately restricted.
Selection conditions depend on observed public history. We did not solve
the complete tender market, measure cash flows outside the model,
estimate λ or p, infer a seller’s motive from delivery, or demonstrate
survival, population selection, welfare, or any result about Land’s
historical thesis. This isolates what changes when the extra is feasible
and priced the same, not whether an optimizing fresh rival would keep
this market in the tested region.

[Next experiment](../prompts/161-next-research-step.md).
