# CP117: preregistering a public placebo for the credit announcement

**Design only.** An early credit notice can do two jobs: tell a seller
whether financing is actually available, and give both sellers a
common cue for coordinating who files. [CP116](delivery-finance-disclosure-strategy.md)
could see both in the same bit. This protocol freezes a comparison that
can distinguish them without changing what the finance facility pays.
The examples below are named hand checks, not results from an augmented
matrix or a claim that one regime selects a particular equilibrium.

## What stays fixed and exactly who learns what

Reuse the [CP114 contract](delivery-finance-disclosure-protocol.md) and
[CP115 physical path](delivery-finance-disclosure-ledger.md). The
nonrefundable filing fee comes from the same separate reserve. One
award goes to the sole filer or to a fair, concealed priority ticket
`t` if both file. Neither seller controls priority. The buyer and the
award rule do not use the signals, and rejected work is not reawarded.
Keep role, purpose weight, advance price and liability, opening work
cash, invoice and repayment rules, and the feasible decline/base/add-on
menu unchanged. No fee, receipt, payoff modifier or strategic action
is introduced by the placebo itself.

Use latent availability `z`, public placebo bit `s`, and the priority
ticket `t`. In the primary pass all three are mutually independent
with fair binary weights. A tape is `(z,s,t)`; each of the eight tapes
has weight 1/8. All arms use the **same ordered weighted tapes**.
Draw the tape before filing but reveal only the listed components.

| Arm | Both vendors before simultaneous filing | Awarded vendor before choosing work |
|---|---|---|
| True early | `z`, and the known independent prior on `s` | `(z,s)` |
| Placebo early | `s`, and the unchanged prior on `z` | `(z,s)` |
| Neither early | Priors only | `(z,s)` |

The work information set is winner role and `(z,s)`, not the priority
ticket or which losing application might have been filed. As in CP116,
no pre-work choice by the losing seller depends on learning a late
signal. Reveal the previously unseen component to the winner rather
than overwriting memory of the earlier one. At fixed filers, tape and
work action every cash posting, draw, delivery and award must match
exactly across all three arms and the `s` siblings. Knowing a public
bit before filing is the only intervention. Type, action spaces and
timing are symmetric across vendor positions; evaluate both role
mirrors from the original grid.

The primary grid holds `Pr(z=1)=Pr(s=1)=1/2` and reuses the 2 work-cash
levels, 3 advance fees, 4 filing costs and 5 preference profiles,
for 120 settings and 360 arm rows. The physical replay has 3,840
matched forced-filer/tape contexts (120 × 4 entrant sets × 8 tapes)
before counting work actions. The three arm projections are repeated
views of those contexts, not independent draws.

Two separate controls prevent accidental mixing of information and
affordability:

1. **Constant placebo:** set `Pr(s=1)=0` across all 360 CP116 settings.
   At the strategy stage, on positive-mass histories and after
   dropping the constant coordinate, true early maps to CP116
   early and both other arms map to CP116 late. Require exact
   physical, filing and supported-outcome receipts on the
   corresponding original arms, not just averages. Retain the old
   no-credit arm as a documented separate baseline; it is not the
   same as `z=0` with an observable `s`.
2. **Endpoint priors:** set `Pr(z=1)` to 0 or 1, keep `s` fair
   and independent, and report these 240 settings separately.
   True early and neither are then informationally equivalent
   (no active variation in `z`, same work signal). Placebo early may
   still support filing coordination. Inactive tapes keep their IDs
   for reconciliation but never create strategies, count as
   active outcomes or enter conditional means.

## Frozen hand checks, not an outcome search

Write `k` for opening work cash, `f` for the advance fee, `e` for the
filing fee and `(w_A,w_B)` for the weights on paid purpose. Every
hand uses fair availability, fair placebo and fair priority.

**Information matters, both signs.** With `k=2, f=1/2, (w_A,w_B)=(3,0)`,
A's score gain if awarded is 2 without credit and 7/2 with credit;
B's is 2 in either state. Thus the old late prior mean is 11/4,
and knowing `s` does not change it. With `e=9/4`, B never files;
only A files when `z=1` under true early, while A always files
in both other arms. Expected entry counts are `1/2, 1, 1`.
With `e=3`, true early still admits exactly A when `z=1`,
but neither other arm has a filer: `1/2, 0, 0`. These are
fixed input hands, not new counts across the grid.

