# CP119: credit information and a shared cue do different jobs

**Exact finite model results, not measured behavior.** Announcing available
credit can change whether filing is worthwhile. An equally visible random
bit cannot make finance more likely, but it can expand the ways sellers
coordinate. This comparison holds the funds, fees, award rule and work
menu fixed, using the [CP117 design](delivery-finance-public-signal.md)
and [CP118 ledger](delivery-finance-public-signal-ledger.md). The subject is
the modeled support of decisions, not a causal estimate for awardees.

## What the solve allows

There are two sellers and at most one award. Everyone who files pays the fee,
even a loser. If both file, an independent hidden fair ticket gives either
seller the award. Before filing, both see the real credit bit, the independent
placebo bit, or neither. When awarded, the winner knows both bits but does
not learn the ticket or whether the other seller filed. The winner chooses
among feasible decline, base and add-on actions to maximize terminal cash
plus its own weight on the paid add-on. An unfunded request remains a
transaction diagnostic, not feasible work. The payment rule never consumes
the placebo or the announcement arm.

A filing plan has one entry decision per positive-mass cue cell. For each
cell and seller, compare its conditional expected award-enabling score gain
with the filing fee when the rival abstains, and with twice the filing fee
when the rival files. The fair ticket explains the factor two. Equalities
permit both choices. Winners may take any tied work maximizer, with a
single action per winner and signal pair across indistinguishable histories.
Off-path maxima are retained in work menus but cannot multiply the number
of distinct realized action paths. No literal reject enters the optimal
paths. Role-mirror cases swap vendor identities and flip the ticket.

## Result: same count does not mean same recipient

Each primary comparison below covers the same 120 settings. A strict count
difference means **every** supported expected count in one arm is below
or above **every** supported count in the other. Nonseparated results cannot
be assigned a direction. An award schedule records who wins on each of the
eight tapes (including no award), preserving correlations across tapes.

| First arm versus second | Strictly lower count | Strictly higher count | Same count set | Nonseparated, different count sets | Different possible award schedules |
| --- | ---: | ---: | ---: | ---: | ---: |
| Real credit notice vs. placebo | 6 | 2 | 108 | 4 | 36 |
| Placebo vs. neither early | 0 | 0 | 118 | 2 | 26 |
| Real credit notice vs. neither early | 6 | 2 | 108 | 4 | 36 |

In **24 of the 26** placebo-versus-neither differences in award schedules,
the set of expected filing counts is exactly the same. In the other two,
mirrored settings, a seller with an exact weak filing tie can file on just
one placebo value. This adds an expected count of one half to the old set
of zero or one; it does not force any positive change. At the two credit
endpoints, the real announcement, which is now constant, exactly reconstructs
neither early in all 240 settings, while placebo changes award schedules
in 46 and count sets in two. The constant-placebo projection over all 360
settings reproduces the exact CP116 early/late filing masks, role-local work
maxima and within-pair physical outcome vectors, not just counts.

The primary solve retains 186/198/146 filing pairs and 420/430/338 coherent
action paths (real/placebo/neither). The endpoint pass retains 950 pairs
and 1,230 action paths across its three arms; the constant-placebo pass
retains 1,336 pairs and 1,554 paths. None of the 2,160 arm rows has empty
pure support. The output format and tests also retain empty sets if present.

## Worked examples

**A real notice can go either way.** Opening cash 2, advance fee 1/2:
a seller with purpose weight 3 gains 2 if awarded without credit and 7/2
when credit is available, before paying the filing fee. Its cash-only
rival gains 2. At filing fee 9/4 the purpose seller files only when
credit is available under the true notice, but always under the other
arms, since the unconditional gain is 11/4. Expected filings are
1/2, 1, 1. At fee 3, the same true notice still gives 1/2, while the
other counts become zero. Those are two model inputs, not predicted rates.

**A coin can rotate the winner without changing the count.** With opening
cash 3, two cash-only sellers and filing fee 3/2, a sure award gains 2 while
a contested one gains only 1 in expectation, before the fee. Each cue cell
can support A alone or B alone. Without an early cue, either constant
schedule is possible. With the placebo, A can file on 0 and B on 1, or vice
versa. All these cases have one filing; only the rotation shares awards
between sellers within the same financing state. Real credit news can
also rotate who files, but along the credit states instead.

**An average is not a delivery path.** At the same cash and filing fee, a
purpose weight of 1 ties base and add-on for the sole filer. The seller's
cash can be 6.50 in the base-only placebo state and 5.50 in the add-on
state, against 6 for the rival in both. The one policy that alternates
these actions has paid recurrence and cash parity averaged over the
placebo, but not in either joint credit/placebo cell. Across the 120
primary settings per arm, 10 have a qualifying unconditional policy
and 6/8 have one conditional on unavailable/available credit. No
priority-averaged joint credit/placebo cell qualifies in any arm;
individual tickets can qualify in other settings. For example, when
both file at a fee of 1/2 with zero advance fee and opening cash 2,
the purpose seller can deliver the add-on and finish with cash 5.50 vs.
4.50 on its winning ticket. On the other ticket that seller has 4.50 vs.
6.50 and makes no add-on. The means are 5 vs. 5.50. These
are existence results over coherent policies, not statements about
all choices or recipients.

## Evidence, strongest objection and reproduction

An informative bit and a publicly understood random cue are different
interventions here. Vendors in real markets may ignore the cue or agree
on another cue already; which of several weak continuation choices occurs
is not identified. Both bits are available at work in all arms, so weak
work ties can expand cash/delivery possibilities even when neither bit was
early. The model fixes fees, beliefs, financing and purpose weights. It
does not estimate actual application behavior, select equilibria, enumerate
mixed strategies, measure survival or settle Land's argument. The
[design's primary-source discussion](delivery-finance-public-signal.md#strongest-objection-and-evidence-boundary)
motivates the comparison without supplying a calibration or novelty claim.

The executable [archive](../studies/archives/competition-purpose-cp119-public-signal-support.zip)
contains a frozen [solve lock](delivery-finance-public-signal-solve.json),
2,160 canonical arm rows, filing and award identities, paid and declined
work, cash and individual/loser fees, draws and conditional moments.
`ROWS.jsonl` stores all active work maxima, supported filing pairs, and
digests of their exact coherent tape-action sets. `METRICS.jsonl`
retains expected filing counts (numerators over 8), tape-wise filer and
award identities, recurrence and parity window masks and exact raw moment
digests. The width is 15 windows: all, two credit cells, four joint
credit/placebo cells, and eight full tapes. Inactive histories are excluded
from probabilities, strategies and comparisons. Monetary numerators are
quarter units weighted by tape mass; divide by the window's mass and by
four to obtain units. A non-money expectation divides only by window mass.
Within-pair equality compares actual vector sets to CP116, not only digests.

Replay with `python studies/verify.py python` and
`python studies/verify.py lean` (Lean 4.19.0). The independent conditional
matrix rebuilds the CP118 transactions, weak filing support, and coherent
path digests. A separate arithmetic review reconstructs the metric
projections and CP116 comparisons. Eight Lean statements check local
arithmetic and information claims, including independent-cue cancellation,
same-history action coherence, weak filing ties and a counterexample to
reading average parity as parity on delivering paths. They do not prove
Python correctness or an empirical result.

[Next: audit sensitivity to a common tie-breaking rule](../prompts/119-next-research-step.md).
