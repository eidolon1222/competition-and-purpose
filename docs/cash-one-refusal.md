# CP205: At cash 1, buyer refusal cancels verification; the exit fee changes waiting

**Result.** With only one unit of spendable buyer cash, neither
price 3 nor price 4 can clear. Changing an open tender to an
explicit refusal, at the same zero exit fee, changes no seller's
equilibrium score at any of the 44 matched terminal states.
However, it removes a one-unit verification payment on every
supported cash-one path. Adding an exit fee on refusal changes
all 44 terminal score vectors and shifts when a paid material
seller waits, but still does not change the unique strict pure
opening bids over the entire grant probability range.

## Three laws, with cash held fixed

| Law at H5 cash 1 | Tender | Exit fee | Purpose of comparison |
| --- | --- | ---: | --- |
| A (CP204) | Open but neither quote is affordable | 0 | Existing baseline |
| B | Refused | 0 | A→B isolates willingness at the same fee |
| C | Refused | 1/6 | B→C isolates the fee conditional on refusal |

Only the B=1 branch changes. B=0 stays dry with fee 1/6; budgets
3 and 4 stay open. The actual opening award determines the buyer's
own reserve before a grant of 0 or 3 is realized after the L
decision. The common probability (pin[0,1]), charge 1, weight 0
or 3, 69 named receipts, 552 L routes and 45 full early profiles
are preserved. Each grant arm is retained even at zero chance.
The fee is cash-capped after H5 service and applies to voluntary
H5 retirement, not an earlier L retirement, a default, or an active
firm. A→C combines two changes; this is not a fully crossed
willingness-by-fee design.

## Willingness result: score equality can hide money movements

At B=1 no pure supported outcome has an accepted bid, escrow,
refund or paid H5 service. The actual buyer closes with 1 in every
matched ledger row. In A the one-unit verification outflow is
funded by the household through the clerk, not deducted from that
buyer account. On a supported opening path, the expected
verification cost on the B=1 branch is (1-p) in A and zero in
B/C. This statement does not compare the unchanged B=3/4 branch
verification costs.

Across all 44 counterfactual public B=1 state classes, per weight
A has 187 named pure profiles and B and C each have 118. Of A's
labels, 118 buy no kits, 57 buy one, 11 buy two and one buys
three. The 69 kit-bearing labels occur in 23 of the 44 classes;
no purchases are possible in B or C. These are counts of pure
choices, not frequencies. **No kit is bought on any supported
opening path reaching B=1**, for any (p) or either weight.
Verification still changes there.

For example, in class 1 the middle seller f2 can buy a kit in A,
using up its one unit of cash and defaulting on H5 service at a
zero score. In B it can wait or retire at the same score, with
no kit or verification transaction. The
complete f1/f2/f3/f5 vector remains ((0,0,4/5,8/5)). With the
fee in C, the f3 and f5 owner receipts move from 1 and 2 to
5/6 and 11/6; the score vector becomes ((0,0,2/3,22/15)).
Neither buyer refunds nor payments for production explain the
difference. Because the complete A and B vectors agree in each
state, both strategically identical upstream trees inherit the
same exact CP204 certificate. Physical labels and payouts were
audited separately rather than inferred from that certificate.

## Fee result: a later waiting boundary, no opening reversal

The active branch after material receipt 1 starts with f2 cash 4
after the paid base award. The L charge leaves cash 3. Fix the
other two L labels to retire. f2 can retire now for 12/5. If it
waits and no grant comes, its H5 exit score falls from 8/5 in B
to 22/15 in C. If funded, the H5 seller score remains 2. Hence
[
V_{
m wait,B}=11/5+3p/10,qquad
V_{
m wait,C}=21/10+2p/5.
]
At p=2/3 B is indifferent, but C favors retiring by 1/30.
C ties at **p=3/4**. At that exact p the fresh seller's H5
payment chance can be **5/8 or 3/4** under a supported pure
continuation. B has only 5/8 at p=3/4, and had 5/9 or 2/3 at
p=2/3. No intermediate values are assigned to ties. Above the new
threshold f2 waits and the fresh seller's paid probability is
5p/6 as before; below, it is p. Under purpose scoring the
paid-extra winner retires along the supported path in all laws.

The joint owner cash accounting also changes. In C on the no-grant
material branch, the named H3 award lottery yields total expected
H5 liquidation fees of 1/6 below 3/4 and 2/9 above, with either
value attainable at the tie. For purpose it is 1/6 throughout.
These branch expectations must be multiplied by (1-p) to get
actual probability-weighted costs from that branch. At p=1 the
no-grant labels are retained but no such fee is paid on-path.

| Law | Material / purpose strata | Smallest strict H3 losses |
| --- | --- | --- |
| A or B | 7 / 11 | 1/5, 331/640 |
| C | 5 / 9 | 1/5, 331/640 |

C retains L roots 3/4 at weight 0 and 48/229, 3/4 at weight 3.
The purpose-only off-path H3 comparison (profiles 17/26 and
31/40) moves from 560/591 to 656/687: on that segment its
extra4-minus-base3 score becomes (41/80-(687/1280)p).
Every arm retains one complete mover vector per L receipt and
per H3 profile within each stratum, no pure subgame is empty,
and the opening remains uniquely strict at every p:
all three bid 3, with f2 base under material, extra under purpose.
Actual H3 paid extra remains 0 or 1/3; H5 paid is p and paid
extra is zero under all three laws. Exit transfers are not service
payments.

## Evidence and limits

- **Machine-checked:** eight Lean 4.19.0 declarations check
  unaffordability, local fee, cutoff, and named-lottery arithmetic.
  They do not prove the entire modeled game or a real causal effect.
- **Exact model computation:** all 423 named B1 matched profiles
  per objective tally were reconciled once across the three laws
  (187 + 118 + 118). Two methods verify per-actor scores/cash and
  the changed-law affine certificate, including every point face
  and open cell. The historical bank replay uses 4,256 inherited
  native calls; 1,456,847 counted operations include the named
  physical check and reused A dossier.
- **No new empirical evidence or novelty claim:** the strongest
  objection is that allowed prices, verification costs, the dry
  fee, and the timing of the grant are all assumptions. This is
  pure play in a finite model over continuous p, not measured
  liquidity, mixed strategies, population selection, or a verdict
  on Land.

[Replay archive](../studies/archives/competition-purpose-cp205-cash-one-refusal.zip)
and [next executable task](../prompts/205-next-research-step.md).
