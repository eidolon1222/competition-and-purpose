# CP183: both early choices stay strict between the probes

**Result (exact computation in the registered model).** For every dry-date
exit fee $0\le x\le1$ and final funding probability $0\le p\le1$, the
third seller strictly prefers to buy the kit and bid rather than stay active
without bidding. The second seller strictly prefers base work under the
material objective and paid extra under the purpose objective, whether the
third seller bids or waits. This holds under both intermediate charges and
every complete supported pure continuation. The first seller still bids as
stipulated. No new credit, input, or timing rule is introduced.

[CP181](continuous-early-ranking.md) closed the parameter square with the
two rivals fixed; [CP182](third-seller-early-choice.md) reopened the third
seller's choice at three parameter pairs. This run closes the square **with
that choice still open**. Both players choose before learning the early payee
or the later funding draw. A bid by the third seller gives three actual
named award tickets with weight $1/3$ each. A wait leaves two at $1/2$
each. The third seller remains active in either case. Only the actual paid
extra requires the extra production cost or earns the purpose score. The
fixed horizon, payout weight $4/5$, terminal retained-cash weight $1/4$
and date weights $1,3/4,9/16$ are unchanged.

## How close does a reversal get?

The table shows exact **minimum favorable own-score gains** over the
square and the compatible pure continuations. The second seller's favored
offer is base at weight 0 and paid extra at weight 3. The third seller's
gain is always measured as bid minus active wait. None of these numbers is
a probability of choosing a strategy.

| Intermediate charge | Second seller's purpose weight | Favored offer if third bids | Favored offer if third waits | Bid if second offers base | Bid if second offers extra |
| --- | ---: | ---: | ---: | ---: | ---: |
| 0 | 0 | 7/40 | 21/80 | 17/15 | 17/15 |
| 0 | 3 | 4/5 | 6/5 | 17/15 | 17/15 |
| 1 | 0 | 1/5 | 3/10 | 17/15 | 17/15 |
| 1 | 3 | 331/640 | 993/1280 | 17/15 | 17/15 |

**A previously untested boundary.** Set $x=0$, $p=1$, charge 1,
and purpose weight 3. If the third seller bids, the second seller's base
and extra scores conditional on being paid are $467/128$ and $26/5$.
Its score is $3/5$ in each of the other two named histories under either
offer. The difference is therefore $(26/5-467/128)/3=331/640$, the
smallest purpose advantage when the third seller bids. With extra work
offered, the third seller's three bid scores are $1,1,16/5$; the two
active-wait scores are both $3/5$. Thus it gains $17/15$ by bidding.
The dry subgames are retained even at full funding; their payoffs contribute
zero weight. At the opposite endpoint, distinct funded plan labels remain
distinct even when all of their expected scores coincide at $p=0$.

## Exact coverage and independent hostile check

The calculation reused the byte-pinned native/direct agreement of CP178–182
rather than rebooking historical settlements. It checked the ten named
early receipts and all 160 intermediate prefixes against their starting
wallets. It checks all new dry menus and reconciles all 192 archived dry
pure-label rows at fees 0, $1/6$, and 1. Dry retirement only pays the fee
after full service; if the remaining integral cash is zero the fee is zero,
and if it is positive the whole $x\le1$ can be paid. The dry-score
envelope has endpoints 0 and 1 and breakpoints $11/16$ and $13/16$.

- **Arrangement.** On each fixed open fee band or exact fee face, an
  L-stage deviation or a fixed-plan H3 deviation has form
  $(A+B x)(1-p)+C p$. Enumerate complete terminal-vector assignments
  at all eight intermediate action profiles, impose the three one-seller
  deviations on each profile, and census the supported intermediate
  groups in all ten public offer/payee histories *before* early comparisons.
  Preserve counts and label witnesses for equal coefficient groups.
  Do not group vectors only because their scores agree at a sampled point.
- **Coverage argument.** If the endpoints and dry boundaries are included,
  a funding root's existence and ordering cannot change inside a fee strip
  except when the dry term vanishes, the slope in $p$ vanishes, or two
  roots coincide. The equality for coincident roots is a linear equation
  in $x$ after cross-multiplication. Partition on every such event for
  intermediate deviations, then refine with the four oriented early gains
  from each compatible complete join. At each fee face or open strip,
  test funding endpoints, actual roots and their intervening intervals.
  Identically zero deviations and boundary ties are not dropped. Across
  28 base strata, 250 exact sign-cell representatives (55, 115, 35, 45
  for the four charge/objective settings) classified every
  supported early profile. There are 112 distinct band-specific intermediate
  signatures and 322 compatible coefficient joins across those signatures,
  not a frequency distribution. Intermediate ties can change selector
  counts without changing the early conclusion. No registered stratum or
  point lacked pure continuation support.
- **Independent geometry.** Reconstruct the coefficients and ledger
  separately. Set $u=(1-p)x$, so each payoff becomes affine in
  ($u,p$). In each band, clip the exact feasible polygon by the
  intermediate best-response inequalities for every complete terminal-vector
  assignment. For each early contrast intersect the polygons of the
  selected relevant histories *before* taking extrema. The other histories
  can be extended independently because all 336 band-specific local
  terminal-vector assignments have intermediate pure support everywhere
  in their respective strata. Handle open fee faces and the collapsed
  $p=1$ edge explicitly, and test attaining witnesses against the actual
  stratum. This is not a comparison of separately optimized or incompatible
  values. This replay obtained the ranges above, and encloses all signed
  gains in the arrangement trace.
- **Inherited controls.** Both methods reproduce all 12 CP182 rows, not
  just their headline masks, and all 198 CP181 held-rival sample signatures
  (1,188 history checks). The arrangement also reconciles 1,500 CP179
  historical support checks at the new sign-stratum representatives.
  No original/amended physical replay is charged to this study; 161,892
  arrangement-side plus 336,178 separate replay operations give 498,070
  counted operations under the two-million cap.

The physical label bank, arrangement trace, independent exact bounds,
reproduction steps, 10 focused Python checks and eight audited Lean
statements are in the [archive](../studies/archives/competition-purpose-cp183-continuous-joint-early-support.zip).
Lean checks selected named-award and boundary arithmetic plus integer
bound and cap lemmas. It does **not** verify the simulator, the continuous
arrangement, the independent solver, or a refinement relationship.

**Interpretation.** In this model, variation in later liquidity and exit
costs alone does not remove paid purpose work when the second seller values
it, even when the third can independently refrain from bidding. That is not
a claim that actual markets preserve purpose, that this market survives
indefinitely, that the first seller has no profitable deviation, that mixed
play has been solved, or that Land's broader claim has been settled. This
is a post-release model result, not empirical evidence.

[Next experiment: open the first seller's still-fixed bid](../prompts/183-next-research-step.md).
