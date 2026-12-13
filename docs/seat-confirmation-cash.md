# CP221 | The same spendable cash can help a different seller

**Result inside the model.** Moving spendable cash between
owners can change verification and later settlements without
changing the amount of cash in the system or the opening bids.
Of 36 equal-cash permutations, 28 change at least one receipt's
verification choices and eight change the attainable supported
later physical settlements. No opening deviation changes sign.
All three sellers still bid 3, with base work from the middle seller
under the material objective and extra work under the purpose one.

## Treatment and controls

For each report price x ∈ {1/12, 17/192, 7/64}, each owner
has 1/4 total and either 1/16 or exactly x available. The
restriction on the rest lifts only after the verification decision.
All eight labelled allocations are run at both objectives. Within
a price and a count of high-cash wallets, the allocations have
equal spendable cash. Two more cases use price zero and three
empty wallets. The award lottery, late grant and notice law,
private benefit score and operating balances are unchanged
from [CP220](confirmation-cash-region.md).

Only the actual paid winner has the choice after a blank notice;
another owner's money cannot cover a shortfall. In the material
opening at price 1/12 with only f2 funded, the same three
price-3 offers yield three named lottery branches of mass 1/3.
The f1 and f3 winner branches cannot buy. The f2 winner branch
can and does. The analysis retains 528 arm-by-lottery groups with
mixed eligibility in 36 arms. These are comparison occurrences,
not a real-world probability or a measure of firms denied credit.
The no-award branch never buys, even with a zero-price report.

## Worked single-high comparison

At price 1/12, each single-high case has 5/24 aggregate
spendable cash. The winning f2 seller, after a blank,
would gain 1/240 in material score if it could buy.

| Only one funded owner | Supported report-use mass | Expected provider receipt | Supported f2 opening score |
|---|---:|---:|---:|
| f1 | 0 | 0 | 11443/7680 |
| f2 | 1/12 | 1/144 | 763/512 |
| f3 | 0 | 0 | 11443/7680 |

When f2 has the cash, its expected retained wallet is 35/144.
The opening score difference is 1/3840, not the conditional
1/240 gain, because purchase requires the paid win and blank
and the score is discounted. The buy case has (f5 paid mass, B1 fee) = (1411/2304,17/768).
The two no-buy pairs are (1411/2304,55/2304) and
(493/768,17/768). These coordinates are linked by the
same strategy and cannot be independently recombined. Total
H5 award mass stays 17/24; H5 paid extra work stays at zero.

At price 17/192, putting the only high balance at f2 instead
of f1 or f3 admits a third, tied, material outcome with
provider receipt 17/2304 while all opening scores on support
are unchanged. At 7/64, no report buys on either objective's
supported opening. For the purpose objective, rotating the one
high wallet at all three prices leaves the supported physical
outcomes unchanged, though it can change off-opening options.
At 17/192, for instance, placing the high wallet at f2
enables eight otherwise screened strictly beneficial purpose
purchases off the supported opening.

## What was exhaustively compared

The 36 same-total pairs compare all three single-high rotations
and all three two-high rotations, at each of three prices and
two objectives. Sixteen pairs change some complete opening score
vector, four change a supported opening score vector, and eight
change linked supported cash/report use and physical settlements.
None changes a sign set on any of the 360 directed deviations
per arm. Possible, universal and strict pure support agree
on the same opening, and no positive-mass pure gap was found.
The least supported loss against a unilateral deviation is
529/2560 (material) and 1883/3072 (purpose).

The [registration](../configs/seat-confirmation-cash.json) and
[archive](../studies/archives/competition-purpose-cp221-seat-confirmation-cash.zip)
pin the exact joint-mass implementation and independent normalized
literal receipt replay. They agree on all 50 arms, 2,250 opening
profiles, the full linked outcome sets and 200 atomic cash postings
or rejections (61 rejected). All 14 common-cash control arms match
the pinned CP220 calculations. The replay uses one inherited bank:
4,256 native calls and 1,618,928 counted operations.

**Scope.** Eight Lean 4.19.0 declarations check scaled integer
gate and conservation identities and the worked rational amounts,
not the full game. The Python result exhausts three prices and
eight fixed allocations; it does not rule out opening reversals
in other games or prove a continuous allocation result. The perfect
report, prohibition on cross-owner transfers, identical endowments,
and publicly allocated cash are stipulated. There are no empirical
price/credit, actual welfare, historical, or mixed-play findings.
[Next: award-contingent release with the same cash](../prompts/221-next-research-step.md).
