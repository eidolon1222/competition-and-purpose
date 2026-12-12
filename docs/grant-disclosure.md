# CP208: let sellers see the grant before deciding to stay

**Claim CP208-D:** Earlier public knowledge changes the package of
cash and paid work attainable in this finite game, without changing
the strict pure opening at any of the six matched probes.

A seller deciding whether to pay to stay faces different incentives
if it already knows whether the buyer will be funded. Giving all
sellers that information can change who stays to compete, even when
the actual money is unchanged.

## Matched design

The [prospective registration](../configs/grant-disclosure.json)
uses the CP207 opportunity set: three early sellers, 45 opening
profiles, 69 named award receipts, eight wait/retire profiles per
L subgame, fee 1/14 on explicitly dry buyer cash one, charge one,
and discount 3/4. The same grant draw comes after the actual opening
receipt, before L, with probability 0, 17/24, or 1. In the control
the realization is hidden from every seller until after L; in the
intervention all see the same realization before L. H5 behavior,
buyer affordability, actual settled cash, and all feasible actions
otherwise match. H3 bidders do not see the draw in either arm.

We compare whole seller score vectors. At each named receipt a hidden
L action profile must be selected without using the grant branch.
The disclosure law can select one profile separately in each
public branch; branch payoffs are mixed only after solving those
different L games. All zero-mass named continuations are checked
for pure support. This is a conservative full-continuation pure
criterion, not just optimality along a realized path. H3 possible
support allows a compatible continuation per distinct public
history; universal and strict support assess every admissible
continuation. No equal-score action is pruned.

## Results

All 1,242 L subgames have some pure support; all 540 H3 profile
evaluations yield the same unique, strict opening per objective:
both outer sellers bid 3, and f2 bids base3 at weight 0 or extra3
at weight 3. The paid opening extra is 0 or 1/3 respectively.
Total H5 paid probability is p; no H5 extra is paid on either
supported opening. At the two degenerate grant odds, all supported
realized outcomes and worst unilateral losses match. At p=17/24,
23 of 69 named receipts change L support on at least one
positive-mass public branch for each weight. Receipt counts do
not represent probabilities or observed frequencies.

| p | Objective | Minimum H3 unilateral loss, hidden | Minimum, disclosed |
|---|---|---:|---:|
| 0 | Material | 1/5 | 1/5 |
| 17/24 | Material | 1/5 | 209/960 |
| 1 | Material | 9/40 | 9/40 |
| 0 | Purpose | 11/15 | 11/15 |
| 17/24 | Purpose | 3161/5120 | 9211/15360 |
| 1 | Purpose | 331/640 | 331/640 |

These are minima over all unilateral deviations from the supported
opening and all compatible continuation vectors, not estimates of
the benefit of disclosure. Under the purpose objective, disclosure
changes off-path incentives at p=17/24 but no supported physical
outcome or opening score vector at the three probes.

### Worked receipt and realized comparison

At the material opening f2 wins the first award with probability
1/3. At this named receipt, waiting rather than retiring has L score
difference −17/70 if unfunded and +1/10 if funded. At p=17/24 these
cancel exactly, so with delayed disclosure both unconditional
decisions are pure best responses. Early disclosure lets f2 retire
when unfunded and wait when funded. Its conditional expected L
score increases from 12/5 to 593/240; the opening f2 score gains
(1/3)(3/4)(17/240)=17/960, from 4/3 to 1297/960. The other
opening sellers' scores are unchanged in this comparison.

When f2 waits in the funded branch, it shares the payment lottery
with the fresh seller f5. When it retires in the unfunded branch,
it pays no H5 exit fee; the remaining dry fee is f5's. Across all
three possible named opening payees, the compatible physical pairs
are:

| L choice at the named material f2 receipt | H5 f5 paid | Expected H5 B1 exit fees | Expected H5 B1 owner payout |
|---|---:|---:|---:|
| Hidden, wait always | 85/144 | 1/36 | 3/4 |
| Hidden, retire always | 17/24 | 1/48 | 9/16 |
| Disclosed, retire dry / wait funded | 85/144 | 1/48 | 9/16 |

All three rows have total H5 paid probability 17/24. For example,
the disclosed f5 probability is (2/3)p + (1/3)p/2 = 85/144.
The lower fee and lower f5 paid probability occur together only
in the disclosed pure outcome. Neither hidden pure outcome has
both; combining marginal extrema would falsely infer it did.
Cash amounts are modeled expectations over the actual named awards
and grants, not conditional on being paid and not units of welfare.

## Evidence and limits

- **Exact finite computation:** rational paired replay, inherited
  ticket identity and cash checks, six controls matched to CP207's
  appropriate relative-open faces. A separate raw wallet/routing
  and best-response solver agrees on every L support and H3 vector.
  The output also preserves per-seller payment and joint cash
  coordinates. It does not extrapolate between probes.
- **Machine-checked:** Lean checks weighted inequalities, zero-mass
  handling, the worked probability and cash arithmetic, and strict
  difference between the disclosed pair and the hidden pairs. It
  does not verify the full game, Python solver or physical ledger.
- **Empirical:** none in CP208. The strongest objection is that
  exact common information is free, the hard cash limit and horizon
  are specified, and the exercise holds buyer behavior fixed. No
  claim of universal gains, mixed or population selection, novelty,
  or a verdict on Land follows from these three points.

[Bergemann and Morris, 2016](https://www.econtheory.org/ojs/index.php/te/article/viewArticle/20160487)
distinguish the basic game from its information structure; this is
a useful comparison, not a transfer of their correlated-equilibrium
results to the pure criterion here.

[Replay archive](../studies/archives/competition-purpose-cp208-grant-disclosure.zip) ·
[Validation](validation.md#cp208-matched-grant-disclosure-before-and-after-l-12-december-2026) ·
[Next experiment](../prompts/208-next-research-step.md).
