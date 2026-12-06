# Increment 005: the same public delivery can come from different motives

The partner now decides whether to renew after observing delivery. A
material optimizer can copy the delivery itself if keeping the partner
is worth enough. Both objective types see the same terms, have the same
budget, and can choose the same actions. The partner never uses type
labels.

## Worked example

Delivery costs one unit. The purpose type values the delivery itself
at 3/4; the material type doesn't. Take a partner whose own surplus
makes it renew after delivery and decline otherwise. The actor's
material receipt on renewal is r.

| Renewal return r | Material type | Purpose type |
| --- | --- | --- |
| 0 | Does not deliver | Does not deliver |
| 1/4 | Does not deliver | Tied |
| 1/2 | Does not deliver | Delivers |
| 1 | Tied | Delivers |
| 3/2 | Delivers | Delivers |

At r=1/2 the purpose type accepts a half-unit material loss because
it values the delivery. At r=3/2 both types deliver and earn the same
half-unit material profit; the partner earns one unit of surplus.
Even a perfectly accurate delivery-and-renewal record cannot tell
these two motives apart in that case. If the partner renews either
way at the same price instead, the renewal return cancels when the
actor compares delivering with not delivering.

## Exact support in the locked grid

Among 225 **affordable** objective pairs, 159 have identical observable
support, 56 overlap without being identical, and 10 are disjoint.
“Overlap” means at least one publicly observed history is consistent
with both stipulated objectives; it does not mean every history is.
Both types **can** deliver in 48 pairs, but **must** deliver in only
nine. In 52 pairs only the purpose type can deliver, though it does
not always have to. Another 225 pairs have insufficient liquid cash:
neither type can deliver, whatever the partner would pay later.

The [complete artifacts](../../examples/renewal/) preserve the
partner's choices at a zero surplus and the actor's ties, rather than
averaging them into a made-up choice probability. They report the
actor's cash, objective utility, and the partner's cash separately.

## Strongest limitation

We stipulate what both parties earn from renewal, and the partner sees
delivery perfectly. These inputs establish a mechanism and not a
real-world reputation payoff. A public history that distinguishes
types in some locked cases need not identify a real person's motives
when the available choices, costs, or partner payoffs are unknown.

The [formal package](../../formal/README.md) checks the conditional
arithmetic, budget constraint, tie thresholds and a common-observation
result; it doesn't certify the solver. [Validation](../validation.md)
records the independent checks. No empirical or survival result follows.
The [next prompt](../../prompts/005-next-research-step.md) gives the
partner noisy evidence and requires its conditional beliefs and
renewal choices to agree with the types' actual policies.
