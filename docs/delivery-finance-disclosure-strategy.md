# CP116: early credit disclosure can raise or lower filing

**Exact finite computation.** What matters is not just whether
somebody can borrow. The same disclosure rule can deter filing
when it reveals that credit is unavailable, or enable filing
when the favorable state would have been too uncertain to justify
the fee. Neither result predicts actual applications. No new
physical paths were simulated.

## Exact support in the frozen game

[CP114](delivery-finance-disclosure-protocol.md) specifies one fixed,
type-blind award, equal delivery cash, separate irrecoverable filing
costs, an early public availability signal or a known prior with late
disclosure, and a no-credit control. [CP115](delivery-finance-disclosure-ledger.md)
audits the complete held ledger. CP116 first keeps every maximizing
feasible work action after an award. It then finds every weak pure
filing best reply. No credit excludes use of the latent credit bit
at any work decision. An optimal work choice in a given winner and
observed-availability information set must be the same across
indistinguishable tickets and losing applications.

For a vendor with a net work score gain `v` if awarded and a
filing cost `e`, filing against an abstainer is a best response
if `v ≥ e`; against another filer it is a best response if
`v/2 ≥ e`, since the hidden priority is fair. With late
disclosure use the prior mean of the attainable work score, not
an assumption that a prudent vendor expects zero credit. Early
support can combine one pure filing pair per positive-probability
availability state. No unsupported action or dormant state counts
as another outcome.

Of 360 matched settings, early filing is strictly lower across
the pure supports in six, and strictly higher in two. In 348,
the achievable expected *number* of filings is the same in both
arms; that does not imply the same applicants or awards. Four
more settings do not have a strict direction between the support
sets. All 1,080 arm rows have at least one pure filing pair.

### Why the sign reverses

Take the constrained seller with purpose weight 3, fee 1/2 and
a 50% chance of credit. Its work score gain is 2 without credit,
7/2 if the advance funds the add-on, and 11/4 under the late arm's
prior. The material rival's solo gain is 2.

- At filing fee **9/4**, the rival never files. The purpose seller
  files only when funded under early disclosure, but files under
  either realized state with late disclosure. Expected filings
  fall from 1 to 1/2 with early notice.
- At filing fee **3**, the same prior mean no longer justifies
  applying. The purpose seller still applies when it knows credit
  is available. Expected filings rise from 0 to 1/2 with early
  notice. Neither example sustains cash parity together with the
  paid renewal.

## The average can hide where cash parity fails

Ten early and ten late arm rows admit a supported filing pair
and a coherent continuation with positive paid recurrence and
weak *ex ante* cash parity. No no-credit arm does. **Not one of the
1,080 rows admits both conditions within either active availability
state.** This does not imply that any comparison without finance
has zero recurrence. The conjunction is separate from filing
support or work utility.

For example, take two self-funded vendors opening with 3 for work
and 3 for filing. The weight-1 purpose vendor can file alone at
fee 3/2. Base and add-on tie in its work score. It can choose base
when the facility is unavailable and add-on when available, without
borrowing in either case. Its cash is 13/2 in the first state and
11/2 in the second versus the rival's 6 in both. Average cash is
6, but the vendor delivers the add-on in the state where it trails.
The no-credit arm does not expose that latent bit as a work label.
Its failure to reproduce this average is not proof of a liquidity
effect.

### Public coordination is a separate mechanism

Even when both vendors have enough work cash, the early credit
announcement can be a common label for choosing who files. For
two material vendors with filing fee 3/2, each alone earns a work
gain of 2; competing to file cuts the expected gain to 1. A alone
or B alone is supportable. Late disclosure can preserve either
constant pattern. The early public bit can also support A alone in
one state and B alone in the other, with no change in available
work or borrowing. Nine self-funded settings exhibit distinct early
ex ante outcome sets while conditional filing possibilities are the
same. This is possible public coordination, not equilibrium
selection or relief of a cash constraint. A matched irrelevant
public signal is the next control. This distinction is related to
[Cass and Shell's extrinsic uncertainty](https://www.journals.uchicago.edu/doi/abs/10.1086/261139),
not a claim to have reproduced their economic model.

## Reproduction and limits

The archive stores an 8,640-byte mask table, all 1,336 supported
pair signatures and 1,522 distinct within-pair outcome vectors,
the complete work-maximizer sets, and row comparisons. The
independent implementation builds literal tape payoff matrices
rather than the threshold algorithm and reproduces all mask bytes
and the exact outcome digest. Seven Lean lemmas verify local
thresholds, positive-weight contingent comparisons, the matched
hand example and why a utility tie can differ in cash. They do
not verify Python or any institution's behavior.

[The Colombian credit study](https://www.nber.org/system/files/working_papers/w30634/w30634.pdf#page=8)
separates initial marketing and some changes at disbursement, but
studies repayment deferral, not this credit arrangement. No
observed filing, fee, actual delivery, equilibrium selection, or
competitive-survival result is asserted. The work conditions and
pilot are stipulated. Weak pure support is not the full mixed game.

Run `python studies/verify.py python` and `python studies/verify.py lean`.
See the [executable archive](../studies/archives/competition-purpose-cp116-disclosure-strategy.zip)
and the [next design prompt](../prompts/116-next-research-step.md).