**Coordination without better information.** Set
`k=3, f=1/2, e=3/2, (w_A,w_B)=(0,0)`. Either vendor can cover base
without credit. Conditional on the vendor's filing, the solo gain
before its fee is 2; against another filer it is 1. Hence A alone
and B alone are pure supported choices in each active filing
information set. Neither early supports either constant identity.
Either early bit also allows a rotation (A on 0, B on 1, and its
mirror); the number of filings stays one. Under a rotation on
`s`, both vendors can win within either financing state. Under a
rotation on `z`, each financing state has only one winning
identity. A count of applications cannot distinguish these patterns.

**Parity created inside a financing state.** With
`k=3, f=1/2, e=3/2, (w_A,w_B)=(1,0)`, hold A alone filing in
every state (this pair has weak pure support for all three arms).
A's base and add-on tie in objective score, without drawing credit.
Compare A's own cash to the abstaining B's within this same one
pair, not to an independently selected rival outcome. Choose base
if `s=0` and add-on if `s=1`, available under all arms at work.
In either fixed `z`, A's cash averages 6 (13/2 and 11/2), B keeps
6, and paid add-on recurrence is positive in the mean. At the
joint state with delivery, A has 11/2 versus 6; the other joint
state has no recurrence. This stipulated tie-breaking witness
is not evidence that disclosure or the placebo created parity in
a physical delivery state.

## Readout committed before execution

For a later exact pure-support solve, test deviations conditional
on the vendor's active prefiling information set using the common
prior. Allow all weak best replies and all work maximizers. Use a
single coherent work action per winner and `(z,s)` in a given
policy, including across hidden tickets and unobserved filings.
No post-hoc maximizer choice per duplicate row, strategy across a
zero-probability prefiling information set, equilibrium selection,
or covert observation of a latent tape.

Report all support memberships, all ties, empty supports, role
mirrors, gross and net cash, losing application cost, filing by
identity, award and acceptance by identity, switches in who wins,
work/advance use, and paid recurrence. The filing-count comparison
is directional only when both support sets are nonempty and their
closed ranges are strictly separated; exact set equality is
separate from intersecting or interleaved sets. Report all three
contrasts (true vs placebo, placebo vs neither, true vs neither),
including no strict winner. Cardinality and equal count support do
not establish equal outcomes. True versus placebo is the matched
choice of content for an early public cue; placebo versus neither
is availability of a cue with no incremental credit information.
These are not additive or selection-independent effect sizes.

For `w_A>0` or `w_B>0`, compute recurrence and weak cash parity
on the **same** supported pure filing policies and coherent work
choices. Track each policy's held action/outcome by `(z,s,t)`.
Report the joint `(z,s)` view averaging only over the two independent
priority tickets, the marginal `z` view averaging over `s,t`,
and the unconditional view. Report which joint cells actually
deliver, before declaring any cross-state robustness. Do not mix
the recurrent outcome of one continuation with the cash of another,
interpret positivity after averaging as parity on delivering paths,
or count M/M as a purpose success. The priority-averaged joint
view itself is not a universal ticket-by-ticket result. Results
conditional on winning can select different vendors across arms;
keep same-recipient forced-path checks separate from strategic
composition and do not infer a treatment effect among awardees.

## Strongest objection and evidence boundary

A real market might not use a conspicuous random cue at all, might
coordinate on other common information already, or might react to
the cue's presentation. This is a deliberately frictionless model
of a publicly understood bit, not a practical placebo-delivery
protocol. The experiment bounds *supported possibilities* under
a model, not which equilibrium occurs or whether real applicants
learn and use either bit. Credit state and winner-assignment
process are assumed known, fees and liquidity are stipulated, and
competitive survival is not measured. No new code, full matrix
results, Lean theorem or empirical estimate is added here.

[Cass and Shell](https://www.journals.uchicago.edu/doi/abs/10.1086/261139)
give conditions under which extrinsic uncertainty matters in
different equilibrium models. The public cue is also related to
[Aumann's randomization devices](https://www.sciencedirect.com/science/article/abs/pii/0304406874900378);
this setup uses only an openly observed bit and does not permit
private recommendations. [Brune, Giné and Karlan's two-stage
repayment-flexibility design](https://www.nber.org/system/files/working_papers/w30634/w30634.pdf#page=8)
varies what is offered and disbursed in Colombian microcredit. It
motivates distinguishing offer-stage from disbursement-stage
information, but neither tests our placebo nor calibrates the
advance or competitive behavior. No novelty, historical or Land
verdict is claimed.

The [machine lock](delivery-finance-public-signal.json) pins inputs,
tapes, controls and archive budgets. [Prompt 117](../prompts/117-next-research-step.md)
specifies the next literal ledger and its checks before any
augmented strategic solve.
