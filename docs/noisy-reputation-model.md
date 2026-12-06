# Noisy evidence and endogenous renewal beliefs

**Claim ID CP-G03.** In the [perfect-observation baseline](voluntary-renewal-model.md),
a sufficiently valuable renewal could make both objective types deliver.
What happens when the partner sees only a noisy report and its own
renewal decision depends on what the types actually do? Compare a
discretionary partner with an otherwise matched rule that binds the
partner to renew after a positive signal.

**Strongest objection before results.** The prior, signal technology,
return and conditional partner surplus are assumptions. We model fully
consistent beliefs, not a learning process that converges to them. And
the primary comparison enumerates pure policies only; a mixed outcome
can sustain delivery even when a corresponding pure profile is
impossible. The binding rule does not explain why a partner would agree
to it or how it is enforced.

## Private type, actual delivery and public signal

Nature chooses a purpose type P with common prior π and material type M
otherwise. The actor privately knows which it is. Both start with one
unit of liquid cash, may deliver D at cost one or refrain N, and receive
the same material return r if the partner renews, independent of their
true action and type. P values its own delivery at 3/4 beyond cash; M
does not. The partner sees signal + or − rather than D/N or the type.
Let h=P(+|D), f=P(+|N), both strictly between zero and one.

The partner earns one unit on renewal after true D, loses one after N,
and earns zero after declining. There are no other transfer,
relationship or technology terms. As a result its conditional
renewal gain is 2 posterior − 1. This is its material cash criterion,
not a measure of societal welfare.

## How to check a candidate pure policy

A type policy says what M and P do. Write m for delivery prevalence
implied by that policy and prior, not the prior π itself. The masses:

| Signal | Actual D | Actual N |
| --- | ---: | ---: |
| + | m·h | (1−m)·f |
| − | m·(1−h) | (1−m)·(1−f) |

Each posterior is D mass divided by both masses. Both denominators
are positive even under pooling. A discretionary partner renews iff
conditional gain is positive, declines iff negative, and can do either
at a zero gain. The comparison arm instead binds it to renew after +
and decline after −, whether or not its conditional gain is positive.

For a fixed receiver rule with R_+,R_− equal to 0 or 1, the actor's
utility gap between D and N equals

    r·(h−f)·(R_+−R_−) − 1 + v.

For a deviation, keep the actor's opponent strategy fixed. Recomputing
the receiver's Bayes rule following a *private unilateral deviation*
would not be a best-response calculation. Separately, after finding a
candidate type policy, all the discretionary receiver's responses must
be optimal under that candidate's exact posteriors. Report conditional
gain if the partner renewed and its actual expected gain; they differ
whenever the partner declines or under commitment loss.

## Closed-form controls

- **Pooling on N is supported under discretion.** Both posteriors
  are zero, so the partner never renews. A deviation to D has no
  renewal benefit against that fixed response and costs more than its
  intrinsic value for either type.
- **Pooling on D is not supported under discretion.** Both posteriors
  are one, so the receiver renews after either report. A deviation to
  N saves one unit with no change in continuation receipt. The actor
  loses at most 3/4 in own objective utility.
- **Only the material type delivering is unsupported.** If M is
  willing to deliver against the fixed response, P's gap is 3/4
  higher, so P cannot strictly prefer or tie with N.
- With π=1/2, h=3/4 and f=1/4, the policy M=N and P=D gives
  posteriors 3/4 after + and 1/4 after −. A discretionary receiver
  renews only on +, so separation requires r/2 between 1/4 and 1
  inclusive. At the edges one type is indifferent. Even inside
  this range the no-delivery equilibrium remains; nothing here selects
  an outcome.

## Design, prior work and scope

The locked design uses priors {1/4,1/2,3/4}, signal pairs
{(3/4,1/4),(2/3,1/3),(1/2,1/2),(1/4,3/4),(9/10,1/10)}, and
returns {0,1/4,1/2,1,3/2,2,3,4,5}. It contains 135 matched cases and
two response institutions, with all four pure type maps checked.
Reversed evidence can make a discretionary partner renew on −.
No report is a perfect indicator of action or type.

[Spence](https://doi.org/10.2307/1882010) analyzes costly signaling with
informational feedback; [Dekel, Ely and Yilankaya](https://cet.econ.northwestern.edu/dekel/pdf/evolution%20of-preferences.pdf)
study observability of preferences within an evolutionary model. The
direction of an incentive in this deliberately finite signal game is
not a novel general signaling theorem, prevalence estimate, or evidence
about whether an objective survives selection. No empirical data are
used.

Design recorded 2026-12-06 at 12:06 UTC, based on main
e22655342f675c7f8b494a979b69ecf5e3bceb43, design-text SHA-256
84789f4fe1f12623cc5f34fbec2de2b63e93ea884da2ec35cf3f881354dd5292.
