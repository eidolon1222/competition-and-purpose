# CP223 | Announce who can pay without naming who got the cash

**Result inside the model.** Announcing only whether the paid
winner can afford verification preserves cash, purchase incentives,
and all opening score vectors in the tested game. It can remove a
later settlement outcome. Adding a public random token that reveals
no wallet identity can create other settlement outcomes, but it does
not necessarily restore the exact missing one.

## The same physical allocation, three announcements

As in [CP222](award-conditioned-release.md), a public rule draws
the high slot uniformly after the actual paid award and before the
funding draw. One owner can spend the report price and the other
two can spend 1/16 at a positive price. At zero all three balances
are empty. All owners retain total endowment 1/4 and the trustee
does not transfer between owners. Only the actual paid winner on a
blank may buy; a no-award receipt never allows purchase.

- **Named:** Announce the high slot's identity.
- **Eligibility only:** Announce whether the actual paid winner
  can buy, not which underlying slot was drawn.
- **Eligibility + token:** Announce the same bit and an independent
  uniform token with three possible public values.

The last two rules assume agents see no other cues to the hidden
slot, including from private spendable balances. The trustee records
literal cash underneath the public label. Each label has the same
grant and notice probabilities as before. Within a pooled label,
after-release ownership and provider postings are the same for each
available action, and a pure strategy must choose the same action
on states it cannot distinguish. That is the factor that changes.

## The missing middle outcome

At price 1/12 and material weight, suppose f2 wins the first
award. It is eligible in the slot-1 draw (f2), worth 1/3;
the two other slot draws are ineligible, each with mass 1/3.
The material seller still buys with overall probability 1/36
in all three rules. Expected provider receipt stays at 1/432;
f2's expected retained owner cash stays at 107/432.

The two ineligible names can select different tied continuations.
A single ineligible label of mass 2/3 must make one choice for
both. This removes the middle linked later pair
(f5 paid mass, B1 fee) = **(4301/6912, 157/6912)** while
preserving both endpoints. The three-token control splits the
ineligible label into three different labels of mass 2/9. It
creates two other intermediate outcomes but cannot reconstruct the
same middle weight of 1/3 from multiples of 2/9. In this example,
named and token policies' linked sets are not nested.

| Material report price | Named | Eligibility only | Eligibility + token |
|---|---:|---:|---:|
| 1/12, strict buy if eligible | 3 | 2 | 4 |
| 17/192, buy/refuse tie if eligible | 7 | 6 | 31 |
| 7/64, no purchase on the supported opening | 4 | 4 | 10 |

Counts are distinct supported linked settlement vectors, not
frequencies. At 17/192 the dummy token also creates intermediate
purchase masses 1/108 and 1/54 in addition to zero and 1/36.
At 7/64 the first two rules have exactly the same four physical
outcomes; the public token creates six more with no payment.
At price zero the three-token rule exactly recovers the named
report-use vectors (16 material and 64 purpose), compared with
4 and 8 under eligibility only. No ordinary payout or provider
receipt changes at zero.

## What was held and checked

Across both objectives and all four prices, every complete
opening score set and every directed deviation sign set agrees
between the three disclosure rules. No positive-mass pure gap was
found. All supported opening bids remain 3, with base work from
the middle seller at material weight and extra work at purpose
weight. Total H5 award mass stays 17/24, and H5 paid extra work
has zero mass. At positive prices the supported purpose outcomes
are the same under all three rules.

The [registration](../configs/verification-eligibility-disclosure.json)
and [archive](../studies/archives/competition-purpose-cp223-verification-eligibility-disclosure.zip)
pin the joint-mass and independent normalized exact replay:
24 arms, 1,080 opening profiles, 8,640 directed deviation
sets, 5,496 public labels over receipts, 8,280 hidden paths and
96 literal posting tests (30 rejected). All eight full-name
arms match CP222 exactly. One inherited bank uses 4,256 native
calls and 1,684,057 counted operations.

Eight scoped Lean 4.19.0 checks verify the eligibility projection,
probability and cash constants, and the impossibility of getting 1/3
from integer multiples of 2/9 in the worked contrast. They do not
prove the full game. Treat the settlement sets as exact finite model
results under the no-private-cue assumption, not welfare, empirical
finance, real-world recommendation, or mixed equilibrium evidence.
[Next: match the weights of public labels without naming the slot](../prompts/223-next-research-step.md).
