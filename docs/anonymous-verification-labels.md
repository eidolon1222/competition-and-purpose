# CP224 | Recover the same settlements without naming the wallet

**Result inside the model.** An anonymous public token recovers
every supported outcome from naming the cash recipient, when the
token matches the probabilities of the named game within each
eligibility class. A standard fair token does not generally work.
The identity of a losing recipient can stay hidden without taking
away the public distinctions sellers can use to coordinate.

## What changes and what stays fixed

The trustee still draws the actual high-cash slot uniformly after
the paid award and before the grant, as in
[CP223](verification-eligibility-disclosure.md). At positive price
x the high slot has x spendable, other owners each have 1/16,
and all have 1/4 total. At zero all balances are empty. Only the
actual paid winner on a blank notice can buy the perfect report
with its own released cash. No award cannot buy. Literal cash
postings, provider receipt, grant law and operating accounts are
held fixed. No participant gets an extra private cue about the
hidden slot.

- **Named:** Reveal the actual slot.
- **Matched anonymous token:** Reveal eligibility. Within the
  class of physical slots with that eligibility, independently
  draw as many equally likely token values as there are slots.
- **Fair control:** Reveal eligibility, then flip a fair binary
  token even when the class has one or three slots.

When a paid winner is eligible at positive price, its identity is
already known from the award and the flag identifies the high slot.
The anonymous token does not conceal that information. When the flag
is ineligible, the two losing slots stay indistinguishable as raw
locations. At zero price or no award, the eligibility class is
constant and the matched token has three values.

## The recovered middle outcome

At price 1/12 and material weight, an f2 paid award has two
ineligible slot branches of mass 1/3 each. Announcing only
ineligibility pools them at 2/3 (CP223), removing a later outcome.
The matched rule splits that mass into equal observed labels
of 1/3 each, but each label still contains both hidden slots:
the two underlying joint masses are 1/6 and 1/6. Thus a seller
can react differently to the two public labels without learning
the actual losing recipient. The f5-payment/B1-fee pair
**(4301/6912, 157/6912)** returns. The material report-use
probability measured from opening stays 1/36, with provider
receipt 1/432 and f2 retained cash 107/432.

| Material price | Named | Matched anonymous | Fair binary |
|---|---:|---:|---:|
| 1/12, strict purchase when eligible | 3 | 3 | 3 |
| 17/192, purchase/refusal tie | 7 | 7 | 16 |
| 7/64, no purchase on support | 4 | 4 | 7 |

Counts are distinct linked supported outcomes. At 1/12 both
tokens restore the middle. At 17/192, the fair token splits
the single eligible label (mass 1/3) into two labels of 1/6.
The seller can buy on one and decline on the other, adding the
intermediate full-opening purchase mass 1/72 and provider receipt
17/13824. At 7/64 the fair token creates three new supported physical
vectors without any report purchase. At zero, fair 9 material
and 27 purpose outcomes are not nested with named/matched 16
and 64. Ordinary physical settlement is unchanged at zero.

## What the equivalence does and does not establish

For each paid or no-award receipt, the transport pairs named and
matched public labels by an equal gate, probability, report menu
and continuation kernel. After release each allowed action has
the same modeled owner and provider posts irrespective of the hidden
slot within a label. A pure contingent choice in one labeled game
therefore has a matching choice in the other, and vice versa.
This is a correspondence between *public strategies*, not between
actual draws. The exact solve also rebuilds the opening game and
all complete physical, payoff and cash vectors rather than
assuming the result from these local probabilities.

All eight tested named/matched arms have identical linked sets.
All complete opening scores, directed signs and pure supports
also match across the fair diagnostic arms. No pure gap was
found. All supported opening bids are 3, with base work from
the middle seller at material weight and extra at purpose weight.
Total H5 award mass is still 17/24 with zero H5 paid extra work.

The [registration](../configs/anonymous-verification-labels.json)
and [archive](../studies/archives/competition-purpose-cp224-anonymous-verification-labels.zip)
pin 24 arms, 1,080 opening profiles, 8,640 directed comparisons,
5,232 public labels, 8,304 hidden paths, 1,656 named-to-matched
label witnesses and 96 literal posting tests. All eight named
arms match CP223. One physical replay uses 4,256 native calls
and 1,684,176 counted operations.

Lean checks an abstract transport lemma for complete outcome sets
and scoped arithmetic; the exact code supplies the concrete
matching and opening calculations. Neither proves welfare or actual
financial behavior. The result relies on the stipulated shared
kernels, absent private cues and a perfect report. It does not claim
that arbitrary tokens or mixed strategies attain the same results.
[Next: compare occasional public naming and a matched anonymous draw](../prompts/224-next-research-step.md).
